"""Measure real digital Web Audio signal and HTML5 audio fallback.
Not a physical speaker/microphone or a human listening assessment."""
import json
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
def run():
    with sync_playwright() as p:
        b=selected_engine(p).launch()
        page=b.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        page.evaluate("""async()=>{const {AudioManager}=await import('./app/audio/manager.mjs');window.signalAudio=new AudioManager();await signalAudio.load();const btn=document.createElement('button');btn.id='signal-unlock';btn.textContent='unlock';btn.onclick=()=>signalAudio.unlock();document.body.append(btn)}""")
        page.locator("#signal-unlock").click()
        page.wait_for_function("signalAudio.state==='UNLOCKED'")
        digital=page.evaluate("""async()=>{
          const a=signalAudio,ctx=Howler.ctx;const analyser=ctx.createAnalyser();analyser.fftSize=1024;analyser.smoothingTimeConstant=0;
          Howler.masterGain.connect(analyser);
          const time=new Float32Array(analyser.fftSize),freq=new Float32Array(analyser.frequencyBinCount);
          const wait=ms=>new Promise(r=>setTimeout(r,ms));
          const samples=[];
          try{
            for(let i=1;i<=19;i++){
              a.stopAll();await wait(80);
              const id='chain.'+i;const h=a.stock.get(id);
              if(!a.playSE(id))throw Error('signal play '+id);
              let peak=0,energy=0,count=0,spectral=0,weight=0;
              const finish=performance.now()+h.duration()*1000+100;
              while(performance.now()<finish){
                analyser.getFloatTimeDomainData(time);analyser.getFloatFrequencyData(freq);
                for(const v of time){peak=Math.max(peak,Math.abs(v));energy+=v*v;count++;}
                for(let k=1;k<freq.length;k++){if(Number.isFinite(freq[k])){const power=10**(freq[k]/10);spectral+=power*k*ctx.sampleRate/analyser.fftSize;weight+=power;}}
                await wait(10);
              }
              if(!(peak>.0001&&peak<=1&&weight>0))throw Error('signal absent or clipping '+id+' '+peak);
              samples.push({id,peak,rms:Math.sqrt(energy/count),centroidHz:spectral/weight});
            }
            a.stopAll();await wait(100);
            a.setVolume({muted:true});a.playSE('chain.1');await wait(50);analyser.getFloatTimeDomainData(time);const mutePeak=Math.max(...time.map(Math.abs));if(mutePeak>.0001)throw Error('mute output '+mutePeak);
            a.setVolume({muted:false});a.stopAll();await wait(80);
            for(const id of ['se.land','se.game.start','se.allclear','chain.1'])a.playSE(id);
            let mixedPeak=0;
            for(let i=0;i<50;i++){analyser.getFloatTimeDomainData(time);mixedPeak=Math.max(mixedPeak,...time.map(Math.abs));await wait(10);}
            if(!(mixedPeak>.0001&&mixedPeak<=.6))throw Error('mixed SE peak '+mixedPeak);
            return {samples,mutePeak,mixedPeak,contextRate:ctx.sampleRate,adjacent:samples.slice(1).map((v,i)=>({from:samples[i].id,to:v.id,centroidDeltaHz:v.centroidHz-samples[i].centroidHz,rmsRatio:v.rms/samples[i].rms}))};
          }finally{Howler.masterGain.disconnect(analyser);analyser.disconnect();a.dispose();}
        }""")
        assert len(digital["samples"])==19 and len(digital["adjacent"])==18,digital
        # Real HTMLMediaElement playback, with a trusted click for each request.
        page.evaluate("""async()=>{const {AudioManager}=await import('./app/audio/manager.mjs');window.htmlAudio=new AudioManager({html5:true});await htmlAudio.load();const btn=document.createElement('button');btn.id='html-unlock';btn.textContent='html';btn.onclick=()=>htmlAudio.unlock();document.body.append(btn);const play=document.createElement('button');play.id='html-play';play.textContent='play';play.onclick=()=>htmlAudio.playSE(play.dataset.slot);document.body.append(play)}""")
        page.locator("#html-unlock").click()
        page.wait_for_function("htmlAudio.state==='UNLOCKED'")
        html=[]
        for i in range(1,20):
            slot=f"chain.{i}"
            page.locator("#html-play").evaluate("(e,s)=>e.dataset.slot=s",slot)
            page.locator("#html-play").click()
            page.wait_for_function("(id)=>htmlAudio.trace.some(e=>e.type==='play'&&e.id===id)",arg=slot,timeout=5000)
            html.append(slot)
        page.evaluate("htmlAudio.dispose()")
        assert not errors,errors
        b.close()
    print(json.dumps({"stage":"02-F","signal":digital,"html5":html,"errors":errors},ensure_ascii=False))
if __name__=="__main__":run()
