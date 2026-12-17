"""Production settings UI and real database across reload."""
import json
from playwright.sync_api import sync_playwright
from browser_backend import normal_storage_browser
def run():
    with sync_playwright() as p:
        b=normal_storage_browser(p)
        page=b.new_page(viewport={"width":1280,"height":720})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        base="http://127.0.0.1:8000/puyopuyo/"
        page.goto(base)
        page.locator('#storage-notice[data-loaded=true]').wait_for(state='attached'); assert page.locator('#storage-notice').get_attribute('data-ready')=='true', page.locator('#storage-notice').text_content(); assert page.locator('#screen-TITLE').is_visible()
        def click(a):page.locator(".screen:visible [data-action="+a+"]").click()
        def screen(s):page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
        click("settings");click("audio");click("volume")
        page.locator('[data-setting=master]').fill("37")
        page.locator('[data-setting=bgm]').fill("0")
        page.locator('[data-setting=se]').fill("0")
        page.locator('[data-setting=mute]').check()
        click("apply")
        page.wait_for_function("!document.querySelector('#screens').dataset.saving")
        click("back");click("back");click("controls")
        page.locator('[data-key-action=cw]').click();page.keyboard.press("ArrowLeft")
        assert "重複" in page.locator("[data-capture]").inner_text() and page.locator("[data-save-keys]").is_hidden()
        page.keyboard.press("KeyV");click("saveKeys")
        page.wait_for_function("document.querySelector('[data-key-action=cw]').textContent==='KeyV'")
        click("back");click("display")
        page.locator('[data-setting=textScale]').select_option("125")
        click("apply");page.wait_for_function("document.documentElement.style.fontSize==='20px'")
        click("back");click("images")
        page.locator('[data-slot="puyo.color.1"]').click()
        data=page.request.get(base+"assets/puyo/B.png").body()
        page.locator(".screen:visible [data-file]").set_input_files({"name":"green.png","mimeType":"image/png","buffer":data})
        page.wait_for_function("document.querySelector('#screen-EDIT_IMAGE [data-meta]').textContent.includes('green.png')")
        page.locator(".screen:visible [data-editor=apply]").click();screen("IMAGES")
        page.reload();page.locator('#storage-notice[data-loaded=true]').wait_for(state='attached'); assert page.locator('#storage-notice').get_attribute('data-ready')=='true', page.locator('#storage-notice').text_content(); assert page.locator('#screen-TITLE').is_visible()
        click("settings");click("images")
        assert "green.png" in page.locator('[data-slot-row="puyo.color.1"]').inner_text()
        click("back");click("audio");click("volume")
        assert page.locator('[data-setting=master]').input_value()=="37"
        assert page.locator('[data-setting=bgm]').input_value()=="0" and page.locator('[data-setting=se]').input_value()=="0"
        assert page.locator('[data-setting=mute]').is_checked()
        page.locator('[data-setting=bgm]').fill("70")
        page.locator('[data-setting=se]').fill("80")
        page.locator('[data-setting=mute]').uncheck()
        click("apply");page.wait_for_function("!document.querySelector('#screens').dataset.saving")
        click("back");click("back");click("controls")
        assert page.locator('[data-key-action=cw]').inner_text()=="KeyV"
        assert page.evaluate("document.documentElement.style.fontSize")== "20px"
        # Revision conflict on an actual settings screen must retain the candidate
        # and the other connection's saved value, never silently overwrite it.
        def rows():
            return page.evaluate("""async()=>{
              const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();
              const r=await s.rows();s.close();return {settings:r.get('settings')??null,record:r.get('record')??null,meta:r.get('meta'),custom:[...r].filter(([k,v])=>String(k).startsWith('asset:')&&v.mode==='custom').map(([k,v])=>[k,v.displayName,v.bytes])};
            }""")
        def close_error():
            page.locator("#modal[open]").wait_for()
            assert page.locator("#modal h2").inner_text()=="保存できません"
            page.locator("#modal [data-no]").click()
        click("back");click("audio");click("volume")
        page.locator('[data-setting=master]').fill("41")
        page.evaluate("""async()=>{
          const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();const snap=await s.load();
          await s.commit({settings:{...snap.settings,master:42}});await s.saveScore(123,0);s.close();
        }""")
        click("apply");close_error()
        assert page.locator('[data-setting=master]').input_value()=="41"
        assert rows()["settings"]["master"]==42
        page.wait_for_function("document.activeElement===document.querySelector('#screen-VOLUME [data-action=apply]')")
        page.reload();page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        click("settings");click("audio");click("volume")
        assert page.locator('[data-setting=master]').input_value()=="42"
        # A native readwrite transaction holds the same store long enough to
        # trigger the product's actual ten-second deadline, without mocking IDB.
        page.locator('[data-setting=master]').fill("43")
        before=rows()
        def hold():
            page.evaluate("""()=>{window.storageWarnings=[];window.warningObserver?.disconnect();window.warningObserver=new MutationObserver(()=>storageWarnings.push(document.querySelector('#storage-notice').textContent));warningObserver.observe(document.querySelector('#storage-notice'),{childList:true,characterData:true,subtree:true});}""")
            page.evaluate("""async()=>{
              const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();const db=await s.open();
              window.holdStorage=true;const tx=db.transaction('records','readwrite');const store=tx.objectStore('records');
              await new Promise((resolve,reject)=>{
                const next=()=>{const r=store.get('meta');r.onsuccess=()=>{resolve();if(window.holdStorage)next();};r.onerror=()=>reject(r.error);};next();
              });tx.oncomplete=()=>s.close();tx.onabort=()=>s.close();
            }""")
    
        def delayed(action,expected,confirm=False):
            original=rows()
            hold()
            click(action)
            if confirm:page.locator("#modal [data-yes]").click()
            page.wait_for_function("document.querySelector('#screens').dataset.saving==='true'")
            assert page.locator(".screen:visible [data-action=back]").is_disabled()
            page.wait_for_function("storageWarnings.some(x=>x.includes('保存状態不明'))",timeout=15000)
            page.evaluate("window.holdStorage=false")
            close_error()
            page.wait_for_function("document.querySelector('#storage-notice').textContent.includes('保存中断を確認')")
            page.wait_for_function("!document.querySelector('#screens').dataset.saving&&!document.querySelector('#modal').open")
            assert rows()==original,(action,"old data changed")
            screen(expected)
            page.wait_for_function("(a)=>document.activeElement.dataset.action===a",arg=action)
        delayed("apply","VOLUME")
        assert page.locator('[data-setting=master]').input_value()=="43" and rows()==before
        click("apply")
        page.wait_for_function("document.querySelector('#screen-VOLUME [data-value=master]').textContent==='43%'&&!document.querySelector('#screens').dataset.saving")
        assert rows()["settings"]["master"]==43
        page.wait_for_function("document.querySelector('#storage-notice').textContent.includes('保存完了を確認')")
        click("back");click("back");click("display")
        page.locator('[data-setting=textScale]').select_option("150")
        delayed("apply","DISPLAY")
        assert page.locator('[data-setting=textScale]').input_value()=="150"
        click("apply");page.wait_for_function("document.documentElement.style.fontSize==='24px'&&!document.querySelector('#screens').dataset.saving")
        click("back");click("controls")
        page.locator('[data-key-action=cw]').click();page.keyboard.press("KeyB")
        delayed("saveKeys","CONTROLS")
        assert "KeyB" in page.locator("[data-capture]").inner_text()
        click("saveKeys");page.wait_for_function("document.querySelector('[data-key-action=cw]').textContent==='KeyB'")
        click("back");click("storage")
        click("resetSettings");page.locator("#modal [data-no]").click()
        assert rows()["settings"]["master"]==43
        delayed("resetSettings","STORAGE",True)
        click("resetSettings");page.locator("#modal [data-yes]").click()
        page.wait_for_function("document.documentElement.style.fontSize==='16px'")
        after=rows();assert after["settings"]["master"]==80 and after["record"]["score"]==123 and after["custom"]==before["custom"]
        delayed("resetAssets","STORAGE",True)
        click("resetAssets");page.locator("#modal [data-yes]").click()
        page.wait_for_function("document.querySelector('[data-storage-size]').textContent.includes('0 bytes')")
        after=rows();assert not after["custom"] and after["record"]["score"]==123 and after["settings"]["master"]==80
        delayed("resetRecord","STORAGE",True)
        click("resetRecord");page.locator("#modal [data-yes]").click()
        page.wait_for_function("""async()=>{
          const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();const r=(await s.rows()).get('record');s.close();return r?.score===0&&r?.epoch===1;
        }""")
        assert rows()["settings"]["master"]==80 and not rows()["custom"]
        # A future schema on the actual product database disables every save
        # path; only the explicit destructive recovery remains available.
        page.evaluate("""async()=>{
          const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();await s.load();
          await s.transact((rows,store)=>store.put({...rows.get('settings'),version:9},'settings'));s.close();
        }""")
        page.reload();page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        click("settings");click("audio");click("volume")
        assert page.locator("#screen-VOLUME [data-action=apply]").is_disabled()
        click("back");click("back");click("display")
        assert page.locator("#screen-DISPLAY [data-action=apply]").is_disabled()
        click("back");click("controls")
        assert page.locator("#screen-CONTROLS [data-action=reset]").is_disabled() and page.locator("[data-key-action=cw]").is_disabled()
        click("back");click("images")
        assert page.locator("#screen-IMAGES [data-action=resetGroup]").is_disabled()
        page.locator('[data-slot="puyo.color.1"]').click()
        page.locator(".screen:visible [data-file]").set_input_files({"name":"future.png","mimeType":"image/png","buffer":data})
        page.wait_for_function("document.querySelector('#screen-EDIT_IMAGE [data-meta]').textContent.includes('future.png')")
        assert page.locator(".screen:visible [data-editor=apply]").is_disabled() and page.locator(".screen:visible [data-editor=reset]").is_disabled()
        page.locator(".screen:visible [data-editor=cancel]").click()
        click("back");click("storage")
        for action in ["resetAssets","resetSettings","resetRecord"]:assert page.locator("#screen-STORAGE [data-action="+action+"]").is_disabled()
        assert page.locator("[data-action=resetUnknown]").is_enabled()
        click("resetUnknown");page.locator("#modal [data-no]").click();assert rows()["settings"]["version"]==9
        click("resetUnknown");page.locator("#modal [data-yes]").click()
        page.locator('#storage-notice[data-ready=true]').wait_for(state='attached');screen("TITLE")
        assert rows()["settings"] is None and rows()["record"] is None and not rows()["custom"]
        assert not errors,errors
        print(json.dumps({"stage":"02-I","UI":"PASS","checks":["volume","allVolumeFieldsRestore","duplicateKeyRejected","key","display","asset","reload","revisionConflict","native10sTimeoutRetry","all six save classes native lock/abort/old data/focus/retry","resetSettings","resetAssets","resetRecord","unknownVersionDisabledRecovery"],"errors":errors}))
        b.close()
if __name__=="__main__":run()
