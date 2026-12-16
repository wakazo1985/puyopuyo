"""Actual Howler BGM transitions and two loops of each complete original."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
def run():
    root=Path(__file__).resolve().parents[2]
    with sync_playwright() as p:
        b=p.chromium.launch()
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
          const loops=[];
          for(const state of ['TITLE','READY']){
            m.sceneChanged(state,{fresh:true});await until(()=>m.info().playing);
            const start=performance.now(),voice=m.voice,duration=voice.h.duration();let count=0;
            await new Promise((resolve,reject)=>{const timer=setTimeout(()=>reject(Error('loop timeout '+state)),(duration*2+12)*1000);voice.h.on('end',()=>{count++;if(count===2){clearTimeout(timer);resolve();}},voice.id);});
            const elapsed=(performance.now()-start)/1000;check(Math.abs(elapsed-2*duration)<1.5,'two real loops '+state);
            check(m.voice===voice&&m.info().playing,'one continuous voice '+state);loops.push({state,duration,elapsed,count});
          }
          a.dispose();return {checks,loops};
        }""")
        print(json.dumps({"stage":"02-G","BGM":result},ensure_ascii=False))
        assert not errors,errors
        b.close()
    report=json.loads((root/"dist/bgm-production.json").read_text())
    assert len(report["files"])==2
    print(json.dumps({"stage":"02-G","production":report["files"],"errors":errors}))
if __name__=="__main__":run()
