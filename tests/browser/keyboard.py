"""02-C physical browser keyboard dispatch (not hardware latency)."""
import json
from playwright.sync_api import sync_playwright
def run():
    with sync_playwright() as p:
        browser=p.chromium.launch()
        page=browser.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        page.locator("#start-test").click()
        region=page.locator("#game-input")
        page.wait_for_function("document.querySelector('#game-input').dataset.state === 'FALLING'")
        page.keyboard.press("ArrowLeft")
        page.wait_for_function("document.querySelector('#game-input').dataset.pose.startsWith('1,')")
        page.keyboard.press("KeyX")
        page.wait_for_function("document.querySelector('#game-input').dataset.pose.endsWith(',1')")
        page.keyboard.press("Escape")
        page.wait_for_function("document.querySelector('#game-input').dataset.state === 'PAUSE'")
        tick=region.get_attribute("data-tick")
        page.wait_for_timeout(150)
        assert region.get_attribute("data-tick")==tick
        page.locator("#start-test").click()
        page.wait_for_function("document.querySelector('#game-input').dataset.state === 'FALLING'")
        page.evaluate("window.dispatchEvent(new Event('blur'))")
        page.wait_for_function("document.querySelector('#game-input').dataset.state === 'PAUSE'")
        assert not errors,errors
        browser.close()
    print(json.dumps({"stage":"02-C","keyboard":"PASS","errors":errors}))
if __name__=="__main__":run()
