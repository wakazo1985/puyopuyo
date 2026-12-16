"""D screen routing and confirmation tests; no mock persistence success."""
import json
from playwright.sync_api import sync_playwright
def run():
    with sync_playwright() as p:
        b=p.chromium.launch()
        page=b.new_page(viewport={"width":1280,"height":720})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.add_init_script("Object.defineProperty(crypto, 'getRandomValues', {value: a => {a.fill(1); return a;}})")
        page.clock.install()
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        def screen(s):
            page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
            assert page.locator(".screen:visible").count()==1
        def click(a):
            page.locator(".screen:visible button[data-action="+a+"]").click()
        screen("TITLE")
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
        assert not errors,errors
        b.close()
    print(json.dumps({"stage":"02-D","navigation":"PASS","errors":errors}))
if __name__=="__main__":run()
