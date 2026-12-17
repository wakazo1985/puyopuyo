"""02-F real Howler playback; browser event timing, not acoustic latency."""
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
        page.evaluate("""async()=>{const {AudioManager}=await import('./app/audio/manager.mjs');window.testAudio=new AudioManager();await testAudio.load();}""")
        page.evaluate("()=>{const x=document.createElement('button');x.id='audio-test';x.textContent='test';x.onclick=()=>testAudio.unlock();document.body.append(x)}")
        page.locator("#audio-test").click()
        page.wait_for_function("testAudio.state==='UNLOCKED'")
        result=page.evaluate("""async()=>{
          const a=testAudio;const loaded=[...a.stock].filter(([k,h])=>h.state()==='loaded').map(([k])=>k);
          if(loaded.length!==30)throw Error('loaded '+loaded.length);
          const delay=ms=>new Promise(r=>setTimeout(r,ms));
          const lat=[];
          for(let rep=0;rep<5;rep++)for(let n=1;n<=19;n++){
            const id='chain.'+n,from=a.trace.length;
            if(!a.playSE(id))throw Error('play rejected '+id);
            for(let k=0;k<100&&!a.trace.slice(from).some(x=>x.type==='play'&&x.id===id);k++)await delay(2);
            const e=a.trace.slice(from).find(x=>x.type==='play'&&x.id===id);
            if(!e)throw Error('no play event '+id);lat.push(e.latency);
          }
          a.stopAll();
          for(const id of loaded.filter(x=>x.startsWith('se.'))){if(!a.playSE(id))throw Error('ordinary '+id);await delay(5);}
          if(a.active.size>4)throw Error('voice cap');a.stopAll();
          const sorted=lat.slice().sort((x,y)=>x-y);
          a.dispose();
          return {loaded:loaded.length,count:lat.length,p95:sorted[Math.ceil(sorted.length*.95)-1],max:sorted.at(-1),normal:11};
        }""")
        assert result["count"]==95 and result["p95"]<=80 and result["max"]<=150,result
        assert not errors,errors
        b.close()
    print(json.dumps({"stage":"02-F","SE":"PASS","result":result,"errors":errors}))
if __name__=="__main__":run()
