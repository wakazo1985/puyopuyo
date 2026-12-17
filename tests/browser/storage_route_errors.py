"""TC-S02 storage route failure matrix: actual product UI and native IDB.
QuotaExceededError is deliberately injected at the object-store write boundary,
then the genuine transaction abort/rollback is checked. The existing separate
storage_capacity.py exercises a browser-enforced quota; this is not that test.
A second real connection creates each applicable revision conflict.
Record reset has its own epoch contract, not a settings revision precondition.
"""
import json
from playwright.sync_api import sync_playwright
from browser_backend import normal_storage_browser
from gamepad import BASE, INIT

CASES = {
    "volume": ("apply", "settings", False),
    "display": ("apply", "settings", False),
    "keys": ("saveKeys", "settings", False),
    "resetAssets": ("resetAssets", "asset:", True),
    "resetSettings": ("resetSettings", "settings", True),
    "resetRecord": ("resetRecord", "record", True),
    "pad": ("padApply", "settings", False),
}

def run():
    with sync_playwright() as p:
        browser = normal_storage_browser(p)
        results = []
        for name, (action, target, confirmed) in CASES.items():
            context = browser.new_context(viewport={"width": 1280, "height": 900})
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.add_init_script(INIT)
            def ready():
                page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
                page.locator('#screen-TITLE').wait_for()
            def click(a):
                page.locator(".screen:visible [data-action="+a+"]").click()
            def trigger():
                click(action)
                if confirmed:
                    page.locator("#modal [data-yes]").click()
            def snapshot():
                return page.evaluate("""async()=>{
                    const {Storage}=await import('./app/storage/store.mjs');
                    const s=new Storage();try{
                        const rows=await s.rows(),assets={};
                        for(const [k,r] of rows)if(String(k).startsWith('asset:')&&r.mode==='custom'){
                            assets[k]={name:r.displayName,bytes:r.bytes,hash:Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',await r.blob.arrayBuffer())),v=>v.toString(16).padStart(2,'0')).join('')};
                        }
                        return {assets,meta:rows.get('meta'),settings:rows.get('settings')??null,record:rows.get('record')??null};
                    }finally{s.close();}
                }""")
            def seed():
                page.evaluate("""async()=>{
                    const {Storage}=await import('./app/storage/store.mjs');
                    const s=new Storage();try{
                        const v=await s.load();
                        await s.commit({settings:{...v.settings,master:37,textScale:125}});
                        await s.saveScore(91,v.record.epoch);
                    }finally{s.close();}
                }""")
                page.reload();ready()
                click("settings");click("images")
                page.locator(".screen:visible [data-slot='puyo.color.1']").click()
                png=page.request.get(BASE+"assets/puyo/B.png").body()
                page.locator(".screen:visible [data-file]").set_input_files({"name":"sentinel.png","mimeType":"image/png","buffer":png})
                page.wait_for_function("document.querySelector('.screen:not([hidden]) [data-meta]').textContent.includes('sentinel.png')")
                page.locator(".screen:visible [data-editor=apply]").click()
                page.locator("#screen-IMAGES").wait_for()
                page.reload();ready()
            def prepare():
                click("settings")
                if name=="volume":
                    click("audio");click("volume")
                    page.locator("[data-setting=master]").fill("46")
                elif name=="display":
                    click("display");page.locator("[data-setting=textScale]").select_option("150")
                elif name=="keys":
                    click("controls");page.locator("#screen-CONTROLS [data-ctx=game][data-key-action=cw]").click()
                    page.keyboard.press("KeyB")
                elif name=="pad":
                    click("controls");click("pad")
                    page.locator(".screen:visible [data-pad-index='0']").click()
                    page.locator("#screen-PAD_EDIT").wait_for()
                else:
                    click("storage")
                assert page.locator(".screen:visible [data-action="+action+"]").is_enabled(),name
            def candidate():
                if name=="volume":return page.locator("[data-setting=master]").input_value()
                if name=="display":return page.locator("[data-setting=textScale]").input_value()
                if name=="keys":return page.locator("#screen-CONTROLS [data-capture]").inner_text()
                if name=="pad":return page.locator("#screen-PAD_EDIT [data-pad-bindings]").inner_text()
                return action
            def error_dialog(message):
                page.locator("#modal[open]").wait_for()
                assert message in page.locator("#modal").inner_text(),(name,page.locator("#modal").inner_text())
                page.locator("#modal [data-no]").click()
                page.wait_for_function("(a)=>document.activeElement.dataset.action===a",arg=action)
                assert page.locator(".screen:visible [data-action="+action+"]").is_enabled()
            def outcome(before, after):
                if name=="volume":assert after["settings"]["master"]==46
                elif name=="display":assert after["settings"]["textScale"]==150
                elif name=="keys":assert after["settings"]["keys"]["game"]["cw"]=="KeyB"
                elif name=="pad":assert len(after["settings"]["gamepad"]["profiles"])==1
                elif name=="resetAssets":assert not after["assets"]
                elif name=="resetSettings":assert after["settings"]["master"]==80 and after["settings"]["textScale"]==100
                elif name=="resetRecord":assert after["record"]["score"]==0 and after["record"]["epoch"]==before["record"]["epoch"]+1
                if name!="resetAssets":assert after["assets"]==before["assets"]
                if name!="resetRecord":assert after["record"]==before["record"]
                if name in ("resetAssets","resetRecord"):assert after["settings"]==before["settings"]
            def success(before):
                trigger()
                page.wait_for_function("!document.querySelector('#screens').dataset.saving&&!document.querySelector('#modal').open")
                if name=="pad":
                    page.wait_for_function("document.querySelector('[data-pad-detail]').textContent==='保存しました。'")
                page.wait_for_function("async(prev)=>{const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();try{const r=await s.rows();return r.get('meta').revision!==prev.rev||(r.get('record')?.epoch??0)!==prev.epoch;}finally{s.close();}}",arg={"rev":before["meta"]["revision"],"epoch":before["record"]["epoch"]})
                after=snapshot();outcome(before,after)
                page.reload();ready();assert snapshot()==after
                return after
            page.goto(BASE);ready();seed();prepare()
            before=snapshot();draft=candidate()
            page.evaluate("""prefix=>{
                const original=IDBObjectStore.prototype.put;
                window.quotaHits=0;
                IDBObjectStore.prototype.put=function(v,k){
                    if(this.transaction.mode==='readwrite'&&(prefix.endsWith(':')?String(k).startsWith(prefix):k===prefix)){
                        IDBObjectStore.prototype.put=original;window.quotaHits++;
                        throw new DOMException('injected quota at native write boundary','QuotaExceededError');
                    }
                    return original.call(this,v,k);
                };
            }""",target)
            trigger();error_dialog("保存容量")
            assert page.evaluate("quotaHits")==1 and snapshot()==before and candidate()==draft,name
            # A real second connection updates revision with a distinct committed
            # settings value. A stale editor must not overwrite this snapshot.
            page.evaluate("""async()=>{
                const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();
                try{const v=await s.load();await s.commit({settings:{...v.settings,master:42}});}
                finally{s.close();}
            }""")
            concurrent=snapshot()
            if name=="resetRecord":
                # Score reset intentionally follows record epoch, independent of
                # settings revision. An in-flight legacy epoch cannot resurrect it.
                after=success(concurrent)
                page.evaluate("""async(epoch)=>{
                    const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();
                    try{await s.load();await s.saveScore(999,epoch);}finally{s.close();}
                }""",concurrent["record"]["epoch"])
                assert snapshot()==after
                conflict="independent settings revision + stale record epoch rejected"
            else:
                trigger();error_dialog("別タブ")
                assert snapshot()==concurrent and candidate()==draft,name
                page.reload();ready();assert snapshot()==concurrent
                prepare();success(concurrent)
                conflict="native revision conflict, old values retained, reload + retry"
            assert not errors,(name,errors)
            results.append({"route":name,"quota":"injected QuotaExceededError / genuine rollback / focus / retained candidate", "concurrency":conflict,"persistentRetry":True,"errors":errors})
            context.close()
        print(json.dumps({"stage":"02-J","storageRouteErrors":results},ensure_ascii=False))
        browser.close()

if __name__=="__main__":
    run()
