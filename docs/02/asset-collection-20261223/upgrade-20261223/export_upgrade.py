#!/usr/bin/env python3
"""Export asset candidates only, not application code. ImageMagick for technical raster export.
Pillow is used only for reading, alpha/boundary measurements and independent verification.
Original source sheets and all previous assets are preserved.
"""
from pathlib import Path
from PIL import Image
import subprocess, shutil, hashlib, json, zipfile, io, sys
P=Path(__file__).resolve().parent
OLD=P.parent
SOURCE=P/"source"
OUT=P/"export"
WORK=P/"working"
IM=shutil.which("magick") or shutil.which("convert")
assert IM, "ImageMagick not installed"
ids=["rino","sera","pom","miha","val","neu"]
poses="base portrait idle select start chain hit danger win lose ability fusion".split()
repairs="chain hit danger lose ability fusion".split()
def cmd(*args):
    subprocess.run([IM,*map(str,args)],check=True,stdout=subprocess.DEVNULL)
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def image(p):
    im=Image.open(p); im.load(); return im
def alpha(p):
    im=image(p).convert("RGBA"); a=im.getchannel("A")
    b=a.point(lambda n:255 if n>128 else 0).getbbox()
    assert b, ("empty alpha",p)
    return {"size":list(im.size),"bbox":list(b),"edge_contact":b[0]==0 or b[1]==0 or b[2]==im.width or b[3]==im.height,
            "transparentRatio":a.histogram()[0]/(im.width*im.height),"opaqueRatio":sum(a.histogram()[250:])/(im.width*im.height)}
def outpath(*parts):
    p=OUT.joinpath(*parts); p.parent.mkdir(parents=True,exist_ok=True); return p
def crop(src,box,dst):
    x,y,w,h=box; dst.parent.mkdir(parents=True,exist_ok=True)
    assert x>=0 and y>=0 and x+w<=image(src).width and y+h<=image(src).height,(src,box,image(src).size)
    cmd(src,"-crop",f"{w}x{h}+{x}+{y}","+repage","-define","png:exclude-chunks=date,time",dst)
    return dst
def extract_old(c,pose):
    p=WORK/"old"/c/(pose+".png"); p.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(OLD/"characters"/(c+"-parts.zip")) as z: p.write_bytes(z.read("parts/"+c+"/"+pose+".png"))
    return p
