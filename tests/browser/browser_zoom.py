"""02-J Chromium actual tab zoom via Chrome tabs API (not CSS or pinch zoom).
A temporary test-only extension is never shipped, and requests no host network access.
"""
import json,tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
from gamepad import BASE

# Dedicated public manifest key for this disposable test extension. No private
# key is required or distributed; the fixed ID permits direct page navigation.
PUBLIC_KEY="MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAkDtVJJNomzmRmcV8LxAtrf7IpqDz1VJtddc3gGaZRZsUf4QPlHsn7ObNyd98JOQBWj4TZvfWVcvQK9WCVLlJl1uRUoPd6zzEmWHtoS4HgNvxDwSuPVwy9zGCIc1yepEvcNPxTjEpmCozZlZjjRjFxPuWNYW2A5ghSt6Tz68yMBrkAEu0dG0gCIwk/FmZONR/plRnCn/wG2W8WEOZFdqntmRrXHim5+QVSTnHe5F5UxZ7uNr8JC69LafIwJMIgg565otx/bF2mkDNACAohQtOYcW2alB1CXAAegImYksqIRBaDadwbJ5CJNWTup0SFLB9YYSU73/5IdxZWSKsOPtPfwIDAQAB"
EXTENSION_ID="addbdnchpdnfkhiakencikphkhadfjfo"

def open_control(ctx):
    control=ctx.new_page()
    control.goto(f"chrome-extension://{EXTENSION_ID}/control.html",wait_until="domcontentloaded")
    control.wait_for_function("(id)=>chrome.runtime?.id===id&&typeof chrome.tabs?.setZoom==='function'&&typeof chrome.tabs?.getZoom==='function'",arg=EXTENSION_ID)
    return control

def run():
    with tempfile.TemporaryDirectory() as temp,sync_playwright() as p:
        root=Path(temp);ext=root/"zoom";ext.mkdir()
        (ext/"manifest.json").write_text(json.dumps({"manifest_version":3,"name":"Test browser zoom","version":"1.0.0","permissions":["tabs"],"key":PUBLIC_KEY,"action":{"default_popup":"control.html"}}))
        (ext/"control.html").write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>Local test zoom control</title></html>')
        ctx=p.chromium.launch_persistent_context(str(root/"profile"),channel="chromium",headless=True,no_viewport=True,args=[f"--disable-extensions-except={ext}",f"--load-extension={ext}","--window-size=1280,900"])
        page=ctx.pages[0] if ctx.pages else ctx.new_page()
        errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto(BASE);page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        # MV3 extension page is an explicit, persistent API caller. It does not
        # depend on a one-shot onInstalled event or background worker startup.
        control=open_control(ctx)
        control.on("pageerror",lambda e:errors.append(str(e)))
        page.bring_to_front()
        page.wait_for_function("document.visibilityState==='visible'&&document.hasFocus()")
        initial=page.evaluate("()=>({w:innerWidth,h:innerHeight,dpr:devicePixelRatio})")
        target=control.evaluate("""async(base)=>{const tabs=(await chrome.tabs.query({})).filter(t=>t.url===base);if(tabs.length!==1)throw Error('expected one product tab, got '+tabs.length);return tabs[0].id;}""",BASE)
        def set_zoom(scale):
            actual=control.evaluate("""async({id,z})=>{await chrome.tabs.setZoom(id,z);return await chrome.tabs.getZoom(id);}""",{"id":target,"z":scale})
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
        print(json.dumps({"stage":"02-J","actualBrowserZoom":{"apiCaller":"extension page","extensionId":EXTENSION_ID,"initial":initial,"zoomed":current,"factor":2,"checked":checked,"zoomDuringPlayPaused":True,"errors":errors}}))
        ctx.close()
if __name__=="__main__":run()
