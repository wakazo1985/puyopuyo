"""Deterministic test of direct packet parsing, coverage, and SE matching.
Synthetic PCM/PTS only, not a browser or a physical audio measurement.
"""
import random
import re
import struct
import subprocess
import tempfile
import wave
import argparse
import numpy as np
from pathlib import Path
from pulse_output import Capture, RATE, CHANNELS, FRAME_BYTES, TEMPLATE_SAMPLES, DUMP_ARGS, decode_dump, match_reference, SCORE_MIN

def run(stock_dir=None):
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp);out=root/"stage/puyopuyo/assets/audio/se";out.mkdir(parents=True)
        refs={}
        for n in range(1,20):
            path=out/f"chain-{n:02d}.wav"
            if stock_dir:
                path.write_bytes((stock_dir/path.name).read_bytes())
                ref=subprocess.check_output(["ffmpeg","-v","error","-i",str(path),"-ar",str(RATE),"-ac","1","-f","s16le","-"])
            else:
                rng=random.Random(n)
                vals=[round(rng.uniform(-5000,5000)*min(1,i/30)) for i in range(TEMPLATE_SAMPLES+500)]
                ref=struct.pack("<%dh"%len(vals),*vals)
                with wave.open(str(path),"wb") as w:
                    w.setnchannels(1);w.setsampwidth(2);w.setframerate(RATE);w.writeframes(ref)
            refs[n]=np.frombuffer(ref,dtype="<i2").astype(np.float64)
        # Explicit unrelated signal cannot pass the unchanged score threshold.
        rng=np.random.default_rng(858)
        n=min(TEMPLATE_SAMPLES,len(refs[1]))
        unrelated=rng.integers(-3000,3000,n+RATE//20).astype(np.float64)
        assert match_reference(unrelated,refs[1][:n])[3]<SCORE_MIN
        origin=1797480000000
        samples=[];raw=np.zeros((RATE*32,CHANNELS),dtype="<i2")
        for k in range(95):
            chain=k%19+1;draw=500+k*320;idx=round((draw+40)*RATE/1000)
            # Stock fixture: same production gain, truncated at the next chain
            # request, deterministic low-level noise; no actual device claim.
            r=refs[chain][:RATE*320//1000]
            if stock_dir:
                rng=np.random.default_rng(k)
                r=r*.096+rng.normal(0,1.5,len(r))
            raw[idx:idx+len(r),:]=np.round(r).astype("<i2")[:,None]
            samples.append({"board":str(k//19),"chain":chain,"drawAt":draw})
        raw=raw.tobytes()
        def dump(c,data,offset=origin):
            pcm=root/"trace.pcm";pcm.write_bytes(data);nut=root/"trace.nut"
            subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ar",str(RATE),"-ac",str(CHANNELS),"-i",str(pcm),"-output_ts_offset",str(offset/1000),"-c:a","pcm_s16le","-f","nut",str(nut)],check=True)
            with c.path.open("wb") as f:
                subprocess.run(["ffprobe","-v","error","-select_streams","a:0",*DUMP_ARGS,str(nut)],stdout=f,check=True)
        c=Capture()
        try:
            dump(c,raw)
            decoded,packets=decode_dump(c.path)
            assert decoded==raw and packets[0][0]==origin
            result=c.analyze(root,{"timeOrigin":origin,"samples":samples})
            assert result["timing"]["n"]==95 and abs(result["timing"]["p95"]-40)<.1 and abs(result["timing"]["max"]-40)<.1,result["timing"]
            # A partial last line is not counted; all complete packets remain exact.
            original=c.path.read_bytes()
            with c.path.open("ab") as f:f.write(b"pts_time=partial")
            assert decode_dump(c.path)==(decoded,packets)
            c.path.write_bytes(original)
            # A missing time window must fail, never clamp to first/last packet.
            for bad_origin in (origin-1000,origin+2000):
                try:c.analyze(root,{"timeOrigin":bad_origin,"samples":samples})
                except RuntimeError as e:assert "Capture missing required window" in str(e),str(e)
                else:raise AssertionError("Missing window passed")
            dump(c,bytes(len(raw)))
            try:c.analyze(root,{"timeOrigin":origin,"samples":samples})
            except RuntimeError as e:assert "Unmatched actual output" in str(e) and "No non-silent" in str(e),str(e)
            else:raise AssertionError("Silence passed")
            damaged=re.sub(rb"size=(\d+)",lambda m:b"size="+str(int(m.group(1))-FRAME_BYTES).encode(),original,count=1)
            assert damaged!=original
            c.path.write_bytes(damaged)
            try:decode_dump(c.path)
            except RuntimeError as e:assert "packet/sample mismatch" in str(e),str(e)
            else:raise AssertionError("Damaged packet passed")
            print(("STOCK SYNTHETIC" if stock_dir else "SYNTHETIC")+": native stereo PCM exact, absolute PTS exact, 95/95 at 40ms, partial tail ignored, two missing windows rejected, silence rejected, size corruption and unrelated waveform rejected",flush=True)
        finally:c.temp.cleanup()

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--stock",type=Path)
    run(parser.parse_args().stock)
