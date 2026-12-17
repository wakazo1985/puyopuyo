"""Actual Session event -> Canvas first frame -> Howler. Headless, not acoustic hardware."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
def run():
    root=Path(__file__).resolve().parents[2]
    fixture=json.loads((root/"docs/01/test_data/high-chain-reference-20261216.json").read_text())
    cases=[{"id":x["id"],"rows":x["rows"]} for x in fixture["results"][:5]]
    two=json.loads((root/"docs/01/test_data/TC-R05-two-chain.json").read_text())
    with sync_playwright() as p:
        b=selected_engine(p).launch()
        page=b.new_page(viewport={"width":1280,"height":720})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        page.evaluate("""async()=>{const {AudioManager}=await import('./app/audio/manager.mjs');window.testSE=new AudioManager();await testSE.load();const btn=document.createElement('button');btn.id='unlock-se';btn.textContent='unlock';btn.onclick=()=>testSE.unlock();document.body.append(btn)}""")
        page.locator("#unlock-se").click()
        page.wait_for_function("testSE.state==='UNLOCKED'")
        result=page.evaluate("""async({cases,two})=>{
          const {Session}=await import('./app/core/session.mjs');
          const {create}=await import('./app/core/board.mjs');
          const {drawBoard}=await import('./app/render/board.mjs');
          const {ImageStore}=await import('./app/assets/resolve.mjs');
          const a=testSE,store=new ImageStore();await store.load();
          const b=document.createElement('canvas'),n=document.createElement('canvas');
          b.style.cssText='width:240px;height:480px';n.style.cssText='width:40px;height:80px';document.body.append(b,n);
          const wait=ms=>new Promise(r=>setTimeout(r,ms));
          const frame=()=>new Promise(r=>requestAnimationFrame(r));
          const check=(ok,label)=>{if(!ok)throw Error(label);checks.push(label);};
          const checks=[],timings=[],sessionEvents=[];
          let seq=0;
          async function boardRun(rows,expected,id){
            const pending=[];const s=new Session({onSE:e=>{const event={...e,session:seq};const t=performance.now();a.event(event);if(e.type==='ERASE')pending.push({chain:e.chain,t,from:a.trace.length-1,id:e.id});sessionEvents.push(event);}});
            seq++;s.start(1);for(let i=0;i<60;i++)s.tick({});s.board=create(rows);s.pair=null;
            let seen=0;
            async function observe(){
              if(!pending.length)return;
              const item=pending.shift();seen++;if(item.chain!==seen)throw Error('stage order '+id);
              drawBoard(b,n,s.snapshot(),store);const painted=await frame();
              const slot='chain.'+item.chain;
              let play;
              for(let i=0;i<100;i++){play=a.trace.slice(item.from).find(x=>x.type==='play'&&x.id===slot);if(play)break;await wait(2);}
              if(!play)throw Error('missing sound '+id+' '+slot);
              const requests=a.trace.slice(item.from).filter(x=>x.type==='request'&&x.id===slot);
              if(requests.length!==1)throw Error('duplicate request '+id+' '+slot);
              if(expected===19)timings.push({id,chain:item.chain,frameMinusPlay:Math.abs(painted-play.at),eventToPlay:play.at-item.t,outputEstimate:play.outputEstimate===null?null:Math.abs(painted-play.outputEstimate)});
            }
            s.beginGravity();await observe();
            let ticks=0;while(['GRAVITY','ERASE'].includes(s.state)&&ticks++<4000){s.tick({});await observe();}
            if(seen!==expected||ticks>=4000)throw Error('chain count '+id+' '+seen);
            a.stopAll();return {id,chains:seen,score:s.score};
          }
          const boards=[];
          for(const c of cases)boards.push(await boardRun(c.rows,19,c.id));
          const short=await boardRun(['......',...two.rows],2,'TC-R05');
          check(short.chains===2,'TC-A02 2-chain actual events');
          const one=Array(13).fill('......');one[12]='AAAA..';
          check((await boardRun(one,1,'TC-A01')).chains===1,'TC-A01 single event');
          function req(){return a.trace.filter(x=>x.type==='request').length;}
          let id=100000;const event=(type,extra={})=>a.event({type,session:seq,id:++id,...extra});
          event('ERASE',{chain:1});let count=req();a.event({type:'ERASE',chain:1,session:seq,id});check(req()===count,'duplicate refused');
          a.event({type:'START',session:seq-1,id:1});check(a.session===seq,'old session START refused');
          event('ERASE',{chain:20});check(a.trace.at(-1).id==='se.clear'||a.trace.slice(-3).some(x=>x.type==='request'&&x.id==='se.clear'),'out of range common');
          a.setMode('chain.2','silent');count=req();event('ERASE',{chain:2});check(req()===count&&![...a.active.values()].some(v=>v.chain),'silent no request stops previous');
          a.setMode('chain.2','common');event('ERASE',{chain:2});await wait(20);check(a.trace.slice(-4).some(x=>x.type==='play'&&x.id==='chain.2'&&x.source==='se.clear'),'explicit common');
          a.setMode('chain.2','custom',{state:()=> 'unloaded'});event('ERASE',{chain:2});await wait(20);check(a.trace.slice(-5).some(x=>x.type==='play'&&x.id==='chain.2'&&x.source==='chain.2'),'broken custom to stock');a.custom.delete('chain.2');a.setMode('chain.2','standard');
          a.stopAll();const old=a.stock.get('chain.3');a.stock.delete('chain.3');event('ERASE',{chain:3});await wait(20);check(a.trace.slice(-5).some(x=>x.type==='play'&&x.id==='chain.3'&&x.source==='se.clear'),'missing stock to common');a.stock.set('chain.3',old);
          a.stopAll();for(const slot of ['se.land','se.rotate','se.menu.select','se.menu.cancel','se.game.start','se.game.result','se.warning','se.pause','se.allclear','se.game.over']){a.playSE(slot);if(a.active.size>4)throw Error('voice limit');}
          check(a.active.size<=4&&[...a.active.values()].some(v=>v.priority===3),'priority cap');
          event('PAUSE',{silent:true});check(a.active.size===0,'automatic pause stops all');
          a.setVolume({muted:true});check(!a.playSE('chain.1'),'mute');a.setVolume({muted:false});a.stopAll();
          a.dispose();b.remove();n.remove();
          const stats=k=>{const v=timings.map(x=>x[k]).filter(x=>x!==null).sort((a,b)=>a-b);return {n:v.length,p95:v[Math.ceil(v.length*.95)-1]??null,max:v.at(-1)??null};};
          return {boards,checks,latency:stats('eventToPlay'),frame:stats('frameMinusPlay'),estimatedOutput:stats('outputEstimate')};
        }""",{"cases":cases,"two":two})
        print(json.dumps({"stage":"02-F","integrated":result},ensure_ascii=False))
        assert result["latency"]["n"]==95 and result["latency"]["p95"]<=80 and result["latency"]["max"]<=150,result
        assert result["frame"]["p95"]<=80 and result["frame"]["max"]<=150,result
        assert not errors,errors
        b.close()
    report=json.loads((root/"dist/se-production.json").read_text())
    assert len(report["files"])==30 and len({x["sha256"] for x in report["files"]})==30
    for x in report["files"]:
        assert 0 < x["gain"] <= 1 and x["peak"] <= 1, x
        assert abs(x["peak"]-x["sourcePeak"]*x["gain"]) <= 2/32768,x
        if x["sourcePeak"] > 1: assert x["gain"] < 1,x
    print(json.dumps({"stage":"02-F","production":report["files"],"ffmpeg":report["ffmpeg"]},ensure_ascii=False))
if __name__=="__main__":run()
