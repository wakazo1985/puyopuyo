"""Independent Linux virtual-sink capture for the pinned WebKit GStreamer clock bug.
No product/audio API replacement. FFmpeg pulse packet PTS uses the host clock
and actual stream latency; the 95 measured waveforms must match stock SE.
This is digital virtual-output evidence, never physical speaker latency.
"""
from array import array
from itertools import accumulate
from operator import mul
from bisect import bisect_right
import json
import math
from pathlib import Path
import signal
import subprocess
import tempfile
import time

RATE=8000
FRAGMENT_BYTES=320
TEMPLATE_SAMPLES=400

def percentile(values):
    ordered=sorted(values)
    return {"n":len(ordered),"p95":ordered[math.ceil(.95*len(ordered))-1],"max":ordered[-1]}

def match_reference(fragment,reference):
    """Positive normalized waveform correlation with a real signal energy floor."""
    data=array("h",fragment);ref=array("h",reference)
    n=len(ref);ref_energy=sum(x*x for x in ref)
    if n==0 or ref_energy<n*16:raise RuntimeError("Silent reference")
    energy=[0,*accumulate(x*x for x in data)]
    best=None;score=-1
    for i in range(len(data)-n+1):
        signal_energy=energy[i+n]-energy[i]
        if signal_energy<n*16:continue
        dot=sum(map(mul,ref,data[i:i+n]))
        if dot<=0:continue
        correlation=dot*dot/(ref_energy*signal_energy)
        if correlation>score:
            best=(i,dot/ref_energy,math.sqrt(signal_energy/n),correlation)
            score=correlation
    if best is None:raise RuntimeError("No non-silent positively correlated output")
    return best

class Capture:
    def __init__(self, source="chain_puzzle.monitor"):
        self.temp=tempfile.TemporaryDirectory(prefix="02-l-pulse-")
        self.path=Path(self.temp.name)/"monitor.nut"
        self.log=Path(self.temp.name)/"ffmpeg.log"
        self.source=source
        self.proc=None
    def __enter__(self):
        self.stderr=self.log.open("wb")
        self.proc=subprocess.Popen(["ffmpeg","-nostdin","-hide_banner","-loglevel","warning","-y","-copyts","-f","pulse","-sample_rate",str(RATE),"-channels","1","-fragment_size",str(FRAGMENT_BYTES),"-wallclock","1","-i",self.source,"-c:a","pcm_s16le","-avoid_negative_ts","disabled","-f","nut",str(self.path)],stdout=subprocess.DEVNULL,stderr=self.stderr)
        time.sleep(.6)
        if self.proc.poll() is not None:
            raise RuntimeError("Pulse capture failed: "+self.log.read_text(errors="replace"))
        return self
    def stop(self):
        if self.proc is not None and self.proc.poll() is None:
            self.proc.send_signal(signal.SIGINT)
            try:self.proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                self.proc.kill();self.proc.wait();raise RuntimeError("Pulse capture failed to finish")
        if not self.stderr.closed:self.stderr.close()
        if not self.path.exists():raise RuntimeError("No virtual output recording: "+self.log.read_text(errors="replace"))
    def __exit__(self,*args):
        try:self.stop()
        finally:self.temp.cleanup()
    def decode(self):
        meta=json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","a:0","-show_packets","-show_entries","packet=pts_time,size","-of","json",str(self.path)]))
        raw=subprocess.check_output(["ffmpeg","-v","error","-i",str(self.path),"-map","0:a:0","-c:a","pcm_s16le","-f","s16le","-"])
        packets=[];offset=0
        for p in meta["packets"]:
            size=int(p["size"]);pts=float(p["pts_time"])*1000
            if size<=0 or size%2 or (packets and pts<=packets[-1][0]):raise RuntimeError("Invalid Pulse audio packet timestamp")
            packets.append((pts,offset,size//2));offset+=size//2
        if not packets or offset*2!=len(raw):raise RuntimeError("Pulse packet/sample mismatch")
        return raw,packets
    def analyze(self,root,result):
        self.stop()
        raw,packets=self.decode()
        origin=result["timeOrigin"]
        starts=[p[0] for p in packets];indices=[p[1] for p in packets]
        def position(ms):
            j=bisect_right(starts,ms)-1
            if j<0 or j>=len(packets):raise RuntimeError("Capture does not cover draw event")
            start,offset,n=packets[j]
            return offset+max(0,min(n-1,round((ms-start)*RATE/1000)))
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
            if len(reference)<TEMPLATE_SAMPLES*2:raise RuntimeError("Reference SE shorter than template: "+str(chain))
            refs[chain]=reference[:TEMPLATE_SAMPLES*2]
        matches=[];previous=-1
        for sample in result["samples"]:
            target=origin+sample["drawAt"]
            lo=position(target-200);hi=position(target+300)
            if hi-lo<TEMPLATE_SAMPLES:raise RuntimeError("Insufficient output window")
            reference=refs[sample["chain"]]
            segment=raw[lo*2:hi*2]
            match,factor,rms,correlation=match_reference(segment,reference)
            index=lo+match
            # Reject silence, unrelated signals and ambiguous ordering.
            # Do not derive a timestamp from a requested event without PCM.
            if correlation<.60 or index<=previous:
                raise RuntimeError("Unmatched actual output "+json.dumps({"board":sample["board"],"chain":sample["chain"],"factor":factor,"rms":rms,"score":correlation}))
            previous=index
            output=stamp(index)
            matches.append({"board":sample["board"],"chain":sample["chain"],"drawEpochMs":target,"outputEpochMs":output,"absoluteDifferenceMs":abs(output-target),"gain":factor,"rms":rms,"matchScore":correlation})
        stats=percentile([m["absoluteDifferenceMs"] for m in matches])
        return {"source":self.source,"sampleRate":RATE,"fragmentBytes":FRAGMENT_BYTES,"packets":len(packets),"samples":len(raw)//2,"firstPacketEpochMs":starts[0],"lastPacketEpochMs":starts[-1],"matches":matches,"timing":stats,"physical":"NOT_RUN"}
