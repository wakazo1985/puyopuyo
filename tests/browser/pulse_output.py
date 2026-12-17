"""Independent Linux virtual-sink capture for the pinned WebKit GStreamer clock bug.
No product/audio API replacement. FFmpeg pulse packet PTS uses the host clock
and actual stream latency; the 95 measured waveforms must match stock SE.
This is digital virtual-output evidence, never physical speaker latency.
"""
import base64
import zlib
import hashlib
import numpy as np
from scipy.signal import correlate
from bisect import bisect_right
import json
import math
import re
from pathlib import Path
import signal
import subprocess
import tempfile
import time

RATE=48000
CHANNELS=2
FRAME_BYTES=2*CHANNELS
FRAGMENT_BYTES=RATE*FRAME_BYTES//50  # 20 ms, native sink format
TEMPLATE_SAMPLES=RATE*150//1000
SCORE_MIN=.60

def percentile(values):
    ordered=sorted(values)
    return {"n":len(ordered),"p95":ordered[math.ceil(.95*len(ordered))-1],"max":ordered[-1]}

def match_reference(fragment,reference):
    """SciPy FFT matched filter, normalized by the actual window energy.
    Use the complete first 150 ms (or the complete shorter stock clip).
    Zero lag is the original source's first sample, never its loudest peak.
    """
    data=np.asarray(fragment,dtype=np.float64);ref=np.asarray(reference,dtype=np.float64)
    n=len(ref);ref_energy=float(np.dot(ref,ref))
    if n==0 or ref_energy<n*16:raise RuntimeError("Silent reference")
    energy=np.concatenate(([0.],np.cumsum(data*data)))
    window_energy=energy[n:]-energy[:-n]
    dot=correlate(data,ref,mode="valid",method="fft")
    valid=(window_energy>=n*16)&(dot>0)
    if not np.any(valid):raise RuntimeError("No non-silent positively correlated output")
    scores=np.full(len(dot),-1.)
    scores[valid]=np.minimum(1.,dot[valid]**2/(ref_energy*window_energy[valid]))
    i=int(np.argmax(scores))
    return i,float(dot[i]/ref_energy),math.sqrt(window_energy[i]/n),float(scores[i])

def mono_frames(raw):
    """Preserve native sample alignment; downmix only after timestamped capture."""
    return np.frombuffer(raw,dtype="<i2").reshape(-1,CHANNELS).astype(np.float64).mean(axis=1)

# Direct packet dump: no muxer, -copyts, or timestamp offset. The timestamp
# comes from libavdevice's Pulse demuxer, alongside the same packet's PCM.
DUMP_ARGS=["-show_packets","-show_data","-show_entries","packet=pts_time,size,data","-of","compact=p=0:nk=0"]
HEX_LINE=re.compile(r"(?:^|\\n)([0-9a-f]{8}): ([0-9a-f]{2,4}(?: [0-9a-f]{2,4})*)  ")

