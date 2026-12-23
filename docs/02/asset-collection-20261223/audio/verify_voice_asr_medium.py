#!/usr/bin/env python3
"""Independent Japanese speech recognition screening of generated VOICEVOX Nemo WAV.
A mismatch is a review candidate, not proof of a synthesis/pronunciation fault.
No generated reference sentence is passed to the decoder.
"""
from pathlib import Path
import json,unicodedata,hashlib,re,importlib.metadata,os,sys,subprocess
import numpy as np
from huggingface_hub import HfApi,snapshot_download
from faster_whisper import WhisperModel
from pykakasi import kakasi
P=Path(__file__).resolve().parent
rows=json.loads((P/'voice-lines.json').read_text())
assert len(rows)==72
prior=json.loads((P/'voice-asr-screening.json').read_text())
review={x['id'] for x in prior['rows'] if x['result']=='manual_review'}
rows=[r for r in rows if r['id'] in review]
assert len(rows)==23
target="Systran/faster-whisper-medium"
revision=HfApi().model_info(target).sha
directory=snapshot_download(target,revision=revision)
model=WhisperModel(directory,device="cpu",compute_type="int8",cpu_threads=4,num_workers=1)
kk=kakasi()
def clean(s):
    return ''.join(c for c in unicodedata.normalize('NFKC',s) if unicodedata.category(c)[0] not in 'PZS')
def reading(s):return clean(''.join(x['hira'] for x in kk.convert(clean(s))))
def distance(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        e=[i]
        for j,y in enumerate(b,1): e.append(min(e[-1]+1,d[j]+1,d[j-1]+int(x!=y)))
        d=e
    return d[-1]
out=[]
for m in rows:
    _,c,p=m['id'].split('.',2)
    f=P/'voices'/c/(p+'.wav')
    samples=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-ar','16000','-ac','1','-f','f32le','pipe:1']),dtype=np.float32).copy()
    seg,_=model.transcribe(samples,language='ja',task='transcribe',beam_size=5,condition_on_previous_text=False,vad_filter=False,temperature=0.0)
    seg=list(seg)
    heard=''.join(s.text for s in seg).strip()
    a,b=reading(m['text']),reading(heard)
    exact=clean(m['text'])==clean(heard)
    kana=bool(a) and a==b
    entry={'id':m['id'],'expected':m['text'],'recognized':heard,'expected_reading':a,'recognized_reading':b,'exact_normalized':exact,'reading_match':kana,'reading_edit_distance':distance(a,b),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'result':'asr_match' if exact or kana else 'manual_review','segments':[{'start':s.start,'end':s.end,'avg_logprob':s.avg_logprob,'no_speech_prob':s.no_speech_prob} for s in seg]}
    out.append(entry)
    print(m['id'],m['text'],heard,entry['result'],flush=True)
report={'model':target,'revision':revision,'faster_whisper_version':importlib.metadata.version('faster-whisper'),'input_count':len(out),'asr_match':sum(m['result']=='asr_match' for m in out),'manual_review':sum(m['result']=='manual_review' for m in out),'scope':'ASR screening only; not subjective listening, pronunciation/accent or physical device acceptance. Short expressive clips can cause ASR mistakes. No expected text provided to ASR.','rows':out}
(P/'voice-asr-medium-review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print({k:v for k,v in report.items() if k!='rows'},flush=True)
