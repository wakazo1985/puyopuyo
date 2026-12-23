#!/usr/bin/env python3
"""Preserve original WAVs; make explicit-reading, slightly slower candidate WAVs
for eight unresolved recognition cases using the same official Nemo style/engine.
Never auto-replace the supplied game voices based on an ASR comparison."""
from pathlib import Path
import json,urllib.request,urllib.parse,io,wave,hashlib,struct
P=Path(__file__).resolve().parent
readings={
'voice.rino.ability':'おいかぜびん！',
'voice.sera.fusion':'ざひょうをとうごう。',
'voice.miha.chain.mid':'わおんになった！',
'voice.miha.danger':'はくをとりなおそう。',
'voice.val.ability':'けっしょうをほじゅう！',
'voice.neu.start':'たねをまこう。',
'voice.neu.chain.low':'めがでたよ。',
'voice.neu.lose':'またたねをまこう。'
}
def call(route,data=None):
    return urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:50021'+route,data=data,headers={'Content-Type':'application/json'}),timeout=90).read()
lines={x['id']:x for x in json.loads((P/'voice-lines.json').read_text())}
rows=[]
for id,reading in readings.items():
    m=lines[id];sid=m['styleId'];_,c,event=id.split('.',2)
    def query(t): return json.loads(call('/audio_query?'+urllib.parse.urlencode({'text':t,'speaker':sid}),b''))
    q0=query(m['text']);q=query(reading);q['speedScale']=0.90
    raw=call('/synthesis?'+urllib.parse.urlencode({'speaker':sid}),json.dumps(q,ensure_ascii=False).encode())
    with wave.open(io.BytesIO(raw),'rb') as w:
        assert (w.getnchannels(),w.getsampwidth(),w.getframerate())==(1,2,24000)
        f=w.getnframes();samples=list(struct.iter_unpack('<h',w.readframes(f)));assert any(n[0] for n in samples)
    dst=P/'pronunciation-candidates'/c/(event+'.wav');dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(raw)
    orig=P/'voices'/c/(event+'.wav')
    rows.append({'id':id,'text':m['text'],'explicit_reading':reading,'styleId':sid,'original_engine_kana':q0.get('kana'),'candidate_engine_kana':q.get('kana'),'speedScale':.90,'original_sha256':hashlib.sha256(orig.read_bytes()).hexdigest(),'candidate_sha256':hashlib.sha256(raw).hexdigest(),'candidate_frames':f,'file':str(dst.relative_to(P)),'candidate_query':q})
print('Nemo version',json.loads(call('/version')),'candidate wavs',len(rows),flush=True)
(P/'pronunciation-candidate-manifest.json').write_text(json.dumps({'engine':json.loads(call('/version')),'count':len(rows),'scope':'Explicit reading, same style ID, original untouched; ASR and human listening separate.','rows':rows},ensure_ascii=False,indent=2)+'\n')
