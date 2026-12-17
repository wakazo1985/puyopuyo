"""Deterministic test of direct packet parsing, coverage, and SE matching.
Synthetic PCM/PTS only, not a browser or a physical audio measurement.
"""
import random
import re
import struct
import subprocess
import tempfile
import wave
from pathlib import Path
from pulse_output import Capture, RATE, TEMPLATE_SAMPLES, DUMP_ARGS, decode_dump

def run():
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp);out=root/"stage/puyopuyo/assets/audio/se";out.mkdir(parents=True)
        refs={}
        for n in range(1,20):
            rng=random.Random(n)
            vals=[round(rng.uniform(-5000,5000)*min(1,i/30)) for i in range(TEMPLATE_SAMPLES+500)]
            ref=struct.pack("<%dh"%len(vals),*vals);refs[n]=ref
            with wave.open(str(out/f"chain-{n:02d}.wav"),"wb") as w:
                w.setnchannels(1);w.setsampwidth(2);w.setframerate(RATE);w.writeframes(ref)
        origin=1797480000000
        samples=[];raw=bytearray(RATE*2*32)
        for k in range(95):
            chain=k%19+1;draw=500+k*320;idx=round((draw+40)*RATE/1000)
            raw[idx*2:idx*2+len(refs[chain])]=refs[chain]
            samples.append({"board":str(k//19),"chain":chain,"drawAt":draw})
        def dump(c,data,offset=origin):
            pcm=root/"trace.pcm";pcm.write_bytes(data);nut=root/"trace.nut"
            subprocess.run(["ffmpeg","-y","-v","error","-f","s16le","-ar",str(RATE),"-ac","1","-i",str(pcm),"-output_ts_offset",str(offset/1000),"-c:a","pcm_s16le","-f","nut",str(nut)],check=True)
            with c.path.open("wb") as f:
                subprocess.run(["ffprobe","-v","error","-select_streams","a:0",*DUMP_ARGS,str(nut)],stdout=f,check=True)
        c=Capture()
        try:
            dump(c,raw)
            decoded,packets=decode_dump(c.path)
            assert decoded==raw and packets[0][0]==origin
            result=c.analyze(root,{"timeOrigin":origin,"samples":samples})
            assert result["timing"]=={"n":95,"p95":40.0,"max":40.0},result["timing"]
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
            except RuntimeError as e:assert "No non-silent" in str(e),str(e)
            else:raise AssertionError("Silence passed")
            damaged=re.sub(rb"size=(\d+)",lambda m:b"size="+str(int(m.group(1))-2).encode(),original,count=1)
            assert damaged!=original
            c.path.write_bytes(damaged)
            try:decode_dump(c.path)
            except RuntimeError as e:assert "packet/sample mismatch" in str(e),str(e)
            else:raise AssertionError("Damaged packet passed")
            print("SYNTHETIC: direct PCM exact, absolute PTS exact, 95/95 at 40ms, partial tail ignored, two missing windows rejected, silence rejected, size corruption rejected",flush=True)
        finally:c.temp.cleanup()

if __name__=="__main__":run()
