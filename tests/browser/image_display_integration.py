"""02-J: real persisted color image and display settings through actual game state/render path."""
import io,json
from PIL import Image
from playwright.sync_api import sync_playwright
from browser_backend import normal_storage_browser
from gamepad import BASE

INIT="""(()=>{
 Object.defineProperty(crypto,'getRandomValues',{value:a=>{a.fill(214);return a;}});
 window.renderFacts={fixed:false,falling:false,ghost:false,next:false,erase:false,eraseFaded:false,otherStock:false,marker:false};
 const draw=CanvasRenderingContext2D.prototype.drawImage,fill=CanvasRenderingContext2D.prototype.fill;
 CanvasRenderingContext2D.prototype.drawImage=function(image,...args){
  const state=document.querySelector('#game-input')?.dataset.state, id=this.canvas.id, phase=window.renderFacts;
  if(id==='board'||id==='next-canvas'){
   const custom=image.naturalWidth===32&&image.naturalHeight===32;
   if(custom&&id==='next-canvas')phase.next=true;
   if(custom&&id==='board'&&state==='FALLING'){
    if(this.globalAlpha<.9)phase.ghost=true;
    else if(this.getTransform().f>this.canvas.height*.75&&Number(document.querySelector('#game-input').dataset.pose.split(',')[1])<4)phase.fixed=true;
    else phase.falling=true;
   }
   if(custom&&id==='board'&&state==='ERASE'){phase.erase=true;if(this.globalAlpha!==1)phase.eraseFaded=true;}
   if(!custom&&String(image.src).includes('/assets/puyo/B.png'))phase.otherStock=true;
  }
  return draw.apply(this,[image,...args]);
 };
 CanvasRenderingContext2D.prototype.fill=function(...args){
  if(['board','next-canvas'].includes(this.canvas.id)&&String(this.fillStyle).toLowerCase()==='#18202e')window.renderFacts.marker=true;
  return fill.apply(this,args);
 };
})()"""
def run():
    with sync_playwright() as p:
        b=normal_storage_browser(p);page=b.new_page(viewport={"width":1280,"height":900})
        errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
        page.add_init_script(INIT);page.clock.install();page.goto(BASE)
        page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        def screen(s):page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
        def click(a):page.locator(".screen:visible [data-action="+a+"]").click()
        click("help");screen("HELP")
        assert "画像・音声の差し替え" in page.locator("#screen-HELP").inner_text()
        assert "決定" in page.locator("#screen-HELP [data-menu-keys]").inner_text()
        click("back");click("settings");click("display")
        page.locator('[data-setting=symbols]').check()
        page.locator('[data-setting=reducedMotion]').select_option("on");click("apply")
        page.wait_for_function("!document.querySelector('#screens').dataset.saving")
        click("back");click("audio");click("volume")
        page.locator('[data-setting=mute]').check();click("apply")
        page.wait_for_function("!document.querySelector('#screens').dataset.saving")
        click("back");click("back");click("images")
        page.locator('[data-slot="puyo.color.1"]').click();screen("EDIT_IMAGE")
        f=io.BytesIO();Image.new("RGBA",(32,32),(255,0,255,255)).save(f,format="PNG")
        page.locator(".screen:visible [data-file]").set_input_files({"name":"test-magenta.png","mimeType":"image/png","buffer":f.getvalue()})
        page.wait_for_function("document.querySelector('#screen-EDIT_IMAGE [data-meta]').textContent.includes('test-magenta.png')")
        page.locator(".screen:visible [data-editor=apply]").click();screen("IMAGES")
        page.reload();page.locator('#storage-notice[data-ready=true]').wait_for(state='attached');screen("TITLE")
        rows=page.evaluate("""async()=>{const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();const rows=await s.rows();s.close();return {settings:rows.get('settings'),custom:[...rows].filter(([k,v])=>String(k).startsWith('asset:')&&v.mode==='custom').map(([k,v])=>[k,v.displayName,v.bytes])};}""")
        assert rows["settings"]["symbols"] and rows["settings"]["reducedMotion"]=="on" and rows["settings"]["mute"]
        assert len(rows["custom"])==1 and rows["custom"][0][1]=="test-magenta.png",rows
        click("start");screen("READY");page.clock.run_for(1100);screen("PLAY")
        assert page.locator("#next").text_content()=="AA",page.locator("#next").text_content()
        # Seed 214 gives AA, AA, then DB. Drop the first two pairs in the
        # same column so the actual board reaches the four-connected erase.
        for _ in range(200):
            page.keyboard.down("ArrowDown");page.clock.run_for(100);page.keyboard.up("ArrowDown");page.clock.run_for(34)
            facts=page.evaluate("window.renderFacts")
            if facts["erase"] and facts["otherStock"]:break
        facts=page.evaluate("window.renderFacts")
        assert facts["falling"] and facts["fixed"] and facts["ghost"] and facts["next"] and facts["erase"] and facts["otherStock"] and facts["marker"] and not facts["eraseFaded"],facts
        assert int(page.locator("#score").inner_text())>=40
        assert page.locator("#audio-notice").inner_text()==''
        assert not errors,errors
        print(json.dumps({"stage":"02-J","imageDisplayIntegration":{"verified":facts,"settings":{"symbols":True,"reducedMotion":"on","mute":True},"custom":rows["custom"],"score":int(page.locator("#score").inner_text()),"seed":214,"errors":errors}},ensure_ascii=False))
        b.close()
if __name__=="__main__":run()
