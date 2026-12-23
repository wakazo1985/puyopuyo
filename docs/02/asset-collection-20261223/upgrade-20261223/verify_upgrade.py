#!/usr/bin/env python3
"""Independent verification of the candidate exports; not product acceptance."""
import hashlib,json,subprocess,zipfile,io,wave,struct
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parent
OLD=P.parent
def hashf(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def imf(p):
    im=Image.open(p); im.load(); assert im.format=="PNG"; return im
def manifest(name): return json.loads((P/name).read_text())
def main():
    c=manifest("character-upgrade-manifest.json"); b=manifest("stage-upgrade-manifest.json")
    assert len(c)==72 and len(b)==29
    assert len({v['id'] for v in c+b})==101
    repairs=[v for v in c if v['method']=="new-pose-art-resampled"]
    assert len(repairs)==6 and not any(v["sourceEdgeContact"] for v in repairs)
    assert len([v for v in c if v['method']=="new-full-size-art"])==6
    assert len([v for v in c if v['method']=="new-base-derived-portrait"])==6
    assert len([v for v in c if v['method']=="previous-art-resampled-no-new-detail"])==54
    for v in c+b:
        f=P/v['file']; assert hashf(f)==v['sha256']; im=imf(f)
        assert list(im.size)==v['size']
        if v['id'].startswith('char.'):
            a=im.convert('RGBA').getchannel('A'); box=a.point(lambda n:255 if n>128 else 0).getbbox(); assert box
            if not v['id'].endswith('.portrait'): assert box[0]>0 and box[1]>0 and box[2]<im.width and box[3]<im.height
        elif v['id'].startswith('stage.'):
            ah=im.convert('RGBA').getchannel('A').histogram()
            if v['id'].endswith('.far'): assert ah[255]==im.width*im.height
            else: assert ah[0]>.15*im.width*im.height and sum(ah[250:])>.01*im.width*im.height
    voice=sorted((OLD/'audio/voices').rglob('*.wav')); assert len(voice)==72
    result={"character_dimensions_hash_decode":72,"stage_layer_dimensions_hash_decode":21,"background_composites_dimensions_hash_decode":8,"pom_repaired_source_boundaries":6,"native_new_base":6,"new_portraits":6,"new_art_resampled_repaired_poses":6,"old_art_resampled_poses":54,"voice_pcm_non_silent":0,"se_ogg_decode":0,"mask_edge_pass":0,"mask_decode":0}
    for p in voice:
        with wave.open(str(p),'rb') as f:
            assert (f.getnchannels(),f.getsampwidth(),f.getframerate())==(1,2,24000)
            assert any(n[0]!=0 for n in struct.iter_unpack('<h',f.readframes(f.getnframes())))
        result["voice_pcm_non_silent"]+=1
    with zipfile.ZipFile(OLD/'audio/effects.zip') as z:
        for n in z.namelist():
            if not n.endswith('.ogg'): continue
            r=subprocess.run(['ffmpeg','-v','error','-i','pipe:0','-f','s16le','pipe:1'],input=z.read(n),capture_output=True,check=True)
            assert len(r.stdout)>0 and any(r.stdout); result["se_ogg_decode"]+=1
    assert result["se_ogg_decode"]==18
    for idx in range(1,6):
        with zipfile.ZipFile(OLD/f'pieces/masks-color-{idx}.zip') as z:
            for n in z.namelist():
                if not n.endswith('.png'): continue
                im=Image.open(io.BytesIO(z.read(n))).convert('RGBA'); im.load(); assert im.size==(128,128)
                result['mask_decode']+=1; a=im.getchannel('A')
                edges=[a.crop((0,0,128,1)),a.crop((127,0,128,128)),a.crop((0,127,128,128)),a.crop((0,0,1,128))]
                assert sum(1<<i for i,e in enumerate(edges) if e.getextrema()[1]>128)==int(n.split('.')[-2])
                result['mask_edge_pass']+=1
    assert result['mask_edge_pass']==80
    result['scope']='Candidate files and layers; no product acceptance or physical Windows tests. Raster resampling does not imply additional native detail.'
    (P/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
