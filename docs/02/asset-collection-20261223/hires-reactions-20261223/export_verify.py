#!/usr/bin/env python3
"""Native source reaction art validation and 1024px independent PNG export.
ImageMagick performs only raster format conversion/downsampling; Pillow measures actual source.
The original images are not overwritten. A rejected source is never accepted through padding.
"""
import json,hashlib,subprocess,shutil
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parent
ids=['rino','sera','pom','miha','val','neu']; poses=['idle','select','start','chain','hit','danger','win','lose','ability','fusion']
IM=shutil.which('magick') or shutil.which('convert')
assert IM
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inspect(p):
    im=Image.open(p);im.load()
    a=im.convert('RGBA').getchannel('A');h=a.histogram();w,hg=im.size
    bbox=a.point(lambda x:255 if x>128 else 0).getbbox()
    transparent=h[0]/(w*hg);opaque=sum(h[250:])/(w*hg)
    touched=not bbox or bbox[0]==0 or bbox[1]==0 or bbox[2]==w or bbox[3]==hg
    return {'size':[w,hg],'format':im.format,'mode':im.mode,'transparent_ratio':transparent,'opaque_ratio':opaque,'visible_bbox':bbox,'edge_contact':touched}
rows=[]
for c in ids:
    for pose in poses:
        src=P/'source'/c/(pose+'.png')
        item={'id':f'char.{c}.{pose}','source':str(src.relative_to(P))}
        if not src.is_file():rows.append({**item,'status':'MISSING'});continue
        i=inspect(src);item.update({'native':i,'source_sha256':sha(src)})
        errors=[]
        if min(i['size'])<1024:errors.append('native source below 1024')
        if i['transparent_ratio']<.15:errors.append('too little true alpha')
        if i['opaque_ratio']<.01:errors.append('no visible foreground')
        if i['edge_contact']:errors.append('source boundary contact')
        if errors:rows.append({**item,'status':'REJECTED','reasons':errors});continue
        dest=P/'export'/c/(pose+'.png');dest.parent.mkdir(parents=True,exist_ok=True)
        subprocess.run([IM,str(src),'-filter','Lanczos','-resize','1024x1024','-background','none','-gravity','center','-extent','1024x1024','-define','png:color-type=6','-define','png:exclude-chunks=date,time',str(dest)],check=True)
        final=inspect(dest)
        assert final['size']==[1024,1024] and not final['edge_contact'] and final['transparent_ratio']>.1
        rows.append({**item,'status':'TECHNICAL_PASS','export':str(dest.relative_to(P)),'export_sha256':sha(dest),'output':final})
report={'required':60,'native_source_count':sum('native' in r for r in rows),'technical_pass':sum(r['status']=='TECHNICAL_PASS' for r in rows),'rejected':sum(r['status']=='REJECTED' for r in rows),'missing':sum(r['status']=='MISSING' for r in rows),'scope':'Native source resolution, PNG decode, alpha, boundary and output size. Visual identity/pose approval and actual game rendering remain separate.','rows':rows}
(P/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print({k:v for k,v in report.items() if k!='rows'})