def character_export():
    rows=[]
    for c in ids:
        base=SOURCE/"base"/(c+".png")
        if not base.exists(): continue
        bw,bh=image(base).size
        for pose in poses:
            box=None
            if pose=="base":
                src=base; origin=base; method="new-full-size-art"; size=1024
            elif pose=="portrait":
                # Head and hat are in the upper half; 72% source-width crop ensures native pixels.
                # Same high-resolution base (instead of enlarging the old 362px portrait).
                edge=min(bw,bh); side=round(edge*.72); box=[(bw-side)//2,0,side,side]
                origin=base; src=crop(base,box,WORK/"portrait-source"/(c+".png")); method="new-base-derived-portrait"; size=512
            elif c=="pom" and pose in repairs:
                origin=SOURCE/"pom-repair.png"; i=repairs.index(pose); w,h=image(origin).size
                x,x2=(i%2)*w//2,(i%2+1)*w//2; y,y2=(i//2)*h//3,(i//2+1)*h//3
                box=[x,y,x2-x,y2-y]; src=crop(origin,box,WORK/"repair-source"/(pose+".png")); method="new-pose-art-resampled"; size=1024
                assert not alpha(src)["edge_contact"],("repaired source still clipped",pose)
            else:
                origin=OLD/"characters"/(c+"-parts.zip"); src=extract_old(c,pose); method="previous-art-resampled-no-new-detail"; size=1024
            dest=outpath("characters",c,pose+".png"); before=alpha(src)
            if pose=="portrait":
                cmd(src,"-filter","Lanczos","-resize",f"{size}x{size}","-background","none","-gravity","center","-extent",f"{size}x{size}","-define","png:color-type=6","-define","png:exclude-chunks=date,time",dest)
            else:
                safe=round(size*.92)
                cmd(src,"-filter","Lanczos","-resize",f"{safe}x{safe}","-background","none","-gravity","center","-extent",f"{size}x{size}","-define","png:color-type=6","-define","png:exclude-chunks=date,time",dest)
            final=alpha(dest)
            assert final["size"]==[size,size] and final["transparentRatio"]>0.01
            if pose!="portrait": assert not final["edge_contact"],(c,pose,final)
            rows.append({"id":"char."+c+"."+pose,"file":str(dest.relative_to(P)),"source":str(origin.relative_to(P.parent)),"sourceSha256":digest(origin),"sourceCrop":box,"sourceSize":before["size"],"sourceEdgeContact":before["edge_contact"],"method":method,"size":final["size"],"sha256":digest(dest),"transparentRatio":final["transparentRatio"],"outputEdgeContact":final["edge_contact"]})
    return rows
def stages_export():
    spec=json.loads((P/"stage-specs.json").read_text())
    rows=[]
    for s,items in spec.items():
        layers=[]
        for layer in ["far","mid","front"]:
            info=items[layer]; orig=SOURCE/"stages"/info["file"]
            if not orig.exists(): break
            raw=crop(orig,info["crop"],WORK/"stage-source"/s/(layer+".png")); dst=outpath("backgrounds","layers",s,layer+".png")
            if layer=="far":
                # Cover 16:9 only for opaque distant horizon; no geometry stretching.
                cmd(raw,"-alpha","off","-filter","Lanczos","-resize","1920x1080^","-gravity",info.get("anchor","Center"),"-extent","1920x1080","-define","png:color-type=2","-define","png:exclude-chunks=date,time",dst)
            else:
                # Convert weak generated backdrop alpha to clean game-layer alpha.
                # Preserve original RGB and aspect; fit and anchor within the common canvas.
                cmd(raw,"-channel","A","-level","65%,99%","+channel","-filter","Lanczos","-resize","1920x1080","-background","none","-gravity",info.get("anchor","South"),"-extent","1920x1080","-define","png:color-type=6","-define","png:exclude-chunks=date,time",dst)
            im=image(dst); assert im.size==(1920,1080)
            a=alpha(dst); 
            if layer=="far": assert a["opaqueRatio"]==1
            else: assert a["transparentRatio"]>.15 and a["opaqueRatio"]>.01,(s,layer,a)
            layers.append(dst)
            rows.append({"id":f"stage.{s}.{layer}","file":str(dst.relative_to(P)),"source":str(orig.relative_to(P)),"sourceSha256":digest(orig),"crop":info["crop"],"anchor":info.get("anchor","Center"),"sourceSize":list(image(raw).size),"size":[1920,1080],"sha256":digest(dst),"transparentRatio":a["transparentRatio"],"opaqueRatio":a["opaqueRatio"],"method":"new-art-layer-export; raster resampling"})
        if len(layers)==3:
            dst=outpath("backgrounds","composites",s+".png")
            cmd(layers[0],layers[1],"-compose","over","-composite",layers[2],"-compose","over","-composite","-alpha","off","-define","png:color-type=2","-define","png:exclude-chunks=date,time",dst)
            assert image(dst).size==(1920,1080)
            rows.append({"id":"bg.stage."+s,"file":str(dst.relative_to(P)),"method":"composite far+mid+front","size":[1920,1080],"sha256":digest(dst),"layerFiles":[str(q.relative_to(P)) for q in layers]})
    title=SOURCE/"title-bg.png"
    if title.exists():
        dst=outpath("backgrounds","composites","title.png")
        cmd(title,"-alpha","off","-filter","Lanczos","-resize","1920x1080^","-gravity","Center","-extent","1920x1080","-define","png:color-type=2","-define","png:exclude-chunks=date,time",dst)
        rows.append({"id":"bg.screen.title","file":str(dst.relative_to(P)),"source":str(title.relative_to(P)),"sourceSha256":digest(title),"sourceSize":list(image(title).size),"method":"new wide art; export to 1920x1080","size":[1920,1080],"sha256":digest(dst)})
    return rows
def main():
    mode=sys.argv[1] if len(sys.argv)>1 else "all"
    if mode in ["all","characters"]:
        rows=character_export(); (P/"character-upgrade-manifest.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n")
        print("Character exports",len(rows),"new native bases",sum(x["method"]=="new-full-size-art" for x in rows),"source crops repaired",sum(x["method"]=="new-pose-art-resampled" for x in rows))
    if mode in ["all","stages"]:
        rows=stages_export(); (P/"stage-upgrade-manifest.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n")
        print("Stage exports",len(rows), "layers",sum(x['id'].startswith('stage.') for x in rows))
if __name__=="__main__": main()

