#!/usr/bin/env python3
"""Verify actual repository candidate archives; Pillow is required to decode PNG."""
from pathlib import Path
import hashlib,json,zipfile,io,wave
from PIL import Image
P=Path(__file__).resolve().parent
def readzip(z,entry):
    with zipfile.ZipFile(P/z) as f: return f.read(entry)
def png(raw):
    im=Image.open(io.BytesIO(raw)); im.load(); assert im.format=="PNG"; return im
def verify():
    chars=json.loads((P/"characters/parts-manifest.json").read_text())
    images=json.loads((P/"visual-parts-manifest.json").read_text())
    fx=json.loads((P/"audio/effect-manifest.json").read_text())
    result={"character_pngs":0,"background_pngs":0,"piece_sources":0,"mask_pngs":0,"mask_edge_pass":0,"ui_pngs":0,"effect_files":0,"character_edge_contacts":[],"voice_wavs":0}
    for m in chars:
        name=m["file"].split("/")[2]; rel=m["file"].split("/",1)[1]
        raw=readzip("characters/"+name+"-parts.zip",rel); assert hashlib.sha256(raw).hexdigest()==m["sha256"]
        im=png(raw); assert im.mode=="RGBA"; b=im.getchannel("A").point(lambda n:255 if n>128 else 0).getbbox(); assert b
        if b[0]==0 or b[1]==0 or b[2]==im.width or b[3]==im.height: result["character_edge_contacts"].append(m["id"])
        result["character_pngs"]+=1
    for m in images:
        rel=m["file"]
        if rel.startswith("backgrounds/parts/"):
            name=Path(rel).stem; z="backgrounds/"+("a" if name in ["common","rino","sera","pom"] else "b")+"-parts.zip"; key="background_pngs"
        elif rel.startswith("pieces/parts/"): z="pieces/parts.zip"; key="piece_sources"
        elif rel.startswith("pieces/masks/"): z="pieces/masks-color-"+m["id"].split(".")[2]+".zip"; key="mask_pngs"
        elif rel.startswith("ui/parts/"): z="ui/parts.zip"; key="ui_pngs"
        elif rel=="ui/logo.png": z=None; key="ui_pngs"
        else: raise RuntimeError(rel)
        raw=readzip(z,rel) if z else (P/rel).read_bytes(); assert hashlib.sha256(raw).hexdigest()==m["sha256"],rel
        im=png(raw); result[key]+=1
        if key=="mask_pngs":
            assert im.size==(128,128); a=im.getchannel("A")
            edges=[a.crop((0,0,128,1)),a.crop((127,0,128,128)),a.crop((0,127,128,128)),a.crop((0,0,1,128))]
            calculated=sum(1<<i for i,e in enumerate(edges) if e.getextrema()[1]>128)
            assert calculated==int(m["id"].rsplit(".",1)[1]),m["id"]
            result["mask_edge_pass"]+=1
    for m in fx:
        raw=readzip("audio/effects.zip",m["file"]); assert raw[:4]==b"OggS" and hashlib.sha256(raw).hexdigest()==m["sha256"],m["id"]; result["effect_files"]+=1
    voices=json.loads((P/"audio/voice-lines.json").read_text())
    for m in voices:
        path=P/"audio/voices"/(m["id"].replace("voice.","").replace(".","/",1)+".wav")
        if path.exists():
            with wave.open(str(path),"rb") as w: assert w.getnframes()>0
            result["voice_wavs"]+=1
    result["voice_required"]=len(voices)
    result["scope"]="File/hash/decode and mask edge tests only; no approval or game integration"
    (P/"verification.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(result,ensure_ascii=False))
if __name__=="__main__": verify()

