"""H validator and draft actual browser decode, not persistent storage."""
import json, subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
def run():
    with sync_playwright() as p:
        b=selected_engine(p).launch()
        page=b.new_page()
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        root=Path(__file__).resolve().parents[2]
        src=root/"dist/assets/audio/se/chain-01.wav"
        mp3=subprocess.check_output(["ffmpeg","-v","error","-i",str(src),"-c:a","libmp3lame","-f","mp3","pipe:1"])
        result=page.evaluate("""async mp3Bytes=>{
          const {validateFile,MiB}=await import('./app/assets/validate.mjs');
          const {AssetDraft,IDS,checkAssignments,modeRecord}=await import('./app/assets/draft.mjs');
          const {COLORS}=await import('./app/assets/resolve.mjs');
          const {SE}=await import('./app/audio/se.mjs');
          const {BGM}=await import('./app/audio/bgm.mjs');
          const paths={...Object.fromEntries(Object.values(COLORS).map(x=>[x.id,x.path])),...SE,...Object.fromEntries(Object.entries(BGM).map(([k,v])=>[k,v[0]]))};
          const checks=[],valid=[],files=new Map();
          const check=(ok,name)=>{if(!ok)throw Error(name);checks.push(name);};
          for(const id of IDS){
            const path=paths[id],blob=await (await fetch(path)).blob(),file=new File([blob],path.split('/').at(-1));files.set(id,file);
            const r=await validateFile(file,id);if(r.mode!=='custom'||r.bytes!==file.size)throw Error(id);valid.push(id);
          }
          const reject=async(fn,name)=>{let rejected=false;try{await fn();}catch{rejected=true;}check(rejected,name);};
          const first=files.get('puyo.color.1'),wav=files.get('chain.1'),ogg=files.get('bgm.title');
          const mp3=new File([new Uint8Array(mp3Bytes)],'generated.mp3',{type:'audio/mpeg'});
          const mp3Record=await validateFile(mp3,'chain.1');check(mp3Record.format==='mp3'&&mp3Record.duration>0&&mp3Record.peak>.0001,'MP3 complete browser decode');
          await reject(()=>validateFile(mp3.slice(0,mp3.size-1),'chain.1'),'MP3 truncated frame');
          const silent=await wav.arrayBuffer(),silenceBytes=new Uint8Array(silent);
          for(let i=12;i+8<=silenceBytes.length;){const dv=new DataView(silent),n=dv.getUint32(i+4,true);if(String.fromCharCode(...silenceBytes.subarray(i,i+4))==='data'){silenceBytes.fill(0,i+8,i+8+n);break;}i+=8+n+(n%2);}
          await reject(()=>validateFile(new Blob([silent]),'chain.1'),'silent WAV');
          const delayed=new AssetDraft({validate:async(file)=>{await new Promise(r=>setTimeout(r,file.delay));return {mode:'custom',bytes:file.delay};}});
          const old=delayed.select('chain.1',{delay:40}),fresh=delayed.select('chain.2',{delay:1});
          check(await fresh&&!(await old)&&delayed.pending.has('chain.2')&&!delayed.pending.has('chain.1'),'late candidate rejected');
          await reject(()=>delayed.batch([]),'empty batch rejected');
          for(const [file,id] of [[first,'puyo.color.1'],[wav,'chain.1'],[ogg,'bgm.title']])await reject(()=>validateFile(file.slice(0,file.size-1),id),'truncated '+id);
          await reject(()=>validateFile(new File([new Uint8Array(2*MiB+1)],'large.png'),'puyo.color.1'),'PNG size');
          await reject(()=>validateFile(first,'chain.1'),'wrong format');
          const c=document.createElement('canvas');c.width=1;c.height=1;
          const blank=await new Promise(r=>c.toBlob(r,'image/png'));await reject(()=>validateFile(blank,'puyo.color.1'),'transparent');
          const draft=new AssetDraft({commit:async()=>({committed:false})});
          await draft.select('puyo.color.1',first);await reject(()=>draft.apply(),'abort keeps old');check(!draft.current.size&&draft.pending.size===1,'candidate separate');
          draft.cancel();check(!draft.pending.size,'cancel');
          await reject(()=>draft.batch([['chain.1',wav],['chain.1',wav]]),'duplicate');
          const batch=IDS.map(id=>[id,files.get(id)]);await draft.batch(batch);check(draft.pending.size===38,'38 explicit assignments');
          draft.commitService=async()=>({committed:true});await draft.apply();check(draft.current.size===38,'injected commit 38');
          const r={mode:'custom',bytes:16*MiB};const exact=new Map([['bgm.title',r],['bgm.play',r],['bgm.result',r],...Array.from({length:8},(_,i)=>['chain.'+(i+1),{mode:'custom',bytes:2*MiB}])]);check(checkAssignments([],exact).bytes===64*MiB,'64MiB exact');
          await reject(()=>checkAssignments([['chain.9',{mode:'custom',bytes:1}]],exact),'64MiB overflow');
          await reject(()=>modeRecord('puyo.color.1','silent'),'image silent forbidden');
          return {valid,checks};
        }""",list(mp3))
        assert len(result["valid"])==38,result
        b.close()
    print(json.dumps({"stage":"02-H","validator":result},ensure_ascii=False))
if __name__=="__main__":run()
