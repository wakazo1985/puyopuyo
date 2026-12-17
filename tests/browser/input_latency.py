"""02-J software input-to-render measurements; not physical input or display latency.
Actual Chromium product event/pose/render path, 100 samples per keyboard and injected pad.
"""
import json,math
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
from gamepad import INIT,BASE

PROBE="""async(source)=>{
 const el=document.querySelector('#game-input'),canvas=document.querySelector('#board');
 const orig=CanvasRenderingContext2D.prototype.drawImage;
 let draws=0;
 CanvasRenderingContext2D.prototype.drawImage=function(...a){const r=orig.apply(this,a);if(this.canvas===canvas)draws++;return r;};
 const raf=()=>new Promise(r=>requestAnimationFrame(r));
 const actions={left:['ArrowLeft',14,0,-1],right:['ArrowRight',15,0,1],cw:['KeyX',0,2,1],ccw:['KeyZ',2,2,-1],soft:['ArrowDown',13,1,1]};
 const data=[];
 try{
  for(const action of [...Array.from({length:5},()=>['left','right','cw','ccw']).flat(),...Array(5).fill('soft')]){
   await raf();await raf();
   if(el.dataset.state!=='FALLING')throw Error('sample not falling '+el.dataset.state);
   const [code,button,index,delta]=actions[action],before=el.dataset.pose.split(',').map(Number),startDraws=draws;
   const key=(type)=>new KeyboardEvent(type,{code,key:code,bubbles:true,cancelable:true});
   const event=source==='keyboard'?key('keydown'):null;
   const t0=event?event.timeStamp:performance.now();
   const result=await new Promise((resolve,reject)=>{
    let timer;
    const finish=(error,value)=>{observer.disconnect();clearTimeout(timer);if(error)reject(Error(error));else resolve(value);};
    const observer=new MutationObserver(()=>{
     if(el.dataset.state!=='FALLING')return finish('unexpected state '+el.dataset.state);
     const after=el.dataset.pose.split(',').map(Number);
     const expected=index===2?(before[index]+delta+4)%4:before[index]+delta;
     if(after[index]===expected&&draws>startDraws)
      finish(null,{action,ms:performance.now()-t0,draws:draws-startDraws,before,after,tick:Number(el.dataset.tick)});
    });
    observer.observe(el,{attributes:true,attributeFilter:['data-pose']});
    timer=setTimeout(()=>finish('input not rendered '+source+' '+action+' '+el.dataset.pose),1000);
    if(event)el.dispatchEvent(event);else setPadButton(0,button,1);
   });
   if(event)el.dispatchEvent(key('keyup'));else setPadButton(0,button,0);
   data.push(result);
  }
  return data;
 }finally{CanvasRenderingContext2D.prototype.drawImage=orig;}
}"""
def summarize(source,samples):
    groups={}
    for name,group in [("nonsoft",[x["ms"] for x in samples if x["action"]!="soft"]),("soft",[x["ms"] for x in samples if x["action"]=="soft"])]:
        values=sorted(group);p95=values[math.ceil(len(values)*.95)-1]
        assert p95<=(100 if name=="soft" else 50),(source,name,p95,values)
        if name=="nonsoft":assert max(values)<=100,(source,name,max(values))
        groups[name]={"n":len(values),"p95":p95,"max":max(values)}
    assert len(samples)==100 and all(x["draws"]>0 for x in samples)
    return {"groups":groups,"samples":samples,"count":len(samples)}

def run():
    with sync_playwright() as p:
        b=selected_engine(p).launch()
        page=b.new_page(viewport={"width":1280,"height":900})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.add_init_script(INIT);page.goto(BASE);page.bring_to_front()
        page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        def screen(s):page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
        def click(a):page.locator(".screen:visible [data-action="+a+"]").click()
        click("settings");click("controls");click("pad");screen("PAD_SELECT")
        page.locator(".screen:visible [data-pad-index='0']").click();screen("PAD_EDIT")
        click("back");screen("PAD_SELECT");click("back");screen("CONTROLS");click("back");screen("SETTINGS");click("back");screen("TITLE")
        result={}
        for source in ["keyboard","gamepad"]:
            samples=[]
            for _ in range(4):
                click("start");screen("PLAY");page.wait_for_function("document.querySelector('#game-input').dataset.state==='FALLING'")
                samples.extend(page.evaluate(PROBE,source))
                page.keyboard.press("Escape");screen("PAUSE")
                click("title");page.locator("#modal [data-yes]").click();screen("TITLE")
            result[source]=summarize(source,samples)
        assert not errors,errors
        print(json.dumps({"stage":"02-J","softwareLatency":result,"errors":errors},ensure_ascii=False))
        b.close()
if __name__=="__main__":run()
