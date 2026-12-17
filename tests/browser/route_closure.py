"""02-J remaining applicable route branches in real Chromium and native IndexedDB.
The deadline test delays delivery of a genuine native complete event and advances
the JS clock; no fabricated successful persistence or physical-controller claim.
"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_backend import normal_storage_browser
BASE="http://127.0.0.1:8000/puyopuyo/"

def run():
    with sync_playwright() as p:
        b=normal_storage_browser(p)
        page=b.new_page(viewport={"width":1280,"height":900})
        errors=[]; checks=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.clock.install()
        page.goto(BASE);page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        def screen(s):page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
        def act(a):page.locator(".screen:visible [data-action="+a+"]").click()
        def ed(a):return page.locator(".screen:visible [data-editor="+a+"]")
        def close_error(target):
            page.locator("#modal[open]").wait_for()
            page.locator("#modal [data-no]").click()
            page.wait_for_function("(s)=>document.activeElement.matches(s)",arg=target)
        def snapshot():
            return page.evaluate("""async()=>{
              const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();
              const rows=await s.rows(),assets={};
              for(const [k,r] of rows){if(String(k).startsWith('asset:')&&r.mode==='custom')assets[k]={name:r.displayName,bytes:r.bytes,hash:Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',await r.blob.arrayBuffer())),v=>v.toString(16).padStart(2,'0')).join('')};}
              s.close();return {assets,meta:rows.get('meta'),settings:rows.get('settings')??null,record:rows.get('record')??null};
            }""")
        def abort_next_asset():
            page.evaluate("""()=>{
              const native=IDBObjectStore.prototype.put;
              window.nativeAssetAbort=0;
              IDBObjectStore.prototype.put=function(value,key){
                const req=native.call(this,value,key);
                if(String(key).startsWith('asset:')){
                  IDBObjectStore.prototype.put=native;
                  window.nativeAssetAbort++;
                  this.transaction.abort();
                }
                return req;
              };
            }""")
        paths=page.evaluate("""async()=>{
          const {COLORS}=await import('./app/assets/resolve.mjs');
          const {SE}=await import('./app/audio/se.mjs');
          const {BGM}=await import('./app/audio/bgm.mjs');
          return {...Object.fromEntries(Object.values(COLORS).map(x=>[x.id,x.path])),...SE,...Object.fromEntries(Object.entries(BGM).map(([k,v])=>[k,v[0]]))};
        }""")
        act("settings");act("controls")
        original=snapshot()
        capture=page.locator("#screen-CONTROLS [data-ctx=game][data-key-action=cw]")
        capture.click();act("cancelKey")
        assert page.locator("#screen-CONTROLS [data-save-keys]").is_hidden()
        capture.click();page.keyboard.press("KeyB")
        assert page.locator("#screen-CONTROLS [data-save-keys]").is_visible()
        act("cancelKey")
        capture.click();page.keyboard.press("KeyV");capture.click()
        assert page.locator("#screen-CONTROLS [data-save-keys]").is_hidden()
        page.keyboard.press("KeyB")
        assert "KeyB" in page.locator("#screen-CONTROLS [data-capture]").inner_text()
        act("cancelKey");act("reset");page.locator("#modal [data-no]").click()
        assert snapshot()==original;checks.append("key capture/draft cancel, recapture, reset confirmation cancel")
        act("back");act("storage")
        for action in ("resetAssets","resetRecord"):
            act(action);page.locator("#modal [data-no]").click()
            assert snapshot()==original
        checks.append("asset/record reset confirmation cancels")
        act("back")
        groups=[("IMAGES","puyo.color."),("CHAIN","chain."),("NORMAL","se."),("BGM","bgm.")]
        # One committed sentinel per group makes group reset isolation observable.
        for group,prefix in groups:
            if group=="CHAIN":act("audio")
            act(group.lower());slot=next(k for k in paths if k.startswith(prefix))
            name="sentinel-"+slot+Path(paths[slot]).suffix
            page.locator(".screen:visible [data-slot='"+slot+"']").click()
            page.locator(".screen:visible [data-file]").set_input_files({"name":name,"mimeType":"application/octet-stream","buffer":page.request.get(BASE+paths[slot]).body()})
            page.wait_for_function("(n)=>document.querySelector('.screen:not([hidden]) [data-meta]').textContent.includes(n)",arg=name)
            ed("apply").click();screen(group);act("back")
        act("back");screen("SETTINGS")
        assert len(snapshot()["assets"])==4
        for group,prefix in groups:
            if group=="CHAIN":act("audio")
            act(group.lower());screen(group)
            slot=next(k for k in paths if k.startswith(prefix))
            name="route-"+slot+Path(paths[slot]).suffix
            payload={"name":name,"mimeType":"application/octet-stream","buffer":page.request.get(BASE+paths[slot]).body()}
            before=snapshot()
            def batch_open():
                act("batch");screen("BATCH_"+("IMAGE" if group=="IMAGES" else group))
                page.locator(".screen:visible [data-file]").set_input_files(payload)
            def batch_valid():
                page.locator(".screen:visible [data-rows] select").first.select_option(slot)
                ed("validate").click()
                page.wait_for_function("document.querySelector('.screen:not([hidden]) [data-message]').textContent.includes('全候補')")
            def preview():
                ed("preview").click()
                if group=="IMAGES":
                    page.wait_for_function("(()=>{const i=document.querySelector('.screen:not([hidden]) [data-image]');return i&&!i.hidden&&i.complete&&i.naturalWidth>0})()")
                else:
                    page.wait_for_function("(()=>{const m=document.querySelector('.screen:not([hidden]) [data-message]')?.textContent;return m==='試聴中'||m==='試聴終了'})()")
                ed("stop").click()
            # Batch validation failure through the actual unassigned row.
            batch_open();ed("validate").click();close_error("[data-editor=validate]")
            assert ed("apply").is_disabled() and snapshot()==before
            batch_valid();preview();ed("cancel").click();screen(group)
            assert snapshot()==before
            # Genuine transaction abort, retained candidate and explicit retry.
            batch_open();batch_valid();abort_next_asset();ed("apply").click()
            close_error("[data-editor=apply]")
            assert page.evaluate("nativeAssetAbort")==1 and snapshot()==before and ed("apply").is_enabled()
            ed("apply").click();screen(group)
            changed=snapshot()
            assert changed["assets"]["asset:"+slot]["name"]==name
            assert {k:v for k,v in changed["assets"].items() if k!="asset:"+slot}=={k:v for k,v in before["assets"].items() if k!="asset:"+slot}
            # Group reset action is the batch reset branch, not the single-slot reset.
            act("batch");ed("reset").click();page.locator("#modal [data-no]").click()
            assert snapshot()==changed
            ed("reset").click();page.locator("#modal [data-yes]").click();screen(group)
            reset=snapshot();assert reset["assets"]=={k:v for k,v in before["assets"].items() if not k.startswith("asset:"+prefix)}
            assert reset["settings"]==before["settings"] and reset["record"]==before["record"]
            # Single slot preview, reset cancellation and real abort.
            page.locator(".screen:visible [data-slot='"+slot+"']").click()
            page.locator(".screen:visible [data-file]").set_input_files(payload)
            page.wait_for_function("(n)=>document.querySelector('.screen:not([hidden]) [data-meta]').textContent.includes(n)",arg=name)
            preview();ed("reset").click();page.locator("#modal [data-no]").click()
            assert snapshot()==reset
            abort_next_asset();ed("apply").click();close_error("[data-editor=apply]")
            assert page.evaluate("nativeAssetAbort")==1 and snapshot()==reset
            ed("cancel").click();screen(group)
            checks.append(group+" batch invalid/preview/cancel/native abort/retry/reset no/yes; individual preview/reset no/native abort/cancel")
            act("back")
        # AUDIO -> SETTINGS, then VOLUME. Hold delivery of a *native* complete
        # event; the real IDB has already committed before advancing the clock.
        act("back");screen("SETTINGS");act("audio");act("volume")
        def hold_complete():
            page.evaluate("""()=>{
              const descriptor=Object.getOwnPropertyDescriptor(IDBTransaction.prototype,'oncomplete');
              if(!descriptor?.set)throw Error('native oncomplete descriptor unavailable');
              window.actualComplete=false;window.releaseComplete=null;window.armComplete=true;
              Object.defineProperty(IDBTransaction.prototype,'oncomplete',{...descriptor,set(fn){
                if(this.mode!=='readwrite'||!window.armComplete)return descriptor.set.call(this,fn);
                window.armComplete=false;const tx=this;
                descriptor.set.call(this,function(ev){window.actualComplete=true;window.releaseComplete=()=>fn.call(tx,ev);});
              }});
              window.restoreComplete=()=>Object.defineProperty(IDBTransaction.prototype,'oncomplete',descriptor);
            }""")
        def pending_commit(value):
            hold_complete();page.locator('[data-setting=master]').fill(str(value));act("apply")
            page.wait_for_function("window.actualComplete===true")
            assert page.locator(".screen:visible [data-action=back]").is_disabled()
            page.clock.fast_forward(11000)
            page.wait_for_function("document.querySelector('#storage-notice').textContent.includes('保存状態不明')")
            assert snapshot()["settings"]["master"]==value
            assert page.locator(".screen:visible [data-action=apply]").is_disabled()
        pending_commit(57)
        page.evaluate("restoreComplete();releaseComplete()")
        page.wait_for_function("document.querySelector('#storage-notice').textContent.includes('保存完了を確認')&&!document.querySelector('#screens').dataset.saving")
        assert snapshot()["settings"]["master"]==57
        checks.append("genuine native commit, delayed completion notification, unknown then completed (virtual deadline)")
        pending_commit(63)
        # Reload while notification is unknown. Boot must trust native DB, not
        # stale UI or an unsaved draft.
        page.reload();page.locator('#storage-notice[data-ready=true]').wait_for(state='attached');screen("TITLE")
        act("settings");act("audio");act("volume")
        assert page.locator('[data-setting=master]').input_value()=="63"
        assert "保存状態不明" not in page.locator("#storage-notice").text_content()
        checks.append("reload during unknown notification restores native committed state")
        assert not errors,errors
        print(json.dumps({"stage":"02-J","routeClosure":{"checks":checks,"errors":errors}},ensure_ascii=False))
        b.close()
if __name__=="__main__":run()