def decode_dump(path):
    raw=bytearray();packets=[]
    # Ignore only an incomplete last line if the capture process received SIGINT
    # during printing. A malformed complete packet is an actual test failure.
    with Path(path).open("r",encoding="utf-8",errors="strict") as stream:
        for line in stream:
            if not line.endswith("\n"):break
            header,sep,dump=line.rstrip("\n").partition("|data=")
            if not sep:raise RuntimeError("Missing direct Pulse packet data: "+header[:160])
            fields=dict(item.split("=",1) for item in header.split("|"))
            size=int(fields["size"]);pts=float(fields["pts_time"])*1000
            payload=bytearray()
            for match in HEX_LINE.finditer(dump):
                if int(match.group(1),16)!=len(payload):raise RuntimeError("Pulse packet hex offset mismatch")
                payload.extend(bytes.fromhex(match.group(2)))
            if size<=0 or size%FRAME_BYTES or len(payload)!=size or not math.isfinite(pts):
                raise RuntimeError("Pulse packet/sample mismatch "+json.dumps({"declared":size,"decoded":len(payload),"ptsMs":pts}))
            if packets and pts<=packets[-1][0]:
                raise RuntimeError("Nonmonotonic native Pulse timestamp "+json.dumps({"previous":packets[-1][0],"next":pts}))
            packets.append((pts,len(raw)//FRAME_BYTES,size//FRAME_BYTES));raw.extend(payload)
    return bytes(raw),packets

def epoch_ms():return time.time_ns()/1e6

def stop_process(proc):
    if proc is None or proc.poll() is not None:return
    proc.send_signal(signal.SIGINT)
    try:proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        proc.kill();proc.wait()
        raise RuntimeError("Audio capture process failed to finish")

class Capture:
    def __init__(self, source="chain_puzzle.monitor"):
        self.temp=tempfile.TemporaryDirectory(prefix="02-l-pulse-")
        self.path=Path(self.temp.name)/"monitor.packets"
        self.log=Path(self.temp.name)/"ffprobe.log"
        self.silence_log=Path(self.temp.name)/"silence.log"
        self.source=source
        self.proc=None;self.silence=None;self.files=[];self.ready=None
    def __enter__(self):
        try:
            # Keep the isolated CI sink receiving zero PCM before the browser
            # creates a stream. This cannot satisfy waveform matching.
            sink=self.source.removesuffix(".monitor")
            self.started=epoch_ms()
            silence_err=self.silence_log.open("wb");self.files.append(silence_err)
            self.silence=subprocess.Popen(["ffmpeg","-nostdin","-hide_banner","-loglevel","warning","-re","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-c:a","pcm_s16le","-f","pulse","-device",sink,"-buffer_duration","20","chain-puzzle-preroll"],stdout=subprocess.DEVNULL,stderr=silence_err)
            err=self.log.open("wb");out=self.path.open("wb");self.files.extend([err,out])
            self.proc=subprocess.Popen(["stdbuf","-oL","ffprobe","-v","warning","-f","pulse","-sample_rate",str(RATE),"-channels",str(CHANNELS),"-fragment_size",str(FRAGMENT_BYTES),"-wallclock","1",*DUMP_ARGS,"-i",self.source],stdout=out,stderr=err)
            deadline=time.monotonic()+12
            while time.monotonic()<deadline:
                if self.proc.poll() is not None or self.silence.poll() is not None:
                    raise RuntimeError("Pulse pre-roll process stopped")
                _,packets=decode_dump(self.path)
                if packets:
                    first=packets[0][0];last=packets[-1][0]
                    if abs(first-self.started)>3000:
                        raise RuntimeError("Pulse direct PTS not on host epoch "+json.dumps({"captureStarted":self.started,"firstPacket":first,"hostNow":epoch_ms()}))
                    if last-first>=400 and abs(epoch_ms()-last)<=1500:
                        self.ready={"firstPacketEpochMs":first,"lastPacketEpochMs":last,"hostNow":epoch_ms(),"preRollMs":last-first,"packets":len(packets)}
                        print(json.dumps({"stage":"02-L","virtualOutputReady":self.ready},ensure_ascii=False),flush=True)
                        return self
                time.sleep(.1)
            raise RuntimeError("Pulse pre-roll had no verified 400ms native PTS coverage")
        except Exception as e:
            print(json.dumps({"stage":"02-L","captureStartupFailure":str(e),"captureStarted":self.started,"hostNow":epoch_ms(),"ffprobe":self.log.read_text(errors="replace") if self.log.exists() else "", "silence":self.silence_log.read_text(errors="replace") if self.silence_log.exists() else ""}),flush=True)
            try:self.stop()
            finally:self.temp.cleanup()
            raise
    def stop(self):
        try:
            stop_process(self.proc)
        finally:
            try:stop_process(self.silence)
            finally:
                for f in self.files:
                    if not f.closed:f.close()
    def __exit__(self,*args):
        try:self.stop()
        finally:self.temp.cleanup()
    def decode(self):
        raw,packets=decode_dump(self.path)
        if not packets or (len(raw)==0):raise RuntimeError("No timestamped virtual output packets")
        return raw,packets
    def analyze(self,root,result):
        # Preserve the full search window after the last rendered stage.
        if self.proc is not None and self.proc.poll() is None:
            time.sleep(.65)
        self.stop()
        raw,packets=self.decode()
        origin=result["timeOrigin"]
        starts=[p[0] for p in packets];indices=[p[1] for p in packets]
        end_ms=starts[-1]+packets[-1][2]*1000/RATE
        first_draw=origin+result["samples"][0]["drawAt"]
        last_draw=origin+result["samples"][-1]["drawAt"]
        gaps=[packets[i+1][0]-(p[0]+p[2]*1000/RATE) for i,p in enumerate(packets[:-1])]
        coverage={"firstPacketEpochMs":starts[0],"lastPacketEndEpochMs":end_ms,"firstDrawEpochMs":first_draw,"lastDrawEpochMs":last_draw,"packets":len(packets),"sampleCount":len(raw)//FRAME_BYTES,"maxPacketGapMs":max(gaps,default=0),"maxPacketOverlapMs":max([-g for g in gaps],default=0),"preRoll":self.ready}
        print(json.dumps({"stage":"02-L","virtualOutputCoverage":coverage},ensure_ascii=False),flush=True)
        if starts[0]>first_draw-200 or end_ms<last_draw+300+1000*TEMPLATE_SAMPLES/RATE:
            raise RuntimeError("Capture missing required window "+json.dumps(coverage))
        if max(gaps,default=0)>50 or min(gaps,default=0)<-50:
            raise RuntimeError("Native Pulse packet time discontinuity "+json.dumps(coverage))
        def position(ms):
            j=bisect_right(starts,ms)-1
            if j<0 or ms>=end_ms:raise RuntimeError("Capture outside native PTS range "+json.dumps({"requestedEpochMs":ms,**coverage}))
            start,offset,n=packets[j]
            sample=round((ms-start)*RATE/1000)
            # For a small transport timestamp gap use the actual next packet;
            # this only defines the search interval, never the measured match PTS.
            if sample>=n and j+1<len(packets):return packets[j+1][1]
            return offset+max(0,min(n-1,sample))
        def stamp(index):
            j=bisect_right(indices,index)-1
            if j<0:raise RuntimeError("Invalid match index")
            start,offset,n=packets[j]
            if index>=offset+n:raise RuntimeError("Match outside captured pulse packet")
            return start+(index-offset)*1000/RATE
        refs={}
        for chain in range(1,20):
            path=Path(root)/"stage"/"puyopuyo"/"assets"/"audio"/"se"/f"chain-{chain:02d}.wav"
            reference=subprocess.check_output(["ffmpeg","-v","error","-i",str(path),"-ar",str(RATE),"-ac","1","-f","s16le","-"])
            ref=np.frombuffer(reference,dtype="<i2").astype(np.float64)
            if len(ref)<RATE//20:raise RuntimeError("Reference SE shorter than 50ms: "+str(chain))
            refs[chain]=ref[:TEMPLATE_SAMPLES]
        matches=[];failures=[];previous=-1
        mono=mono_frames(raw)
        for sample in result["samples"]:
            target=origin+sample["drawAt"]
            reference=refs[sample["chain"]]
            # Search the same full onset window, then retain the whole reference
            # following each candidate. Packet PTS, not request time, gives lag.
            lo=position(target-200);hi=position(target+300)+len(reference)
            if hi>len(mono) or hi-lo<len(reference):raise RuntimeError("Insufficient output window")
            try:
                match,factor,rms,correlation=match_reference(mono[lo:hi],reference)
                index=lo+match;output=stamp(index)
                initial=mono[index:index+RATE//20]
                early=reference[:RATE//20]
                denominator=float(np.dot(initial,initial)*np.dot(early,early))
                early_score=float(np.dot(initial,early)**2/denominator) if denominator>0 else 0.
                row={"board":sample["board"],"chain":sample["chain"],"drawEpochMs":target,"outputEpochMs":output,"absoluteDifferenceMs":abs(output-target),"gain":factor,"rms":rms,"matchScore":correlation,"first50msScore":early_score,"referenceMs":len(reference)*1000/RATE}
                if correlation<SCORE_MIN or index<=previous:
                    row["failure"]="correlation or chronological order"
                    failures.append(row)
                else:
                    previous=index
                    matches.append(row)
            except RuntimeError as e:
                row={"board":sample["board"],"chain":sample["chain"],"drawEpochMs":target,"failure":str(e)}
                failures.append(row)
            # All 95 results, including failing windows, are kept in the job log.
            print(json.dumps({"stage":"02-L","virtualOutputMatch":row},ensure_ascii=False),flush=True)
            if "failure" in row and len(failures)<=3:
                # Recoverable exact runner-generated PCM and native packet map
                # for offline diagnosis, not a substitute for current evidence.
                data=raw[lo*FRAME_BYTES:hi*FRAME_BYTES]
                window_packets=[p for p in packets if p[1]+p[2]>lo and p[1]<hi]
                enc=base64.b64encode(zlib.compress(data,9)).decode("ascii")
                key=f"{sample['board']}:{sample['chain']}"
                chunks=[enc[i:i+4000] for i in range(0,len(enc),4000)]
                print(json.dumps({"stage":"02-L","failedPCM":{"key":key,"lo":lo,"hi":hi,"rate":RATE,"channels":CHANNELS,"packets":window_packets,"sha256":hashlib.sha256(data).hexdigest(),"chunks":len(chunks)}},ensure_ascii=False),flush=True)
                for i,chunk in enumerate(chunks):
                    print(json.dumps({"stage":"02-L","pcmChunk":{"key":key,"i":i,"zlibBase64":chunk}}),flush=True)
        if failures:
            raise RuntimeError("Unmatched actual output "+json.dumps({"matched":len(matches),"failed":len(failures),"failures":failures}))
        stats=percentile([m["absoluteDifferenceMs"] for m in matches])
        return {"source":self.source,"sampleRate":RATE,"channels":CHANNELS,"fragmentBytes":FRAGMENT_BYTES,"packets":len(packets),"samples":len(raw)//FRAME_BYTES,"firstPacketEpochMs":starts[0],"lastPacketEpochMs":starts[-1],"matches":matches,"timing":stats,"physical":"NOT_RUN"}
