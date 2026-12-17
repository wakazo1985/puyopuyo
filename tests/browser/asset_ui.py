"""Real production screen previews; no simulated persistence in production."""
import json
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
def run():
    with sync_playwright() as p:
        b=selected_engine(p).launch()
        page=b.new_page(viewport={"width":1280,"height":720})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        def click(a):page.locator(".screen:visible [data-action="+a+"]").click()
        click("settings");click("images")
        page.locator('[data-slot="puyo.color.1"]').click()
        ed=page.locator("#screen-EDIT_IMAGE")
        assert ed.is_visible()
        png=page.request.get("http://127.0.0.1:8000/puyopuyo/assets/puyo/B.png").body()
        ed.locator("[data-file]").set_input_files({"name":"green.png","mimeType":"image/png","buffer":png})
        page.wait_for_function("document.querySelector('#screen-EDIT_IMAGE [data-meta]').textContent.includes('green.png')")
        ed.locator("[data-editor=preview]").click()
        page.wait_for_function("document.querySelector('#screen-EDIT_IMAGE [data-image]').naturalWidth===128")
        url=ed.locator("[data-image]").get_attribute("src")
        page.evaluate("""async()=>{const {Storage}=await import('./app/storage/store.mjs');const original=Storage.prototype.commit;Storage.prototype.commit=async function(){throw Error('検査用保存拒否')};window.restoreCommit=()=>{Storage.prototype.commit=original;};}""")
        ed.locator("[data-editor=apply]").click()
        page.wait_for_function("document.querySelector('#screen-EDIT_IMAGE [data-message]').textContent.includes('検査用保存拒否')")
        page.locator("#modal [data-no]").click()
        page.wait_for_function("document.activeElement===document.querySelector('#screen-EDIT_IMAGE [data-editor=apply]')")
        page.evaluate("restoreCommit()")
        ed.locator("[data-editor=cancel]").click()
        assert page.locator("#screen-IMAGES").is_visible()
        assert page.evaluate("async u=>{try{await fetch(u);return false}catch{return true}}",url)
        assert "標準" in page.locator('[data-slot-row="puyo.color.1"]').inner_text()
        click("batch")
        ed=page.locator("#screen-BATCH_IMAGE")
        ed.locator("[data-file]").set_input_files([{"name":"a.png","mimeType":"image/png","buffer":png},{"name":"b.png","mimeType":"image/png","buffer":png}])
        ed.locator("[data-rows] select").nth(0).select_option("puyo.color.1")
        ed.locator("[data-rows] select").nth(1).select_option("puyo.color.1")
        ed.locator("[data-editor=validate]").click()
        page.wait_for_function("document.querySelector('#screen-BATCH_IMAGE [data-message]').textContent.includes('重複')")
        page.locator("#modal [data-no]").click()
        page.wait_for_function("document.activeElement===document.querySelector('#screen-BATCH_IMAGE [data-editor=validate]')")
        ed.locator("[data-rows] select").nth(1).select_option("puyo.color.2")
        ed.locator("[data-editor=validate]").click()
        page.wait_for_function("document.querySelector('#screen-BATCH_IMAGE [data-message]').textContent.includes('全候補')")
        ed.locator("[data-editor=cancel]").click()
        click("back");click("audio");click("chain")
        page.locator('[data-slot="chain.19"]').click()
        ed=page.locator("#screen-EDIT_CHAIN")
        wav=page.request.get("http://127.0.0.1:8000/puyopuyo/assets/audio/se/chain-01.wav").body()
        ed.locator("[data-file]").set_input_files({"name":"test.wav","mimeType":"audio/wav","buffer":wav})
        page.wait_for_function("document.querySelector('#screen-EDIT_CHAIN [data-meta]').textContent.includes('test.wav')")
        # Intercept only pending custom preview load.
        page.evaluate("""()=>{window.previewOrder=[];const load=Howl.prototype.load,unload=Howl.prototype.unload,revoke=URL.revokeObjectURL;
          Howl.prototype.load=function(){if(String(this._src).startsWith('blob:')){previewOrder.push(['load',String(this._src)]);return this;}return load.apply(this,arguments);};
          Howl.prototype.unload=function(){if(String(this._src).startsWith('blob:'))previewOrder.push(['unload',String(this._src)]);return unload.apply(this,arguments);};
          URL.revokeObjectURL=function(u){previewOrder.push(['revoke',u]);return revoke.call(URL,u);};
          window.restorePreviewMethods=()=>{Howl.prototype.load=load;Howl.prototype.unload=unload;URL.revokeObjectURL=revoke;};
        }""")
        ed.locator("[data-editor=preview]").click()
        page.wait_for_function("previewOrder.some(x=>x[0]==='load')")
        ed.locator("[data-editor=preview]").click()
        page.wait_for_function("previewOrder.filter(x=>x[0]==='load').length===2")
        ed.locator("[data-editor=stop]").click()
        order=page.evaluate("()=>{restorePreviewMethods();return previewOrder}")
        for kind,url in order:
            if kind=="load":
                assert order.index(["load",url])<order.index(["unload",url])<order.index(["revoke",url]),order
        ed.locator("[data-editor=preview]").click()
        page.wait_for_function("document.querySelector('#screen-EDIT_CHAIN [data-message]').textContent.includes('試聴')")
        ed.locator("[data-editor=stop]").click()
        ed.locator("[data-editor=cancel]").click()
        assert page.locator("#screen-CHAIN").is_visible()
        click("back");click("bgm")
        page.locator('[data-slot="bgm.play"]').click()
        ed=page.locator("#screen-EDIT_BGM")
        ed.locator("[data-editor=preview]").click()
        page.wait_for_function("document.querySelector('#screen-EDIT_BGM [data-message]').textContent==='試聴中'")
        page.wait_for_function("document.querySelector('#audio-notice').dataset.bgmPlaying==='false'")
        ed.locator("[data-editor=stop]").click()
        page.wait_for_function("document.querySelector('#audio-notice').dataset.bgmPlaying==='true'")
        ed.locator("[data-editor=cancel]").click()
        assert page.locator("#screen-BGM").is_visible()
        assert not errors,errors
        b.close()
    print(json.dumps({"stage":"02-H","UI":"PASS","checks":["image validation/preview","save unavailable preserves old","URL revocation","duplicate batch","valid batch","SE repeat preview/stop/cancel","pending Howl unload before URL revoke","BGM preview and resume"],"errors":errors}))
if __name__=="__main__":run()
