"""02-L environment diagnosis: native audio clock and IndexedDB Blob.
Private/ephemeral behavior is recorded separately from regular PC profile.
No browser security preferences, product data or audio API are replaced.
"""
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine, engine_name

BASE="http://127.0.0.1:8000/puyopuyo/"

BLOB="""async()=>{let db;const name='02-l-native-blob-'+crypto.randomUUID();
try{
 db=await new Promise((resolve,reject)=>{const r=indexedDB.open(name,1);r.onupgradeneeded=()=>r.result.createObjectStore('records');r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error);});
 const blob=new Blob([new Uint8Array([0,1,2,255])],{type:'application/octet-stream'});
 await new Promise((resolve,reject)=>{const t=db.transaction('records','readwrite');t.oncomplete=resolve;t.onabort=()=>reject(t.error);t.onerror=()=>reject(t.error);t.objectStore('records').put(blob,'probe');});
 const v=await new Promise((resolve,reject)=>{const r=db.transaction('records').objectStore('records').get('probe');r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error);});
 const bytes=Array.from(new Uint8Array(await v.arrayBuffer()));
 return {status:v instanceof Blob&&v.type===blob.type&&JSON.stringify(bytes)==='[0,1,2,255]'?'PASS':'FAIL',bytes};
}catch(e){return {status:'FAIL',name:e?.name,message:e?.message};}finally{db?.close();indexedDB.deleteDatabase(name);}
}"""

def native_page(page):
    # Only blank HTML is supplied; all WebAudio/IDB calls are native.
    url=BASE+"02-l-native-probe.html"
    page.route(url,lambda route:route.fulfill(status=200,content_type="text/html",body="<html><body>Native browser probe</body></html>"))
    page.goto(url)

def check_private_recovery(page, raw):
    if raw["status"]=="PASS":
        return {"result":"NOT_APPLICABLE","reason":"native ephemeral Blob write succeeded"}
    page.goto(BASE)
    page.locator('#storage-notice[data-loaded=true]').wait_for(state='attached')
    ready=page.locator('#storage-notice').get_attribute('data-ready')=='true'
    def click(a):
        page.locator(".screen:visible [data-action="+a+"]").click()
    def screen(s):
        page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
    if ready:
        click("settings");click("images")
        before=page.locator('[data-slot-row="puyo.color.1"]').inner_text()
        page.locator('[data-slot="puyo.color.1"]').click()
        data=page.request.get(BASE+"assets/puyo/B.png").body()
        page.locator(".screen:visible [data-file]").set_input_files({"name":"private-test.png","mimeType":"image/png","buffer":data})
        page.wait_for_function("document.querySelector('#screen-EDIT_IMAGE [data-meta]').textContent.includes('private-test.png')")
        page.locator(".screen:visible [data-editor=apply]").click()
        page.wait_for_function("document.querySelector('#modal').open||document.querySelector('#screens').dataset.screen==='IMAGES'")
        if page.locator("#modal").is_visible():
            warning=page.locator("#modal p").text_content()
            assert "保存済みの素材は変更していません" in warning,warning
            page.locator("#modal [data-no]").click()
            page.locator(".screen:visible [data-editor=cancel]").click();screen("IMAGES")
            assert page.locator('[data-slot-row="puyo.color.1"]').inner_text()==before
            result={"result":"PASS","mode":"native write rejected, old value retained","warning":warning}
        else:
            assert "private-test.png" in page.locator('[data-slot-row="puyo.color.1"]').inner_text()
            result={"result":"PASS","mode":"actual application write succeeded"}
        click("back");screen("SETTINGS");click("back");screen("TITLE")
    else:
        result={"result":"PASS","mode":"DB unavailable, standard fallback","warning":page.locator("#storage-notice").text_content()}
        screen("TITLE")
    click("start")
    page.wait_for_function("['READY','PLAY'].includes(document.querySelector('#screens').dataset.screen)")
    result["playContinues"]=True
    return result

def audio(page):
    page.evaluate("""()=>{const button=document.createElement('button');button.id='native-audio-probe';button.textContent='native audio clock';document.body.prepend(button);button.onclick=()=>{window.clockProbe=(async()=>{const c=new AudioContext();let failure=null;try{await Promise.race([c.resume(),new Promise((_,reject)=>setTimeout(()=>reject(Error('resume timeout')),4000))]);}catch(e){failure=String(e);}
      const o=c.createOscillator(),g=c.createGain();g.gain.value=0.01;o.connect(g).connect(c.destination);o.start();
      const sample=()=>({now:performance.now(),currentTime:c.currentTime,stamp:c.getOutputTimestamp?.(),baseLatency:c.baseLatency,outputLatency:c.outputLatency,state:c.state});
      const samples=[sample()];for(let i=0;i<3;i++){await new Promise(r=>setTimeout(r,250));samples.push(sample());}o.stop();
      const status=!failure&&samples[3].state==='running'&&samples[3].currentTime>samples[0].currentTime?'PASS':'FAIL';
      await Promise.race([c.close(),new Promise(r=>setTimeout(r,1000))]);return {status,failure,samples};})();};}""")
    page.locator("#native-audio-probe").click()
    return page.evaluate("window.clockProbe")

def run():
    with sync_playwright() as p, TemporaryDirectory(prefix="02-l-profile-") as tmp:
        engine=selected_engine(p)
        context=engine.launch_persistent_context(str(Path(tmp)/"normal"),headless=True,viewport={"width":1280,"height":900})
        try:
            page=context.pages[0] if context.pages else context.new_page()
            native_page(page)
            normal=page.evaluate(BLOB)
            clock=audio(page)
        finally:
            context.close()
        browser=engine.launch()
        try:
            page=browser.new_page()
            native_page(page)
            private=page.evaluate(BLOB)
            print(json.dumps({"stage":"02-L","engine":engine_name(),"nativeProbeBeforeRecovery":{"normalProfileBlob":normal,"ephemeralBlob":private,"nativeAudio":clock}},ensure_ascii=False),flush=True)
            recovery=check_private_recovery(page,private)
        finally:
            browser.close()
    print(json.dumps({"stage":"02-L","engine":engine_name(),"environmentProbe":{"normalProfileBlob":normal,"ephemeralBlob":private,"privateRecovery":recovery,"nativeAudio":clock,"physical":"NOT_RUN"}},ensure_ascii=False),flush=True)
    return 0 if normal["status"]==clock["status"]=="PASS" else 1

if __name__=="__main__":
    sys.exit(run())
