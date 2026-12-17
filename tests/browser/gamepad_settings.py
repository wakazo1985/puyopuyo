"""02-J real DB controller settings: nonstandard, discard, denial, timeout and scoped reset.
Gamepad snapshots/permission rejection injected at browser API boundary; actual native DB.
"""
import json
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
from gamepad import INIT,BASE

def run():
    with sync_playwright() as p:
        browser=selected_engine(p).launch()
        page=browser.new_page(viewport={"width":1280,"height":900})
        errors=[];checks=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.add_init_script(INIT.replace("value(){return window.testPads}","value(){if(window.denyPad)throw new DOMException('test Gamepad denied','SecurityError');return window.testPads}"))
        page.goto(BASE);page.bring_to_front()
        page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        def screen(s):page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
        def click(a):page.locator(".screen:visible [data-action="+a+"]").click()
        def choose(i):page.locator(".screen:visible [data-pad-index='"+str(i)+"']").click();screen("PAD_EDIT")
        def field(ctx,key,slot=0):return page.locator(".screen:visible [data-action=padCapture][data-ctx="+ctx+"][data-key="+key+"][data-slot='"+str(slot)+"']")
        def ready():page.wait_for_function("document.querySelector('[data-pad-capture]').textContent.includes('1つ入力')")
        def bind(ctx,key,slot,i,axis=False):
            field(ctx,key,slot).click();screen("PAD_CAPTURE");ready()
            if axis:
                page.evaluate("([i,v])=>window.testPads[1].axes[i]=v",[i,-1])
            else:page.evaluate("i=>setPadButton(1,i,1)",i)
            screen("PAD_EDIT")
            if axis:page.evaluate("i=>window.testPads[1].axes[i]=0",i)
            else:page.evaluate("i=>setPadButton(1,i,0)",i)
        def settings():
            return page.evaluate("""async()=>{
              const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();const rows=await s.rows();s.close();return rows.get('settings');
            }""")
        def saved():page.wait_for_function("document.querySelector('[data-pad-detail]').textContent==='保存しました。'")
        def back():click("back");screen("PAD_SELECT")
        def close_error():
            page.locator("#modal").wait_for(state='visible')
            assert "保存できません" in page.locator("#dialog-title").inner_text()
            page.locator("#modal [data-no]").click()
            page.wait_for_function("!document.querySelector('#modal').open")
        click("settings");click("controls");click("pad");screen("PAD_SELECT")
        # Explicit unavailable permission does not guess a device or disable keyboard navigation.
        page.evaluate("window.denyPad=true")
        page.wait_for_function("document.querySelector('#screen-PAD_SELECT [data-pad-state]').textContent.includes('取得できません')")
        assert page.locator(".screen:visible [data-pad-index]").count()==0
        click("back");screen("CONTROLS");click("pad");screen("PAD_SELECT")
        page.evaluate("""()=>{window.denyPad=false;window.testPads[1]=testPad(1);window.testPads[1].id='Manual test device';window.testPads[1].mapping='';}""")
        page.locator(".screen:visible [data-pad-index='1']").wait_for()
        choose(0);click("padApply");saved();standard=settings()
        assert len(standard["gamepad"]["profiles"])==1
        back();choose(1)
        assert page.locator(".screen:visible [data-action=padApply]").is_disabled()
        assert page.locator(".screen:visible [data-action=padCapture]").count()==10
        for ctx,keys in [("game",["left","right","cw","ccw","soft","pause"]),("menu",["previous","next","confirm","back"])]:
            for i,key in enumerate(keys):bind(ctx,key,0,i)
        bind("game","left",1,0,True)
        assert "軸 0" in field("game","left",1).inner_text()
        assert page.locator(".screen:visible [data-action=padApply]").is_enabled()
        # Cancel discard preserves every candidate; confirm discard restores saved empty nonstandard profile.
        click("back");page.locator("#modal [data-no]").click();screen("PAD_EDIT")
        assert "軸 0" in field("game","left",1).inner_text() and settings()==standard
        click("back");page.locator("#modal [data-yes]").click();screen("PAD_SELECT");choose(1)
        assert page.locator(".screen:visible [data-action=padApply]").is_disabled() and settings()==standard
        for ctx,keys in [("game",["left","right","cw","ccw","soft","pause"]),("menu",["previous","next","confirm","back"])]:
            for i,key in enumerate(keys):bind(ctx,key,0,i)
        bind("game","left",1,0,True)
        # Native IDB lock triggers product's real ten-second deadline and abort.
        page.evaluate("""async()=>{
          const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();const db=await s.open();
          window.holdPadStore=true;const tx=db.transaction('records','readwrite');const store=tx.objectStore('records');
          await new Promise((resolve,reject)=>{const next=()=>{const r=store.get('meta');r.onsuccess=()=>{resolve();if(window.holdPadStore)next();};r.onerror=()=>reject(r.error);};next();});
          tx.oncomplete=()=>s.close();tx.onabort=()=>s.close();
        }""")
        page.evaluate("""()=>{window.padWarnings=[];new MutationObserver(()=>padWarnings.push(document.querySelector('#storage-notice').textContent)).observe(document.querySelector('#storage-notice'),{childList:true,subtree:true,characterData:true});}""")
        click("padApply")
        assert "保存中" in page.locator("[data-pad-detail]").inner_text()
        assert page.locator(".screen:visible [data-action=padApply]").is_disabled()
        assert page.locator(".screen:visible [data-action=back]").is_disabled()
        assert field("game","left").is_disabled()
        page.wait_for_function("padWarnings.some(x=>x.includes('保存状態不明'))",timeout=15000)
        page.evaluate("window.holdPadStore=false")
        close_error()
        page.wait_for_function("document.querySelector('#storage-notice').textContent.includes('保存中断を確認')")
        assert settings()==standard and "軸 0" in field("game","left",1).inner_text()
        page.wait_for_function("document.activeElement===document.querySelector('#screen-PAD_EDIT [data-action=padApply]')")
        click("padApply");saved();both=settings();assert len(both["gamepad"]["profiles"])==2
        manual=next(x for x in both["gamepad"]["profiles"] if x["signature"]["id"]=="Manual test device")
        assert manual["game"]["left"]==[{"kind":"button","index":0},{"kind":"axis","index":0,"direction":-1}]
        assert both["keys"]==standard["keys"]
        checks.extend(["denied and recovered device enumeration","nonstandard no defaults","all ten manual assignments","axis second token","discard cancel and confirm","native ten-second lock/abort old profile preserved","focus after failure","native retry success"])
        page.reload();page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        page.evaluate("""()=>{window.testPads[1]=testPad(1);window.testPads[1].id='Manual test device';window.testPads[1].mapping='';}""")
        click("settings");click("controls");click("pad");screen("PAD_SELECT")
        page.locator(".screen:visible [data-pad-index='1']").wait_for();choose(1)
        assert "軸 0" in field("game","left",1).inner_text() and settings()==both
        # Reset confirmation is scoped, and cancel does not alter DB.
        click("padReset");page.locator("#modal [data-no]").click();screen("PAD_EDIT");assert settings()==both
        click("padReset");page.locator("#modal [data-yes]").click()
        page.wait_for_function("document.querySelector('[data-pad-detail]').textContent.includes('初期化しました')")
        assert page.locator(".screen:visible [data-action=padApply]").is_disabled()
        assert settings()==standard
        checks.extend(["native reload nonstandard profile","device reset cancel","device reset leaves other profile and keyboard unchanged"])
        assert not errors,errors
        print(json.dumps({"stage":"02-J","controllerSettings":{"checks":checks,"errors":errors}},ensure_ascii=False))
        browser.close()
if __name__=="__main__":run()
