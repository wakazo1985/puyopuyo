import json,hashlib, pathlib, wave, struct, math
p=pathlib.Path(__file__).resolve().parent
lines=json.loads((p/'voice-lines.json').read_text())
rows=[]
for line in lines:
    f=p/'voices'/(line["id"].replace("voice.","").replace(".","/",1)+".wav")
    with wave.open(str(f),"rb") as w:
        sr,n,nch,width=w.getframerate(),w.getnframes(),w.getnchannels(),w.getsampwidth()
        assert n>0 and width==2 and nch>=1
        vals=struct.unpack("<"+"h"*(n*nch),w.readframes(n))
        peak=max(abs(v) for v in vals); rms=math.sqrt(sum(v*v for v in vals)/len(vals))
        assert rms>0 and peak>0
    rows.append({"id":line["id"],"text":line["text"],"styleId":line["styleId"],"file":str(f.relative_to(p)),"sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"frames":n,"rate":sr,"channels":nch,"duration":n/sr,"peak":peak,"rms":rms})
assert len(rows)==72 and len({r["id"] for r in rows})==72 and len({r["styleId"] for r in rows})==6
(p/'voice-verification.json').write_text(json.dumps({"engine":"VOICEVOX Nemo 0.26.0","credit":"VOICEVOX Nemo","file_count":len(rows),"listening_review":"NOT_RUN","items":rows},ensure_ascii=False,indent=2)+"\n")
print("Verified",len(rows),"non-silent PCM WAVs / six style IDs")
