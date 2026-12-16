"""E Canvas render and 01 stock asset integration."""
import json
from playwright.sync_api import sync_playwright
def run():
    with sync_playwright() as p:
        browser=p.chromium.launch()
        page=browser.new_page(viewport={"width":1280,"height":720},device_scale_factor=2)
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        data=page.evaluate("""async()=>{const {ImageStore}=await import('./app/assets/resolve.mjs');const s=new ImageStore();await s.load();return [...s.stock].map(([c,i])=>[c,i.naturalWidth,i.naturalHeight]).sort();}""")
        assert data==[[c,128,128] for c in "ABCDE"],data
        page.locator("#screen-TITLE [data-action=start]").click()
        page.wait_for_function("document.querySelector('#game-input').dataset.state==='FALLING'")
        dimensions=page.locator("#board").evaluate("(c)=>({w:c.width,h:c.height,css:c.getBoundingClientRect().width})")
        assert dimensions["w"]==round(dimensions["css"]*2),dimensions
        assert dimensions["h"]==dimensions["w"]*2,dimensions
        assert page.locator("#next").text_content()!="—"
        result=page.evaluate("""async()=>{const {ImageStore}=await import('./app/assets/resolve.mjs');const {sprite,drawBoard}=await import('./app/render/board.mjs');const store=new ImageStore();await store.load();const c=document.createElement('canvas');c.width=c.height=40;const ctx=c.getContext('2d');sprite(ctx,store,'A',0,0,40,{marks:false});const first=[...ctx.getImageData(20,20,1,1).data];store.stock.delete('A');ctx.clearRect(0,0,40,40);sprite(ctx,store,'A',0,0,40,{marks:false});const fallback=[...ctx.getImageData(20,20,1,1).data];return {first,fallback,edge:[...ctx.getImageData(0,0,1,1).data]};}""")
        assert result["first"][3]>0 and result["fallback"][3]==255 and result["edge"][3]==0,result
        assert not errors,errors
        browser.close()
    print(json.dumps({"stage":"02-E","render":"PASS","stock":data,"dimensions":dimensions,"pixels":result,"errors":errors}))
if __name__=="__main__":run()
