"""02-J Chromium actual tab zoom via Chrome tabs API (not CSS or pinch zoom).
A temporary test-only extension is never shipped, and requests no host network access.
"""
import json,tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
from gamepad import BASE

def run():
    with tempfile.TemporaryDirectory() as temp,sync_playwright() as p:
        root=Path(temp);ext=root/"zoom";ext.mkdir()
        (ext/"manifest.json").write_text(json.dumps({"manifest_version":3,"name":"Test browser zoom","version":"1.0.0","permissions":["tabs"],"background":{"service_worker":"worker.js"}}))
        (ext/"worker.js").write_text("chrome.runtime.onInstalled.addListener(()=>{});")
        ctx=p.chromium.launch_persistent_context(str(root/"profile"),channel="chromium",headless=True,no_viewport=True,args=[f"--disable-extensions-except={ext}",f"--load-extension={ext}","--window-size=1280,900"])
        worker=ctx.service_workers[0] if ctx.service_workers else ctx.wait_for_event("serviceworker")
        page=ctx.pages[0] if ctx.pages else ctx.new_page()
        errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto(BASE);page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        initial=page.evaluate("()=>({w:innerWidth,h:innerHeight,dpr:devicePixelRatio})")
        def set_zoom(scale):
            actual=worker.evaluate("""async(z)=>{const tabs=await chrome.tabs.query({});const t=tabs.find(t=>t.url?.startsWith('http://127.0.0.1:8000/puyopuyo/'));if(!t)throw Error('test tab missing');await chrome.tabs.setZoom(t.id,z);return await chrome.tabs.getZoom(t.id);}""",scale)
            assert actual==scale,actual
        set_zoom(2)
        page.wait_for_function("(v)=>Math.abs(devicePixelRatio/v.dpr-2)<.05&&Math.abs(innerWidth*v.dpr*2/(v.w*v.dpr)-1)<.06",arg=initial)
        current=page.evaluate("()=>({w:innerWidth,h:innerHeight,dpr:devicePixelRatio})")
        checked=[]
        def check(s):
            page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
            data=page.evaluate("""()=>{const e=document.querySelector('.screen:not([hidden])');return {overflow:document.documentElement.scrollWidth>innerWidth+1||e.scrollWidth>e.clientWidth+1,buttons:[...e.querySelectorAll('button:not([hidden])')].filter(x=>x.getClientRects().length).map(x=>{const r=x.getBoundingClientRect();return {w:r.width,h:r.height,left:r.left,right:r.right}})};}""")
            assert not data["overflow"] and all(x["w"]>=47.9 and x["h"]>=47.9 and x["left"]>=-.5 and x["right"]<=current["w"]+.5 for x in data["buttons"]),data
            checked.append(s)
        def click(a):page.locator(".screen:visible [data-action="+a+"]").click()
        check("TITLE");click("settings");check("SETTINGS")
        for a,s in [("audio","AUDIO"),("images","IMAGES"),("controls","CONTROLS"),("display","DISPLAY"),("storage","STORAGE")]:
            click(a);check(s);click("back");check("SETTINGS")
        click("back");check("TITLE");click("help");check("HELP");click("back");check("TITLE")
        # Actual browser zoom while playing must trigger the existing safe pause.
        set_zoom(1);page.wait_for_function("(v)=>Math.abs(devicePixelRatio-v.dpr)<.05",arg=initial)
        click("start");page.wait_for_function("document.querySelector('#screens').dataset.screen==='PLAY'")
        set_zoom(2);page.wait_for_function("document.querySelector('#screens').dataset.screen==='PAUSE'")
        assert not errors,errors
        print(json.dumps({"stage":"02-J","actualBrowserZoom":{"initial":initial,"zoomed":current,"factor":2,"checked":checked,"zoomDuringPlayPaused":True,"errors":errors}}))
        ctx.close()
if __name__=="__main__":run()
