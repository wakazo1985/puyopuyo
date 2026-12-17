"""02-J viewport geometry in real Chromium (PC window sizes).
DPR is emulated; 200% text scale is not a physical browser zoom measurement.
"""
import json
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
BASE="http://127.0.0.1:8000/puyopuyo/"
SIZES=[(320,568),(360,640),(390,844),(768,1024),(1280,720),(1920,1080),(568,320),(844,390),(640,360)]
def run():
    results=[];errors=[];dpr=[]
    with sync_playwright() as p:
        b=selected_engine(p).launch()
        page=b.new_page(viewport={"width":1280,"height":720})
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto(BASE);page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        def click(a):
            try:
                page.locator(".screen:visible [data-action="+a+"]").click()
            except Exception:
                diagnostic=page.evaluate("""()=>({screen:document.querySelector('#screens').dataset.screen,saving:document.querySelector('#screens').dataset.saving,modal:document.querySelector('#modal').open,dialogTitle:document.querySelector('#dialog-title').textContent,active:document.activeElement?.outerHTML?.slice(0,300),audio:document.querySelector('#audio-notice').dataset.state,storage:document.querySelector('#storage-notice').textContent})""")
                print(json.dumps({"stage":"02-J","action":a,"diagnostic":diagnostic,"errors":errors},ensure_ascii=False),flush=True)
                raise
        def screen(s):page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
        def geometry():
            return page.evaluate("""()=>{
              const root=document.querySelector('.screen:not([hidden])'),w=innerWidth;
              const visible=e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden';
              const targets=[...root.querySelectorAll('button:not([hidden])')].filter(visible).map(e=>{const r=e.getBoundingClientRect();return {text:e.textContent,w:r.width,h:r.height,x:r.left,right:r.right,y:r.top,bottom:r.bottom};});
              const shortGaps=[];
              for(let i=0;i<targets.length;i++)for(let j=i+1;j<targets.length;j++){
                const a=targets[i],b=targets[j],dx=Math.max(0,a.x-b.right,b.x-a.right),dy=Math.max(0,a.y-b.bottom,b.y-a.bottom);
                if(Math.hypot(dx,dy)<7.9)shortGaps.push([a.text,b.text,dx,dy]);
              }
              const rgb=s=>(s.match(/[\\d.]+/g)||[]).map(Number);
              const opaque=(e)=>{for(let n=e;n;n=n.parentElement){const c=rgb(getComputedStyle(n).backgroundColor);if(c.length===3||c.length===4&&c[3]>=.99)return c.slice(0,3);}return [255,255,255];};
              const luminance=c=>c.slice(0,3).map(v=>v/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((a,v,i)=>a+v*[.2126,.7152,.0722][i],0);
              const ratio=(a,b)=>{const x=luminance(a),y=luminance(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);};
              const lowText=[],lowBoundary=[];
              const controls=[root,...root.querySelectorAll('button:not(:disabled),a,select:not(:disabled),label,h1,h2,p')].filter(visible);
              for(const e of controls){const css=getComputedStyle(e),foreground=rgb(css.color),background=opaque(e),r=ratio(foreground,background);if(r<4.5)lowText.push([e.textContent.slice(0,60),r]);
                if(e.matches('button,select')&&css.borderTopStyle!=='none'){const c=ratio(rgb(css.borderTopColor),opaque(e.parentElement));if(c<3)lowBoundary.push([e.textContent.slice(0,60),c]);}
              }
              return {screen:document.querySelector('#screens').dataset.screen,overflow:document.documentElement.scrollWidth>w+1||root.scrollWidth>root.clientWidth+1,minWidth:Math.min(...targets.map(t=>t.w)),minHeight:Math.min(...targets.map(t=>t.h)),outside:targets.filter(t=>t.x<-.5||t.right>w+.5).map(t=>t.text),shortGaps,lowText,lowBoundary};
            }""")
        def check(s,seen):
            screen(s);m=geometry();assert not m["overflow"] and not m["outside"] and m["minWidth"]>=47.9 and m["minHeight"]>=47.9 and not m["shortGaps"] and not m["lowText"] and not m["lowBoundary"],m;seen.append(m)
        for w,h in SIZES:
            for scale in [100,125,150]:
                page.set_viewport_size({"width":w,"height":h})
                click("settings");click("display")
                page.locator('[data-setting=textScale]').select_option(str(scale));click("apply")
                page.wait_for_function("(s)=>document.documentElement.style.fontSize===(16*s/100)+'px'&&!document.querySelector('#screens').dataset.saving",arg=scale)
                seen=[];check("DISPLAY",seen);click("back");check("SETTINGS",seen)
                click("audio");check("AUDIO",seen);click("volume");check("VOLUME",seen)
                original=page.locator('[data-setting=master]').input_value()
                page.locator('[data-setting-step=master][data-step="-1"]').click()
                assert int(page.locator('[data-setting=master]').input_value())==max(0,int(original)-1)
                page.locator('[data-setting-step=master][data-step="1"]').click()
                click("back");screen("AUDIO");click("chain");check("CHAIN",seen);click("back");click("normal");check("NORMAL",seen);click("back");click("bgm");check("BGM",seen);click("back");click("back")
                click("images");check("IMAGES",seen);page.locator('[data-slot="puyo.color.1"]').click();check("EDIT_IMAGE",seen)
                page.locator(".screen:visible [data-editor=cancel]").click();screen("IMAGES");click("back")
                click("controls");check("CONTROLS",seen);click("pad");check("PAD_SELECT",seen);click("back");click("back")
                click("storage");check("STORAGE",seen);click("back");click("back");check("TITLE",seen)
                click("help");check("HELP",seen);click("back")
                click("start")
                page.wait_for_function("document.querySelector('#modal').open||['READY','PLAY'].includes(document.querySelector('#screens').dataset.screen)")
                if page.locator("#modal").is_visible():
                    assert "ウィンドウ" in page.locator("#dialog-title").inner_text()
                    page.locator("#modal [data-no]").click();screen("TITLE");play={"adjustment":True}
                else:
                    def play_geometry():
                        return page.evaluate("""()=>{
                          const b=document.querySelector('#board').getBoundingClientRect(),hud=document.querySelector('.hud').getBoundingClientRect(),s=document.querySelector('#screen-PLAY').getBoundingClientRect();
                          return {phase:document.querySelector('#screens').dataset.screen,w:b.width,h:b.height,top:s.top,bottom:s.bottom,overlap:!(hud.right<=b.left+.5||hud.bottom<=b.top+.5||b.right<=hud.left+.5||b.bottom<=hud.top+.5),fits:s.left>=-.5&&s.top>=-.5&&s.right<=innerWidth+.5&&s.bottom<=innerHeight+.5};
                        }""")
                    def valid_play(metrics):
                        assert 119.9<=metrics["w"]<=240.1 and abs(metrics["h"]-2*metrics["w"])<1.1 and not metrics["overlap"] and metrics["fits"],(w,h,scale,metrics)
                    first=play_geometry();valid_play(first)
                    screen("PLAY");actual=play_geometry();valid_play(actual)
                    play={"initial":first,"falling":actual}
                    page.keyboard.press("Escape");screen("PAUSE");click("title");page.locator("#modal [data-yes]").click();screen("TITLE")
                results.append({"viewport":[w,h],"scale":scale,"screens":seen,"play":play})
        page.set_viewport_size({"width":320,"height":568})
        page.evaluate("document.documentElement.style.fontSize='32px'")
        check("TITLE",[]);click("settings");check("SETTINGS",[]);click("controls");check("CONTROLS",[]);click("back");click("back")
        page.keyboard.press("Tab")
        focus=page.evaluate("(()=>{const s=getComputedStyle(document.activeElement);return {style:s.outlineStyle,width:parseFloat(s.outlineWidth)}})()")
        assert focus["style"]!="none" and focus["width"]>=2,focus
        for factor in [1,2,3]:
            ctx=b.new_context(viewport={"width":1280,"height":900},device_scale_factor=factor)
            tab=ctx.new_page();tab.goto(BASE);tab.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
            tab.locator("#screen-TITLE [data-action=start]").click()
            tab.wait_for_function("document.querySelector('#screens').dataset.screen==='PLAY'")
            data=tab.evaluate("(()=>{const c=document.querySelector('#board');return {css:c.getBoundingClientRect().width,buffer:c.width,dpr:devicePixelRatio}})()")
            assert abs(data["buffer"]-data["css"]*factor)<=1.5 and data["dpr"]==factor,data
            dpr.append(data);ctx.close()
        assert not errors,errors
        print(json.dumps({"stage":"02-J","accessibility":{"viewportResults":results,"text200Geometry":True,"focus":focus,"dpr":dpr,"errors":errors}},ensure_ascii=False))
        b.close()
if __name__=="__main__":run()
