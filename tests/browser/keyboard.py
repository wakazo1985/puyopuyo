"""02-C Chromium keyboard event dispatch; not physical hardware latency."""
import json
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine

def run():
    with sync_playwright() as p:
        browser=selected_engine(p).launch()
        page=browser.new_page(viewport={"width":1000,"height":720})
        errors=[]
        checks=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        region=page.locator("#game-input")
        start=page.locator("#screen-TITLE [data-action=start]")
        def state(s):
            page.wait_for_function("(s)=>document.querySelector('#game-input').dataset.state===s",arg=s)
        def pose():
            return tuple(map(int,region.get_attribute("data-pose").split(",")))
        def ticks(n):
            target=int(region.get_attribute("data-tick"))+n
            page.wait_for_function("(n)=>Number(document.querySelector('#game-input').dataset.tick)>=n",arg=target)
        def begin():
            if page.locator("#screen-PAUSE").is_visible():
                page.locator("#screen-PAUSE [data-action=resume]").click()
            else:
                start.click()
            assert not page.locator("#modal").is_visible(), page.locator("#dialog-title").inner_text()
            state("FALLING")
        begin()
        page.keyboard.press("ArrowLeft")
        page.wait_for_function("document.querySelector('#game-input').dataset.pose.startsWith('1,')")
        page.keyboard.down("KeyX")
        page.wait_for_function("document.querySelector('#game-input').dataset.pose.endsWith(',1')")
        page.keyboard.down("KeyX")
        ticks(4)
        assert pose()[2]==1
        checks.append("rotation repeat rejected")
        page.keyboard.down("KeyZ")
        ticks(4)
        assert pose()[2]==1
        page.keyboard.up("KeyX")
        ticks(3)
        assert pose()[2]==1
        page.keyboard.up("KeyZ")
        checks.append("held opposite rotation cancelled; no stale rotation")
        page.keyboard.down("ArrowLeft")
        page.keyboard.down("ArrowRight")
        ticks(2)
        x=pose()[0]
        ticks(15)
        assert pose()[0]==x
        page.keyboard.up("ArrowLeft")
        ticks(2)
        assert pose()[0]==min(x+1,4)
        page.keyboard.up("ArrowRight")
        checks.append("opposite lateral holds cancel; remaining direction resumes")
        page.keyboard.down("ArrowDown")
        y=pose()[1]
        ticks(3)
        page.keyboard.up("ArrowDown")
        assert pose()[1]>y
        checks.append("soft fall with rotated pair")
        page.keyboard.down("Escape")
        state("PAUSE")
        tick=region.get_attribute("data-tick")
        page.wait_for_timeout(150)
        assert region.get_attribute("data-tick")==tick
        begin()
        page.keyboard.down("Escape")
        ticks(4)
        assert region.get_attribute("data-state")=="FALLING"
        page.keyboard.up("Escape")
        checks.append("pause frozen; held Escape does not re-pause")
        page.keyboard.down("ArrowLeft")
        page.evaluate("window.dispatchEvent(new Event('blur'))")
        state("PAUSE")
        page.keyboard.up("ArrowLeft")
        x=pose()[0]
        begin()
        ticks(12)
        assert pose()[0]==x
        checks.append("window blur clears held movement")
        page.set_viewport_size({"width":960,"height":700})
        state("PAUSE")
        checks.append("resize pauses")
        begin()
        page.evaluate("const input=document.createElement('input'); input.id='test-edit'; document.body.append(input); input.focus()")
        state("PAUSE")
        assert page.evaluate("document.activeElement.id")=="test-edit", page.evaluate("document.activeElement.outerHTML")
        page.keyboard.press("KeyX")
        assert page.locator("#test-edit").input_value()=="x"
        assert region.get_attribute("data-state")=="PAUSE"
        region.focus()
        assert region.get_attribute("data-state")=="PAUSE"
        checks.append("focus loss pauses; editable key not captured; no auto-resume")
        assert not errors,errors
        browser.close()
    print(json.dumps({"stage":"02-C","keyboard":"PASS","checks":checks,"errors":errors}))
if __name__=="__main__":run()
