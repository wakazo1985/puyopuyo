"""02-J: actual Chromium product UI with injected Gamepad API snapshots.
No physical controller claim. Real settings DB and actual game input/render path.
"""
import json
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
BASE="http://127.0.0.1:8000/puyopuyo/"
INIT="""(()=>{
 const pad=(index)=>({index,id:'Test standard controller',mapping:'standard',connected:true,buttons:Array.from({length:16},()=>({value:0,pressed:false})),axes:[0,0,0,0]});
 window.testPads=[pad(0),null,pad(2)];
 window.setPadButton=(index,button,value)=>{window.testPads[index].buttons[button]={value,pressed:value>=.5}};
 window.testPad=pad;
 Object.defineProperty(Navigator.prototype,'getGamepads',{configurable:true,value(){return window.testPads}});
})()"""
def run():
    with sync_playwright() as p:
        browser=selected_engine(p).launch()
        page=browser.new_page(viewport={"width":1280,"height":900})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.add_init_script(INIT)
        page.goto(BASE);page.bring_to_front()
        page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        def screen(s):page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
        def click(a):page.locator(".screen:visible [data-action="+a+"]").click()
        def choose(i):page.locator(".screen:visible [data-pad-index='"+str(i)+"']").click()
        def press(i,b,v=1):page.evaluate("([i,b,v])=>setPadButton(i,b,v)",[i,b,v])
        def tap(i,b):press(i,b);page.wait_for_timeout(80);press(i,b,0);page.wait_for_timeout(80)
        def controls():click("settings");click("controls");click("pad");screen("PAD_SELECT")
        controls()
        assert page.locator(".screen:visible [data-pad-index]").count()==2
        choose(0);screen("PAD_EDIT")
        assert page.locator(".screen:visible [data-action=padApply]").is_enabled()
        page.locator(".screen:visible [data-action=padCapture][data-ctx=game][data-key=cw][data-slot='0']").click();screen("PAD_CAPTURE")
        page.wait_for_function("document.querySelector('[data-pad-capture]').textContent.includes('1つ入力')")
        press(0,14)
        page.wait_for_function("document.querySelector('[data-pad-capture]').textContent.includes('重複')")
        assert page.locator("#screen-PAD_CAPTURE").is_visible()
        press(0,14,0)
        page.wait_for_function("(()=>{const s=document.querySelector('[data-pad-capture]').textContent;return s.includes('重複')&&s.includes('1つ入力')})()")
        # Reject simultaneous inputs before allowing another neutral retry.
        page.evaluate("()=>{setPadButton(0,3,1);setPadButton(0,4,1)}")
        page.wait_for_function("document.querySelector('[data-pad-capture]').textContent.includes('複数入力')")
        page.evaluate("()=>{setPadButton(0,3,0);setPadButton(0,4,0)}")
        page.wait_for_function("(()=>{const s=document.querySelector('[data-pad-capture]').textContent;return s.includes('複数入力')&&s.includes('1つ入力')})()")
        press(0,3);screen("PAD_EDIT");press(0,3,0)
        assert "ボタン 3" in page.locator(".screen:visible [data-action=padCapture][data-key=cw][data-slot='0']").inner_text()
        click("padApply")
        page.wait_for_function("document.querySelector('[data-pad-detail]').textContent==='保存しました。'")
        def profiles():
            return page.evaluate("""async()=>{
              const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();const p=(await s.rows()).get('settings').gamepad.profiles;s.close();return p;
            }""")
        saved=profiles()
        assert len(saved)==1 and saved[0]["game"]["cw"]==[{"kind":"button","index":3}]
        assert "index" not in saved[0]["signature"]
        page.reload();page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        assert profiles()==saved
        controls();choose(2);screen("PAD_EDIT")
        assert "ボタン 3" in page.locator(".screen:visible [data-action=padCapture][data-key=cw][data-slot='0']").inner_text()
        # Capture cancellation and keyboard reset preserve the committed controller profile.
        page.locator(".screen:visible [data-action=padCapture][data-ctx=game][data-key=cw][data-slot='0']").click();screen("PAD_CAPTURE")
        page.keyboard.press("Escape");screen("PAD_EDIT")
        assert profiles()==saved
        click("back");screen("PAD_SELECT");click("back");screen("CONTROLS")
        click("reset");page.locator("#modal [data-yes]").click()
        page.wait_for_function("!document.querySelector('#screens').dataset.saving&&!document.querySelector('#modal').open")
        assert profiles()==saved,"keyboard reset changed controller profile"
        click("back");screen("SETTINGS");click("back");screen("TITLE")
        page.wait_for_timeout(100)
        tap(2,13)
        page.wait_for_function("document.activeElement.dataset.action==='help'")
        tap(2,12)
        page.wait_for_function("document.activeElement.dataset.action==='start'")
        tap(2,13)
        page.wait_for_function("document.activeElement.dataset.action==='help'")
        tap(2,0);screen("HELP")
        assert "右回転 ボタン 3" in page.locator("#screen-HELP [data-pad-keys]").inner_text()
        tap(2,1);screen("TITLE")
        # Simulated API-denied audio activation, followed by a trusted keyboard recovery.
        # This is not a native OS/browser permission toggle.
        page.evaluate("""()=>{
          window.dispatchEvent(new Event('blur'));
          const c=Howler.ctx; if(!c)throw Error('no actual audio context');
          window.audioProbe={c,state:Object.getOwnPropertyDescriptor(c,'state'),resume:Object.getOwnPropertyDescriptor(c,'resume'),attempts:0};
          Object.defineProperty(c,'state',{configurable:true,value:'suspended'});
          Object.defineProperty(c,'resume',{configurable:true,value(){audioProbe.attempts++;return Promise.reject(new DOMException('test denial','NotAllowedError'));}});
        }""")
        page.wait_for_timeout(150)
        tap(2,0);screen("PLAY")
        page.wait_for_function("document.querySelector('#audio-notice').dataset.state==='LOCKED'&&audioProbe.attempts>0")
        assert "音声" in page.locator("#audio-notice").inner_text()
        page.evaluate("""()=>{const {c,state,resume}=audioProbe;for(const [key,d] of [['state',state],['resume',resume]]){if(d)Object.defineProperty(c,key,d);else delete c[key];}}""")
        page.keyboard.press("Shift")
        page.wait_for_function("document.querySelector('#audio-notice').dataset.state==='UNLOCKED'")
        screen("PLAY")
        def pose():return page.locator("#game-input").get_attribute("data-pose").split(",")
        start=pose()
        press(0,14);page.wait_for_timeout(120);press(0,14,0)
        assert pose()[0]==start[0],"unselected pad must not move piece"
        press(2,14)
        page.wait_for_function("(x)=>document.querySelector('#game-input').dataset.pose.split(',')[0]!==x",arg=start[0])
        press(2,14,0)
        x=pose()[0];tap(2,15)
        page.wait_for_function("(x)=>document.querySelector('#game-input').dataset.pose.split(',')[0]!==x",arg=x)
        r=pose()[2];tap(2,3)
        page.wait_for_function("(r)=>document.querySelector('#game-input').dataset.pose.split(',')[2]!==r",arg=r)
        r=pose()[2];tap(2,2)
        page.wait_for_function("(r)=>document.querySelector('#game-input').dataset.pose.split(',')[2]!==r",arg=r)
        y=int(pose()[1]);press(2,13)
        page.wait_for_function("(y)=>Number(document.querySelector('#game-input').dataset.pose.split(',')[1])>y",arg=y)
        press(2,13,0);tap(2,9);screen("PAUSE")
        click("resume");screen("PLAY")
        page.wait_for_timeout(100)
        press(2,13);page.evaluate("window.testPads[2]=null")
        screen("PAUSE")
        page.evaluate("window.testPads[2]=testPad(2);setPadButton(2,13,1)")
        page.wait_for_timeout(150);screen("PAUSE")
        click("pad");screen("PAD_PAUSE_SELECT")
        page.evaluate("()=>{window.testPads[1]=testPad(1);window.testPads[1].id='Unconfigured manual pad';window.testPads[1].mapping=''}")
        page.locator("#screen-PAD_PAUSE_SELECT [data-pad-index='1']").wait_for();choose(1)
        page.wait_for_function("document.querySelector('#dialog-title').textContent==='機器未設定'")
        page.locator("#modal [data-no]").click();screen("PAD_PAUSE_SELECT")
        page.evaluate("window.testPads[1]=null")
        choose(2);screen("PAD_PAUSE_NEUTRAL")
        page.wait_for_timeout(150);screen("PAD_PAUSE_NEUTRAL")
        press(2,13,0);screen("PAUSE")
        page.wait_for_timeout(150);screen("PAUSE")
        click("resume");screen("PLAY")
        # Begin from a fresh board to avoid wall/stack collisions in the movement assertion.
        page.wait_for_timeout(100);tap(2,9);screen("PAUSE")
        click("retry");page.locator("#modal [data-yes]").click();screen("PLAY")
        page.wait_for_timeout(100)
        # Cancel a held-input reselection; the new scope must fence that held button.
        tap(2,9);screen("PAUSE")
        click("pad");screen("PAD_PAUSE_SELECT");click("back");screen("PAUSE")
        press(2,14);click("pad");screen("PAD_PAUSE_SELECT");choose(2);screen("PAD_PAUSE_NEUTRAL")
        click("back");screen("PAUSE");click("resume");screen("PLAY")
        x=pose()[0];page.wait_for_timeout(250);assert pose()[0]==x,"held button leaked after cancel/resume"
        press(2,14,0);page.wait_for_timeout(100);tap(2,14)
        assert pose()[0]!=x,"released input did not re-arm"
        tap(2,9);screen("PAUSE");click("pad");screen("PAD_PAUSE_SELECT")
        press(2,13);choose(2);screen("PAD_PAUSE_NEUTRAL")
        page.evaluate("window.testPads[2]=null");screen("PAD_PAUSE_SELECT")
        page.wait_for_function("!document.querySelector('#screen-PAD_PAUSE_SELECT [data-pad-index=\\\"2\\\"]')")
        page.evaluate("window.testPads[2]=testPad(2)")
        page.locator("#screen-PAD_PAUSE_SELECT [data-pad-index='2']").wait_for()
        choose(2);screen("PAUSE")
        page.wait_for_timeout(100);screen("PAUSE")
        # READY is a different session state, not merely the PLAY screen.
        click("retry");page.locator("#modal [data-yes]").click();screen("READY")
        page.keyboard.press("Escape");screen("PAUSE")
        click("resume");screen("READY")
        page.evaluate("window.dispatchEvent(new Event('blur'))");screen("PAUSE")
        click("retry");page.locator("#modal [data-yes]").click();screen("READY")
        page.set_viewport_size({"width":320,"height":240});screen("PAUSE")
        click("resume");assert page.locator("#modal").is_visible()
        page.locator("#modal [data-no]").click()
        page.set_viewport_size({"width":1280,"height":900})
        click("retry");page.locator("#modal [data-yes]").click();screen("READY")
        page.evaluate("window.testPads[2]=null");screen("PAUSE")
        page.evaluate("window.testPads[2]=testPad(2)")
        page.wait_for_timeout(100);screen("PAUSE")
        click("pad");screen("PAD_PAUSE_SELECT");choose(2);screen("PAUSE")
        click("resume");screen("READY");screen("PLAY")
        assert not errors,errors
        print(json.dumps({"stage":"02-J","browserGamepad":{"snapshotInjection":True,"checks":["two physical indices (simulated)","duplicate rejected","profile native save","reload profile reuse","all four menu actions and synchronized help","capture canceled by Escape","keyboard reset leaves profile unchanged","unselected ignored","all six game actions","injected audio denial with continued play and trusted recovery","disconnect pause","held reconnect neutral","unconfigured pad in pause rejected","explicit resume","pause selection back","held neutral cancel and release re-arm","neutral disconnect and reselect","READY pause/blur/resize/disconnect and explicit READY resume"],"errors":errors}},ensure_ascii=False))
        browser.close()
if __name__=="__main__":run()
