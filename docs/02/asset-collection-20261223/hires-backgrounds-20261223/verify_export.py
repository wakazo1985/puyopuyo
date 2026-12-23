#!/usr/bin/env python3
"""Full-frame regenerated source layers. Export only structurally suitable source.
The native resolution is measured separately from 1920x1080 raster dimensions.
"""
from pathlib import Path
import json,subprocess,shutil,hashlib
from PIL import Image
P=Path(__file__).resolve().parent
STAGES=['common','rino','sera','pom','miha','val','neu']
IM=shutil.which('magick') or shutil.which('convert')
assert IM
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def info(p):
    i=Image.open(p);i.load();a=i.convert('RGBA').getchannel('A');h=a.histogram();w,z=i.size
    return {'native_dimensions':[w,z],'aspect':w/z,'transparent_ratio':h[0]/(w*z),'opaque_ratio':sum(h[250:])/(w*z)}
rows=[]
for s in STAGES:
    for k in ['far','mid','front']:
        src=P/'source'/s/(k+'.png');m={'id':f'stage.{s}.{k}','source':str(src.relative_to(P))}
        if not src.is_file():rows.append({**m,'status':'MISSING'});continue
        a=info(src);m.update({'source_sha256':sha(src),'native':a})
        reasons=[]
        if a['native_dimensions'][0]<1440 or a['native_dimensions'][1]<810:reasons.append('source too small')
        if abs(a['aspect']-16/9)>.12:reasons.append('source not 16:9')
        if k=='far' and a['opaque_ratio']<.995:reasons.append('far not opaque')
        if k!='far' and (a['transparent_ratio']<.15 or a['opaque_ratio']<.01):reasons.append('overlay alpha not suitable')
        if reasons:rows.append({**m,'status':'REJECTED','reasons':reasons});continue
        out=P/'export'/'layers'/s/(k+'.png');out.parent.mkdir(parents=True,exist_ok=True)
        subprocess.run([IM,str(src),'-filter','Lanczos','-resize','1920x1080^','-gravity','Center','-extent','1920x1080','-define','png:color-type=2' if k=='far' else 'png:color-type=6','-define','png:exclude-chunks=date,time',str(out)],check=True)
        q=info(out);assert q['native_dimensions']==[1920,1080]
        rows.append({**m,'status':'TECHNICAL_PASS','output':str(out.relative_to(P)),'output_sha256':sha(out),'output_info':q,'native_1920x1080':a['native_dimensions'][0]>=1920 and a['native_dimensions'][1]>=1080})
comps=[]
for s in STAGES:
    ls=[P/'export/layers'/s/(k+'.png') for k in ['far','mid','front']]
    if not all(any(r['id']==f'stage.{s}.{k}' and r['status']=='TECHNICAL_PASS' for r in rows) for k in ['far','mid','front']):continue
    dst=P/'export/composites'/(s+'.png');dst.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run([IM,str(ls[0]),str(ls[1]),'-compose','over','-composite',str(ls[2]),'-compose','over','-composite','-alpha','off',str(dst)],check=True)
    assert info(dst)['native_dimensions']==[1920,1080];comps.append({'stage':s,'output':str(dst.relative_to(P)),'sha256':sha(dst)})
report={'required':21,'source_count':sum('native' in r for r in rows),'technical_pass':sum(r['status']=='TECHNICAL_PASS' for r in rows),'native_1920x1080_pass':sum(r.get('native_1920x1080',False) for r in rows),'rejected':sum(r['status']=='REJECTED' for r in rows),'missing':sum(r['status']=='MISSING' for r in rows),'composited':len(comps),'scope':'Independent new full-frame source and raster export; native resolution is not conflated with output dimensions. Layer placement and final visual approval separately reviewed.','rows':rows,'composites':comps}
(P/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print({k:v for k,v in report.items() if k not in ['rows','composites']})
