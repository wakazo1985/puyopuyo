"""95 real-time chain stages at the production 60 Hz clock.
Browser render/audio timestamp estimate, not physical display/speaker latency."""
import json
import os
import time
from contextlib import nullcontext
from importlib.metadata import version
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine, engine_name

def run():
    root=Path(__file__).resolve().parents[2]
    cases=json.loads((root/"docs/01/test_data/high-chain-reference-20261216.json").read_text())["results"][:5]
    # Only the fixed Linux WebKit 26.0 runner has the source-confirmed
    # GStreamer double-added context timestamp. Keep the original raw evidence;
    # use independent actual PulseAudio monitor PCM/PTS for the timing gate.
    pulse = engine_name()=="webkit" and os.environ.get("CHAIN_PUZZLE_VIRTUAL_OUTPUT")=="1"
    if pulse:
        from pulse_output import Capture
    with (Capture() if pulse else nullcontext()) as capture, sync_playwright() as p:
        b=selected_engine(p).launch()
        if pulse:
            assert b.version=="26.0" and version("playwright")=="1.57.0", (b.version,version("playwright"))
        page=b.new_page(viewport={"width":1280,"height":720})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        if pulse:
            # Separate document using the same production Howler, runtime,
            # render and audio modules. No unrelated application BGM on monitor.
            url="http://127.0.0.1:8000/puyopuyo/02-l-output-probe.html"
            page.route(url,lambda route:route.fulfill(status=200,content_type="text/html",body='<html><head><script src="./app/vendor/howler.core.min.js"></script></head><body></body></html>'))
            page.goto(url)
            before=time.time_ns()/1e6
            browser_now=page.evaluate("performance.timeOrigin+performance.now()")
            after=time.time_ns()/1e6
            assert before-5<=browser_now<=after+5,(before,browser_now,after)
        else:
            page.goto("http://127.0.0.1:8000/puyopuyo/")
        page.evaluate("""async()=>{const {AudioManager}=await import('./app/audio/manager.mjs');window.realSE=new AudioManager();await realSE.load();const btn=document.createElement('button');btn.id='realtime-unlock';btn.textContent='unlock';btn.onclick=()=>realSE.unlock();document.body.append(btn)}""")
        page.locator("#realtime-unlock").click()
        page.wait_for_function("realSE.state==='UNLOCKED'")
        result=page.evaluate("""async(cases)=>{
          const {runtime}=await import('./app/input/keyboard.mjs');
          const {create}=await import('./app/core/board.mjs');
          const {drawBoard}=await import('./app/render/board.mjs');
          const {ImageStore}=await import('./app/assets/resolve.mjs');
          const store=new ImageStore();await store.load();
          const canvas=document.createElement('canvas'),next=document.createElement('canvas');
          canvas.style.cssText='width:240px;height:480px';next.style.cssText='width:40px;height:80px';document.body.append(canvas,next);
          const a=realSE,boards=[],samples=[];
          const wait=ms=>new Promise(r=>setTimeout(r,ms));
          let seq=0;
          try{
            for(const c of cases){
              seq++;let pending=[],records=[],frameStart=0;
              const rt=runtime({onSE:e=>{
                const event={...e,session:seq};
                const at=performance.now(),from=a.trace.length;
                a.event(event);
                if(e.type==='ERASE')pending.push({chain:e.chain,at,from});
              },onChange:s=>{
                drawBoard(canvas,next,s,store);
                const drawAt=performance.now();
                while(pending.length){const item=pending.shift();records.push({...item,drawAt,tick:s.tick});}
              }});
              // Load the exact 01 reference board after READY; this is a fixture,
              // not a claim that the injected starting position was played to.
              rt.start(1);
              for(let i=0;i<60;i++)rt.session.tick({});
              rt.session.board=create(c.rows);rt.session.pair=null;
              rt.session.beginGravity();
              rt.clock.reset(Math.round(performance.now()*1000));rt.clock.resume(Math.round(performance.now()*1000));
              frameStart=performance.now();
              await new Promise((resolve,reject)=>{
                const frame=()=>{
                  try{
                    const state=rt.session.state;
                    if(state==='PAUSE')throw Error('real-time clock gap '+c.id);
                    if(state==='FALLING'||state==='RESULT'){resolve();return;}
                    if(performance.now()-frameStart>60000)throw Error('real-time timeout '+c.id);
                    rt.frame();requestAnimationFrame(frame);
                  }catch(e){reject(e);}
                };
                requestAnimationFrame(frame);
              });
              const elapsed=performance.now()-frameStart;
              await wait(50);
              if(records.length!==19||rt.session.score!==175080)throw Error('chain/score '+c.id);
              for(let i=0;i<records.length;i++){
                const r=records[i],slot='chain.'+(i+1);
                const request=a.trace.slice(r.from).filter(x=>x.type==='request'&&x.id===slot);
                const play=a.trace.slice(r.from).find(x=>x.type==='play'&&x.id===slot);
                if(r.chain!==i+1||request.length!==1||!play||play.outputEstimate===null)throw Error('missing/duplicate stage '+c.id+' '+slot);
                samples.push({board:c.id,chain:r.chain,tick:r.tick,eventToPlay:play.at-r.at,drawToPlay:Math.abs(r.drawAt-play.at),drawToOutputEstimate:Math.abs(r.drawAt-play.outputEstimate),outputClock:play.outputClock,drawAt:r.drawAt,playAt:play.at});
              }
              if(Math.abs(elapsed-rt.clock.processed*1000/60)>100)throw Error('clock elapsed mismatch '+c.id);
              boards.push({id:c.id,score:rt.session.score,stages:records.length,ticks:rt.clock.processed,elapsedMs:elapsed});
              a.stopAll();await wait(100);
            }
          }finally{a.dispose();canvas.remove();next.remove();}
          const stat=k=>{const v=samples.map(x=>x[k]).sort((a,b)=>a-b);return {n:v.length,p95:v[Math.ceil(v.length*.95)-1],max:v.at(-1)};};
          return {timeOrigin:performance.timeOrigin,boards,samples,event:stat('eventToPlay'),draw:stat('drawToPlay'),outputEstimate:stat('drawToOutputEstimate')};
        }""",cases)
        print(json.dumps({"stage":"02-F","realtimeBeforeAssertions":result,"errors":errors},ensure_ascii=False),flush=True)
        for key in ("event","draw"):
            assert result[key]["n"]==95 and result[key]["p95"]<=80 and result[key]["max"]<=150,result[key]
        if pulse:
            # Raw timestamp remains visibly invalid; the actual digital monitor
            # recording, not a mathematically shifted clock, supplies the gate.
            result["rawTimestampStatus"]="INVALID_GSTREAMER_OFFSET"
            result["virtualOutput"]=capture.analyze(root,result)
            print(json.dumps({"stage":"02-F","independentVirtualOutput":result["virtualOutput"],"rawTimestampStatus":result["rawTimestampStatus"]},ensure_ascii=False),flush=True)
            measured=result["virtualOutput"]["timing"]
            assert measured["n"]==95 and measured["p95"]<=80 and measured["max"]<=150,measured
        else:
            measured=result["outputEstimate"]
            assert measured["n"]==95 and measured["p95"]<=80 and measured["max"]<=150,measured
        assert not errors,errors
        b.close()
    print(json.dumps({"stage":"02-F","realtime":result,"errors":errors},ensure_ascii=False))
if __name__=="__main__":run()
