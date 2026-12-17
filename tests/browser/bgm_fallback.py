"""Real browser Ogg failure, WAV fallback, HTML5 path and mixed Web Audio output."""
import json
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
def run():
    with sync_playwright() as p:
        b=selected_engine(p).launch()
        results=[]
        for html5 in (False,True):
            page=b.new_page()
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            page.route("**/assets/audio/bgm/*.ogg",lambda route:route.abort())
            page.goto("http://127.0.0.1:8000/puyopuyo/")
            page.evaluate("""async(html5)=>{const {AudioManager}=await import('./app/audio/manager.mjs');window.fallbackAudio=new AudioManager({enableBGM:true,html5});await fallbackAudio.load();const x=document.createElement('button');x.id='fallback-test';x.textContent='unlock';x.onclick=()=>fallbackAudio.unlock();document.body.append(x)}""",html5)
            page.locator("#fallback-test").click()
            page.wait_for_function("fallbackAudio.music.info().playing&&fallbackAudio.trace.some(e=>e.type==='bgm.play'&&e.format==='wav')",timeout=20000)
            result=page.evaluate("""async html5=>{
              const a=fallbackAudio,m=a.music,wait=ms=>new Promise(r=>setTimeout(r,ms));
              const result={html5,format:m.voice.h._format?.[0]??'wav',slot:m.slot};
              if(!html5){
                const ctx=Howler.ctx,node=ctx.createAnalyser(),values=new Float32Array(2048);node.fftSize=2048;Howler.masterGain.connect(node);
                // Reuse the continuous AudioWorklet capture approach from bgm.py.
                // An analyser can retain its pre-mute ring when a backend stops
                // delivering input; report newly rendered quanta, not old samples.
                const source=`class MuteSignal extends AudioWorkletProcessor{
                  constructor(){super();this.ring=new Float32Array(2048);this.frames=0;this.port.onmessage=e=>{if(e.data==='reset'){this.frames=0;this.ring.fill(0);this.port.postMessage({reset:true});}else if(e.data==='report'){this.port.postMessage({frames:this.frames,peak:Math.max(...this.ring)});}};}
                  process(inputs,outputs){const ch=inputs[0]||[],n=outputs[0][0].length;for(let i=0;i<n;i++){let peak=0;for(const channel of ch)peak=Math.max(peak,Math.abs(channel[i]||0));this.ring[this.frames%2048]=peak;this.frames++;}return true;}
                }registerProcessor('mute-signal',MuteSignal);`;
                const url=URL.createObjectURL(new Blob([source],{type:'text/javascript'}));await ctx.audioWorklet.addModule(url);URL.revokeObjectURL(url);
                const monitor=new AudioWorkletNode(ctx,'mute-signal'),sink=ctx.createGain();sink.gain.value=0;
                Howler.masterGain.connect(monitor);monitor.connect(sink);sink.connect(ctx.destination);
                const message=command=>new Promise((resolve,reject)=>{const timer=setTimeout(()=>reject(Error('mute monitor timeout '+command)),2000);monitor.port.onmessage=e=>{clearTimeout(timer);resolve(e.data);};monitor.port.postMessage(command);});
                a.setVolume({master:1,bgm:1,se:1});
                try{
                  let peak=0;for(const id of ['se.land','se.game.start','se.allclear','chain.1'])a.playSE(id);
                  const voices=a.active.size;
                  for(let i=0;i<80;i++){node.getFloatTimeDomainData(values);peak=Math.max(peak,...values.map(Math.abs));await wait(10);}
                  if(!(voices===4&&peak>0&&peak<=1))throw Error('mixed signal '+peak+' voices '+voices);
                  result.mixedPeak=peak;result.seVoices=voices;
                  a.setVolume({muted:true});await message('reset');await wait(100);
                  node.getFloatTimeDomainData(values);result.analyserMutePeak=Math.max(...values.map(Math.abs));
                  const report=await message('report');result.mutePeak=report.peak;result.muteFrames=report.frames;result.masterGain=Howler.masterGain.gain.value;
                  if(report.frames<2048||result.mutePeak>.0001||result.masterGain!==0)throw Error('mute '+JSON.stringify(result));
                }finally{Howler.masterGain.disconnect(node);Howler.masterGain.disconnect(monitor);node.disconnect();monitor.disconnect();sink.disconnect();}
              }
              m.sceneChanged('PAUSE');if(m.info().playing)throw Error('pause');
              a.dispose();return result;
            }""",html5)
            assert not errors,errors
            results.append(result)
            page.close()
        b.close()
    print(json.dumps({"stage":"02-G","fallback":results,"errors":[]}))
if __name__=="__main__":run()
