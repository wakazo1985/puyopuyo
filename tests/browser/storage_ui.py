"""Production settings UI and real database across reload."""
import json
from playwright.sync_api import sync_playwright
def run():
    with sync_playwright() as p:
        b=p.chromium.launch()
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
        click("apply")
        page.wait_for_function("!document.querySelector('#screens').dataset.saving")
        click("back");click("back");click("controls")
        page.locator('[data-key-action=cw]').click();page.keyboard.press("KeyV");click("saveKeys")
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
        click("back");click("back");click("controls")
        assert page.locator('[data-key-action=cw]').inner_text()=="KeyV"
        assert page.evaluate("document.documentElement.style.fontSize")== "20px"
        assert not errors,errors
        print(json.dumps({"stage":"02-I","UI":"PASS","checks":["volume","key","display","asset","reload"],"errors":errors}))
        b.close()
if __name__=="__main__":run()
