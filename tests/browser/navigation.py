"""D screen routing and confirmation tests; no mock persistence success."""
import json
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
def run():
    with sync_playwright() as p:
        b=selected_engine(p).launch()
        page=b.new_page(viewport={"width":1280,"height":720})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.add_init_script("Object.defineProperty(crypto, 'getRandomValues', {value: a => {if(window.seedDenied)throw new DOMException('seed unavailable','OperationError');a.fill(1); return a;}})")
        # Count real record writes without changing native request/transaction behavior.
        page.add_init_script("""(()=>{
          window.recordPuts=0;window.recordCompletes=0;
          const native=IDBObjectStore.prototype.put;
          IDBObjectStore.prototype.put=function(value,key){
            const req=native.call(this,value,key);
            if(this.name==='records'&&key==='record'){
              window.recordPuts++;
              this.transaction.addEventListener('complete',()=>window.recordCompletes++,{once:true});
            }
            return req;
          };
        })()""")
        page.clock.install()
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        def screen(s):
            page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
            assert page.locator(".screen:visible").count()==1
        def click(a):
            page.locator(".screen:visible button[data-action="+a+"]").click()
        screen("TITLE")
        def seed_error(action,expected,confirm=False):
            # The TITLE screen can appear before its first runtime frame.
            page.wait_for_function("(s)=>{const e=document.querySelector('#game-input');return e.dataset.state===s&&e.dataset.tick!==undefined}",arg=expected)
            before=page.locator("#game-input").get_attribute("data-tick")
            page.evaluate("window.seedDenied=true")
            click(action)
            if confirm:page.locator("#modal [data-yes]").click()
            page.wait_for_function("document.querySelector('#dialog-title').textContent==='開始できません'")
            screen(expected)
            after=page.locator("#game-input").get_attribute("data-tick")
            assert after==before,(expected,before,after)
            page.locator("#modal [data-no]").click()
            page.locator("#modal").wait_for(state="hidden")
            page.evaluate("window.seedDenied=false")
            screen(expected)
            page.wait_for_function("(a)=>document.activeElement.dataset.action===a",arg=action)
        seed_error("start","TITLE")
        page.keyboard.press("ArrowDown")
        assert page.evaluate("document.activeElement.dataset.action")=="help"
        page.keyboard.press("Enter")
        screen("HELP")
        page.keyboard.press("Escape")
        screen("TITLE")
        click("credits");screen("CREDITS");click("back")
        click("settings");screen("SETTINGS")
        for a,s in [("audio","AUDIO"),("images","IMAGES"),("controls","CONTROLS"),("display","DISPLAY"),("storage","STORAGE")]:
            click(a);screen(s)
            if s=="AUDIO":
                for a2,s2,n in [("chain","CHAIN",19),("normal","NORMAL",11),("bgm","BGM",3),("volume","VOLUME",0)]:
                    click(a2);screen(s2)
                    if n: assert page.locator(".screen:visible .slot-list li").count()==n
                    click("back");screen("AUDIO")
            if s=="IMAGES": assert page.locator(".screen:visible .slot-list li").count()==5
            click("back");screen("SETTINGS")
        click("back");screen("TITLE")
        click("start");screen("READY");screen("PLAY")
        page.keyboard.press("Escape");screen("PAUSE")
        seed_error("retry","PAUSE",True)
        click("retry")
        assert page.locator("#modal").is_visible()
        assert page.evaluate("document.activeElement.hasAttribute('data-no')")
        page.keyboard.press("Shift+Tab")
        assert page.evaluate("document.activeElement.hasAttribute('data-yes')")
        page.keyboard.press("Tab")
        assert page.evaluate("document.activeElement.hasAttribute('data-no')")
        page.keyboard.press("Escape")
        page.locator("#modal").wait_for(state="hidden")
        screen("PAUSE")
        page.wait_for_function("document.activeElement.dataset.action === 'retry'")
        click("retry");page.locator("#modal [data-yes]").click();screen("READY");screen("PLAY")
        page.keyboard.press("Escape");screen("PAUSE")
        click("title");page.locator("#modal [data-no]").click();screen("PAUSE")
        page.wait_for_function("document.activeElement.dataset.action==='title'")
        click("title");page.locator("#modal [data-yes]").click();screen("TITLE")
        click("start");screen("READY")
        assert page.locator("#score").inner_text()=="0"
        assert page.locator("#next").inner_text()=="—"
        page.clock.run_for(1100)
        screen("PLAY")
        # Real game rules and DOM keyboard events, virtual time only.
        page.keyboard.down("ArrowDown")
        for _ in range(180):
            page.clock.run_for(1000)
            if page.locator("#screen-RESULT").is_visible(): break
            page.keyboard.up("ArrowDown")
            page.clock.run_for(34)
            page.keyboard.down("ArrowDown")
        page.keyboard.up("ArrowDown")
        screen("RESULT")
        score=int(page.locator("#result-score").inner_text())
        assert score>=0
        assert int(page.locator("#screen-RESULT [data-best]").inner_text())>=score
        page.wait_for_function("window.recordCompletes===1")
        page.clock.run_for(1100)
        actual=page.evaluate("""async()=>{
          const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();const r=(await s.rows()).get('record');s.close();return {r,puts:window.recordPuts,completes:window.recordCompletes};
        }""")
        assert actual["r"]["score"]==score and actual["r"]["epoch"]==0 and actual["puts"]==actual["completes"]==1,actual
        seed_error("retry","RESULT")
        click("retry");screen("READY")
        assert page.locator("#score").inner_text()=="0"
        assert page.locator("#next").inner_text()=="—"
        page.clock.run_for(1100)
        screen("PLAY")
        page.set_viewport_size({"width":320,"height":240})
        page.clock.run_for(100)
        screen("PAUSE")
        click("resume")
        assert "ウィンドウ" in page.locator("#dialog-title").inner_text()
        page.locator("#modal [data-no]").click()
        page.locator("#modal").wait_for(state="hidden")
        page.set_viewport_size({"width":1280,"height":720})
        page.clock.run_for(100)
        screen("PAUSE")
        click("resume");screen("PLAY")
        assert page.evaluate("window.recordPuts")==1
        page.reload();page.locator('#storage-notice[data-ready=true]').wait_for(state='attached');screen("TITLE")
        title_score=int(page.locator("#screen-TITLE [data-best]").inner_text())
        restored=page.evaluate("""async()=>{
          const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();const r=(await s.rows()).get('record');s.close();return r;
        }""")
        assert restored==actual["r"] and title_score==score,(restored,title_score,score)
        assert page.evaluate("window.recordPuts")==0
        # RESULT has its own title action (no pause confirmation).
        click("start");screen("READY");page.clock.run_for(1100);screen("PLAY")
        page.keyboard.down("ArrowDown")
        for _ in range(180):
            page.clock.run_for(1000)
            if page.locator("#screen-RESULT").is_visible():break
            page.keyboard.up("ArrowDown");page.clock.run_for(34);page.keyboard.down("ArrowDown")
        page.keyboard.up("ArrowDown");screen("RESULT")
        page.wait_for_function("window.recordCompletes===1")
        click("title");screen("TITLE");assert not page.locator("#modal").is_visible()
        # Inject the documented SecurityError at the browser API boundary.
        # This is a denial-path simulation, not a native permission toggle.
        denied=b.new_page(viewport={"width":1280,"height":720})
        denied.on("pageerror",lambda e:errors.append(str(e)))
        denied.add_init_script("Object.defineProperty(IDBFactory.prototype,'open',{value(){throw new DOMException('test denied','SecurityError')}})")
        denied.goto("http://127.0.0.1:8000/puyopuyo/")
        denied.locator('#storage-notice[data-loaded=true]').wait_for(state='attached')
        assert denied.locator('#storage-notice').get_attribute('data-ready')!='true'
        denied.locator("#screen-TITLE [data-action=settings]").click()
        denied.locator("#screen-SETTINGS [data-action=storage]").click()
        for action in ["resetAssets","resetSettings","resetRecord"]:
            assert denied.locator("#screen-STORAGE [data-action="+action+"]").is_disabled()
        denied.locator("#screen-STORAGE [data-action=back]").click()
        denied.locator("#screen-SETTINGS [data-action=back]").click()
        denied.locator("#screen-TITLE [data-action=start]").click()
        denied.wait_for_function("document.querySelector('#screens').dataset.screen==='PLAY'")
        assert not errors,errors
        b.close()
    print(json.dumps({"stage":"02-D","navigation":"PASS","seedFailurePaths":["TITLE","PAUSE","RESULT"],"confirmTitleCancel":True,"resultTitle":True,"errors":errors}))
    print(json.dumps({"stage":"02-I","actualResult":actual,"reloadScore":score,"denialSimulation":"play continues with writes disabled","errors":errors}))
if __name__=="__main__":run()
