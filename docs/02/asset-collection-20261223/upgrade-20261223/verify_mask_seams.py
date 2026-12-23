#!/usr/bin/env python3
"""Exhaustive candidacy check of all same-color touching mask combinations."""
from PIL import Image
from pathlib import Path
import io,zipfile,json
P=Path(__file__).resolve().parent
n=0; bad=[]; mins=[]
for c in range(1,6):
    with zipfile.ZipFile(P.parent/f'pieces/masks-color-{c}.zip') as z:
        a={m:Image.open(io.BytesIO(z.read(f'pieces/masks/puyo.color.{c}.mask.{m}.png'))).getchannel('A') for m in range(16)}
    for left,right,box1,box2 in [(2,8,(127,0,128,128),(0,0,1,128)),(4,1,(0,127,128,128),(0,0,128,1))]:
        for m in range(16):
            if not m&left:continue
            for q in range(16):
                if not q&right:continue
                A=list(a[m].crop(box1).getdata()); B=list(a[q].crop(box2).getdata())
                overlaps=sum(x>128 and y>128 for x,y in zip(A,B)); n+=1;mins.append(overlaps)
                if not overlaps:bad.append([c,m,q])
result={'pairs':n,'overlap_pass':n-len(bad),'no_overlap':bad,'minimum_overlap_pixels':min(mins),'maximum_overlap_pixels':max(mins),'scope':'Opaque edge overlap at full 128x128 tile adjacency; no claim of visually seamless product rendering.'}
assert n==640 and not bad
(P/'mask-seam-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result))
