#!/usr/bin/env python3
"""Chromium candidate decode, canvas compositing and legacy board/effect probe.
Serve a locally unpacked asset folder and built renderer. No product changes.
Usage: python browser_candidate_check.py WORKSPACE RENDER_ROOT_RELATIVE
Requires Python playwright, Chromium, original ZIP files unpacked in candidate folders.
"""
from pathlib import Path
import sys,json,threading,hashlib,subprocess
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from playwright.sync_api import sync_playwright
P=Path(__file__).resolve().parent; OLD=P.parent
ROOT=Path(sys.argv[1]).resolve(); RENDER=sys.argv[2].strip('/')
def u(p): return '/'+p.relative_to(ROOT).as_posix()
def gh(p): return subprocess.check_output(['git','hash-object',str(p)],text=True).strip()
def main():
    assets=[*sorted((P/'export').rglob('*.png')),*sorted((OLD/'pieces/masks').glob('*.png')),*sorted((OLD/'pieces/parts').glob('*.png')),*sorted((OLD/'ui/parts').glob('*.png')),OLD/'ui/logo.png']
    audio=[*sorted((OLD/'audio/voices').rglob('*.wav')),*sorted((OLD/'audio/effects').glob('*.ogg'))]
    assert len(assets)==214 and len(audio)==90,(len(assets),len(audio))
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self,*a):pass
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM_PATH') or None,headless=True,args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':1280,'height':720})
        page.goto('http://127.0.0.1:'+str(server.server_port)+'/')
        page.set_content('<body style="margin:0"><canvas id="composite" width="1280" height="720" style="position:absolute;inset:0"></canvas><canvas id="board" style="position:absolute;left:90px;top:80px;width:270px;height:540px"></canvas><canvas id="next" style="position:absolute;left:375px;top:80px;width:45px;height:90px"></canvas></body>')
        result=page.evaluate("""async ({assets,audio,p,old,render})=>{
          const images=new Map();
          const load=async u=>{const im=new Image();im.src=u;await im.decode();if(!im.naturalWidth)throw Error(u);images.set(u,im);return im;};
          for(const u of assets)await load(u);
          const {drawBoard}=await import(render+'/app/render/board.mjs');
          const {eraseStyle,gravityY}=await import(render+'/app/render/effects.mjs');
          const {ImageStore}=await import(render+'/app/assets/resolve.mjs');
          let composited=0;
          const c=document.querySelector('#composite'),ctx=c.getContext('2d');
          const stages=['common','rino','sera','pom','miha','val','neu'];
          for(const st of stages){
             ctx.clearRect(0,0,1280,720);
             for(const layer of ['far','mid','front'])ctx.drawImage(images.get(p+'/export/backgrounds/layers/'+st+'/'+layer+'.png'),0,0,1280,720);
             if(!ctx.getImageData(640,360,1,1).data[3])throw Error(st);
             composited++;
          }
          const store=new ImageStore();
          for(let n=1;n<=5;n++)store.set('ABCDE'[n-1],images.get(old+'/pieces/masks/puyo.color.'+n+'.mask.0.png'));
          const rows=Array.from({length:13},()=>Array(6).fill('.'));
          rows[12]=['A','B','C','D','E','A'];rows[11]=['A','B','C','D','E','A'];rows[10]=['A','B','C','D','E','A'];
          const s={rows,pair:null,next:['A','B'],events:[],moves:[],targets:[{cells:[[0,11],[0,10],[0,9]]}],remaining:12};
          const board=document.querySelector('#board'),next=document.querySelector('#next');
          let hashes=new Set();let frames=0;
          for(let remaining=12;remaining>=0;remaining--){
            s.remaining=remaining;drawBoard(board,next,s,store,{marks:false,reduced:false});
            hashes.add(board.toDataURL());frames++;
          }
          if(hashes.size<10)throw Error('erase motion unchanged');
          const reduced=[];for(const remaining of [12,6,0]){s.remaining=remaining;drawBoard(board,next,s,store,{marks:false,reduced:true});reduced.push(board.toDataURL());}
          if(new Set(reduced).size!==1)throw Error('reduced motion');
          if(eraseStyle(12).alpha!==1||eraseStyle(0).alpha!==0||gravityY({y:0,to:2},0,12)!==2)throw Error('effect functions');
          // Candidate mask seam: count at least one overlapping opaque sample for all 40
          // connected horizontal/vertical right/down directional mask pairs (5 colors × 4 × 2).
          let maskPairs=0,maskPairsPass=0;
          const probe=document.createElement('canvas');probe.width=128;probe.height=128;const pc=probe.getContext('2d',{willReadFrequently:true});
          function edge(n,mask,side){
             pc.clearRect(0,0,128,128);pc.drawImage(images.get(old+'/pieces/masks/puyo.color.'+n+'.mask.'+mask+'.png'),0,0);
             let img=side==='right'?pc.getImageData(127,0,1,128):side==='left'?pc.getImageData(0,0,1,128):side==='bottom'?pc.getImageData(0,127,128,1):pc.getImageData(0,0,128,1);
             return Array.from({length:128},(_,i)=>img.data[4*i+3]>128);
          }
          for(let n=1;n<=5;n++)for(const [x,y,a,b] of [[2,8,'right','left'],[4,1,'bottom','top']])for(const m of [0,1,2,4]){
            let aa=edge(n,x|m,a),bb=edge(n,y|m,b);maskPairs++;if(aa.some((v,i)=>v&&bb[i]))maskPairsPass++;
          }
          // Show original legacy board over a three-layer candidate background and independent characters.
          ctx.clearRect(0,0,1280,720);for(const layer of ['far','mid','front'])ctx.drawImage(images.get(p+'/export/backgrounds/layers/common/'+layer+'.png'),0,0,1280,720);
          ctx.drawImage(images.get(p+'/export/characters/rino/base.png'),735,155,345,345);
          ctx.drawImage(images.get(p+'/export/characters/pom/fusion.png'),980,390,270,270);
          const title=images.get(old+'/ui/logo.png');ctx.drawImage(title,470,25,220,220*title.naturalHeight/title.naturalWidth);
          s.remaining=12;drawBoard(board,next,s,store,{marks:false});
          let wav=0,ogg=0,nonSilent=0;
          const ac=new OfflineAudioContext(1,24000,24000);
          for(const u of audio){
            const r=await fetch(u);if(!r.ok)throw Error(u);
            const b=await ac.decodeAudioData(await r.arrayBuffer());
            if(!(b.duration>0))throw Error(u);
            if(b.getChannelData(0).some(v=>Math.abs(v)>0.0001))nonSilent++;else throw Error('silent '+u);
            if(u.endsWith('.wav'))wav++;else ogg++;
          }
          // Offline audio graph actually renders sample buffers from the existing candidate files.
          let rendered=0;
          for(const ext of ['.wav','.ogg']){
            const url=audio.find(u=>u.endsWith(ext));const b=await ac.decodeAudioData(await (await fetch(url)).arrayBuffer());
            const o=new OfflineAudioContext(1,24000,24000);const src=o.createBufferSource();src.buffer=b;src.connect(o.destination);src.start();
            const buf=await o.startRendering();if(!buf.getChannelData(0).some(v=>Math.abs(v)>0.0001))throw Error(ext);rendered++;
          }
          return {decoded_images:images.size,composited_stage_layers:composited,legacy_board_erase_frames:frames,distinct_erase_frame_images:hashes.size,reduced_motion_equal_frames:reduced.length,mask_pair_overlap_total:maskPairs,mask_pair_overlap_pass:maskPairsPass,decoded_wav:wav,decoded_ogg:ogg,decoded_non_silent:nonSilent,offline_audio_rendered_examples:rendered};
        }""",{'assets':list(map(u,assets)),'audio':list(map(u,audio)),'p':u(P),'old':u(OLD),'render':'/'+RENDER})
        page.screenshot(path=str(P/'candidate-render-preview.png'))
        result.update({'chromium_version':browser.version,'board_git_blob':gh(ROOT/RENDER/'app/render/board.mjs'),'effects_git_blob':gh(ROOT/RENDER/'app/render/effects.mjs'),'scope':'Isolated Chromium candidate compositing and real legacy renderer/effects; not new gameplay, not real Windows audio device or pronunciation testing.'})
        browser.close()
    server.shutdown()
    (P/'browser-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
