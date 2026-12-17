"""Actual Howler BGM transitions and two loops of each complete original."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
def run():
    root=Path(__file__).resolve().parents[2]
    with sync_playwright() as p:
        b=selected_engine(p).launch()
        page=b.new_page(viewport={"width":1280,"height":720})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        notice=page.locator("#audio-notice")
        assert notice.get_attribute("data-bgm-playing")!="true"
        page.locator("#screen-TITLE [data-action=help]").click()
        page.wait_for_function("document.querySelector('#audio-notice').dataset.bgm==='bgm.title'&&document.querySelector('#audio-notice').dataset.bgmPlaying==='true'")
        page.locator("#screen-HELP [data-action=back]").click()
        page.locator("#screen-TITLE [data-action=start]").click()
        page.wait_for_function("document.querySelector('#audio-notice').dataset.bgm==='bgm.play'&&document.querySelector('#audio-notice').dataset.bgmPlaying==='true'")
        page.locator("#pause-button").click()
        page.wait_for_function("document.querySelector('#audio-notice').dataset.bgmPlaying==='false'")
        page.locator("#screen-PAUSE [data-action=resume]").click()
        page.wait_for_function("document.querySelector('#audio-notice').dataset.bgmPlaying==='true'")
        page.close()
        # Separate manager with no competing product BGM.
        page=b.new_page()
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        page.evaluate("""async()=>{const {AudioManager}=await import('./app/audio/manager.mjs');window.musicTest=new AudioManager({enableBGM:true});await musicTest.load();const x=document.createElement('button');x.id='music-test';x.textContent='unlock';x.onclick=()=>musicTest.unlock();document.body.append(x)}""")
        page.locator("#music-test").click()
        result=page.evaluate("""async()=>{
          const a=musicTest,m=a.music,wait=ms=>new Promise(r=>setTimeout(r,ms)),checks=[];
          const check=(ok,name)=>{if(!ok)throw Error(name);checks.push(name);};
          const until=async fn=>{for(let i=0;i<500;i++){if(fn())return;await wait(20);}throw Error('BGM wait '+JSON.stringify(m.info()));};
          await until(()=>m.info().playing);const original=m.voice;
          m.sceneChanged('HELP');m.sceneChanged('SETTINGS');check(m.voice===original,'title family keeps track');
          m.sceneChanged('READY',{fresh:true});await until(()=>m.info().playing);
          await wait(200);const v=m.voice;m.sceneChanged('PAUSE');const pos=m.info().position;await wait(150);
          check(!m.info().playing&&Math.abs(m.info().position-pos)<.03,'pause position');
          m.sceneChanged('FALLING');await until(()=>m.info().playing);check(m.voice===v&&m.info().position>=pos-.05,'resume same voice');
          a.setVolume({master:1,bgm:.5,se:1});check(Math.abs(v.h.volume()-.175)<1e-7,'BGM gain');a.setVolume({master:.8,bgm:.7,se:.8});
          m.sceneChanged('OVER');check(!m.voice,'over stops');m.sceneChanged('RESULT');await until(()=>m.info().playing);check(m.slot==='bgm.result','result slot');
          m.sceneChanged('TITLE');await until(()=>m.info().playing);check(m.slot==='bgm.title','title return');
          // Capture every render quantum from the actual Howler master bus.
          // The monitoring branch has zero gain at destination; it does not alter the game signal.
          const ctx=Howler.ctx;
          const workletSource=`class LoopSignal extends AudioWorkletProcessor{
            constructor(){super();this.reset();this.port.onmessage=e=>{if(e.data==='reset'){this.reset();this.port.postMessage({reset:true});}else if(e.data==='report'){this.port.postMessage({frames:this.frames,activeFrames:this.last-this.first+1,peak:this.peak,zeroRun:this.maxGap,maxDelta:this.maxDelta,first:this.first,last:this.last});}};}
            reset(){this.frames=0;this.first=-1;this.last=-1;this.peak=0;this.gap=0;this.maxGap=0;this.maxDelta=0;this.prev=[];}
            process(inputs){const ch=inputs[0];if(!ch||!ch.length)return true;for(let i=0;i<ch[0].length;i++){let peak=0;for(let c=0;c<ch.length;c++){const v=ch[c][i];peak=Math.max(peak,Math.abs(v));if(this.prev[c]!==undefined)this.maxDelta=Math.max(this.maxDelta,Math.abs(v-this.prev[c]));this.prev[c]=v;}this.peak=Math.max(this.peak,peak);if(peak>0.00001){if(this.first<0)this.first=this.frames;else this.maxGap=Math.max(this.maxGap,this.gap);this.last=this.frames;this.gap=0;}else this.gap++;this.frames++;}return true;}
          }registerProcessor('loop-signal',LoopSignal);`;
          const url=URL.createObjectURL(new Blob([workletSource],{type:'text/javascript'}));
          await ctx.audioWorklet.addModule(url);URL.revokeObjectURL(url);
          const monitor=new AudioWorkletNode(ctx,'loop-signal'),sink=ctx.createGain();sink.gain.value=0;
          Howler.masterGain.connect(monitor);monitor.connect(sink);sink.connect(ctx.destination);
          const message=command=>new Promise(resolve=>{monitor.port.onmessage=e=>resolve(e.data);monitor.port.postMessage(command);});
          const sourceStats=async slot=>{
            const {BGM}=await import('./app/audio/bgm.mjs');
            const bytes=await (await fetch(new URL(BGM[slot][0],location.href))).arrayBuffer();
            const decoded=await ctx.decodeAudioData(bytes);
            const channels=Array.from({length:decoded.numberOfChannels},(_,i)=>decoded.getChannelData(i));
            const gain=.35*a.bgm*a.master;let peak=0,gap=0,maxGap=0,maxDelta=0,seen=false;
            const prev=[];
            for(let i=0;i<decoded.length*2;i++){
              let p=0;for(let c=0;c<channels.length;c++){const v=channels[c][i%decoded.length]*gain;p=Math.max(p,Math.abs(v));if(prev[c]!==undefined)maxDelta=Math.max(maxDelta,Math.abs(v-prev[c]));prev[c]=v;}
              peak=Math.max(peak,p);if(p>0.00001){if(seen)maxGap=Math.max(maxGap,gap);seen=true;gap=0;}else gap++;
            }
            return {frames:decoded.length*2,peak,maxGap,maxDelta,rate:decoded.sampleRate};
          };
          const loops=[];
          for(const state of ['TITLE','READY']){
            m.stop();const source=await sourceStats(state==='TITLE'?'bgm.title':'bgm.play');await message('reset');
            m.sceneChanged(state,{fresh:true});await until(()=>m.info().playing);
            const start=performance.now(),voice=m.voice,duration=voice.h.duration();let count=0;
            await new Promise((resolve,reject)=>{const timer=setTimeout(()=>reject(Error('loop timeout '+state)),(duration*2+12)*1000);voice.h.on('end',()=>{count++;if(count===2){clearTimeout(timer);resolve();}},voice.id);});
            const elapsed=(performance.now()-start)/1000;check(Math.abs(elapsed-2*duration)<1.5,'two real loops '+state);
            check(m.voice===voice&&m.info().playing,'one continuous voice '+state);
            const signal=await message('report');
            check(signal.activeFrames>=source.frames-ctx.sampleRate*.25,'continuous digital capture '+state);
            check(signal.peak>0&&signal.peak<=1&&Math.abs(signal.peak-source.peak)<.02,'digital peak matches decoded source '+state);
            // One render quantum allowance plus 20ms scheduling allowance; preserve original musical rests.
            check(signal.zeroRun<=source.maxGap+128+ctx.sampleRate*.02,'no extra digital silence '+state);
            check(signal.maxDelta<=source.maxDelta+.02,'no added waveform discontinuity '+state);
            loops.push({state,duration,elapsed,count,source,signal});
          }
          Howler.masterGain.disconnect(monitor);monitor.disconnect();sink.disconnect();a.dispose();return {checks,loops};
        }""")
        print(json.dumps({"stage":"02-G","BGM":result},ensure_ascii=False))
        assert not errors,errors
        b.close()
    report=json.loads((root/"dist/bgm-production.json").read_text())
    assert len(report["files"])==2
    print(json.dumps({"stage":"02-G","production":report["files"],"errors":errors}))
if __name__=="__main__":run()
