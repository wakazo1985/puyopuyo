"""H acceptance: reuse 01 boundary fixtures, actual browser decoder and injected commit UI.
No real IndexedDB success is claimed here; that is 02-I.
"""
import json, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine

ROOT=Path(__file__).resolve().parents[2]
BASE="http://127.0.0.1:8000/puyopuyo/"
def run():
    with tempfile.TemporaryDirectory() as td, sync_playwright() as p:
        folder=Path(td)
        generated=json.loads(subprocess.check_output([sys.executable,str(ROOT/"docs/01/test_data/boundary_fixture_probe.py"),td],text=True))
        browser=selected_engine(p).launch()
        page=browser.new_page(viewport={"width":1280,"height":720})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.route("**/__h_fixture/*",lambda route:route.fulfill(path=str(folder/route.request.url.rsplit("/",1)[-1])))
        page.goto(BASE)
        boundary=page.evaluate("""async cases=>{
          const {validateFile}=await import('./app/assets/validate.mjs');
          const {checkAssignments}=await import('./app/assets/draft.mjs');
          const results=[],records=new Map();
          for(const row of cases){
            const id=row.file.endsWith('.png')?'puyo.color.1':row.file.startsWith('bgm')?'bgm.title':'chain.1';
            const b=await (await fetch('__h_fixture/'+row.file)).blob();
            const f=new File([b],row.file);
            const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',await f.arrayBuffer())),n=>n.toString(16).padStart(2,'0')).join('');
            if(hash!==row.sha256)throw Error('fixture digest '+row.file);
            let result=null,reason='';try{result=await validateFile(f,id);}catch(e){reason=e.message;}
            if(Boolean(result)!==row.expectedAccept)throw Error('boundary '+row.file+' '+reason);
            if(result)records.set(row.file,result);
            results.push({file:row.file,bytes:f.size,hash,accepted:!!result,reason});
          }
          const exact=new Map([...['bgm.title','bgm.play','bgm.result'].map(id=>[id,records.get('bgm-16m.wav')]),...Array.from({length:8},(_,i)=>['chain.'+(i+1),records.get('se-2m.wav')])]);
          if(checkAssignments([],exact).bytes!==64*1048576)throw Error('aggregate exact');
          let rejected=false;try{checkAssignments([['chain.9',records.get('se-5s.wav')]],exact);}catch{rejected=true;}
          if(!rejected)throw Error('aggregate overflow');
          if(checkAssignments([['chain.1',records.get('se-5s.wav')]],exact).bytes!==64*1048576-2*1048576+records.get('se-5s.wav').bytes)throw Error('replace capacity');
          return {results,aggregate:['exact','overflow','replace old size']};
        }""",generated["results"])
        assert len(boundary["results"])==12
        # Real screens, real renderer and audio managers; only the persistence service is injected.
        # Strip only the product main boot module from the test document; test hooks are not shipped.
        source=(ROOT/"stage/puyopuyo/index.html").read_text()
        import re
        source,n=re.subn(r'<script[^>]*\bsrc=["\'][^"\']*app/main\.mjs["\'][^>]*>\s*</script>','',source)
        assert n==1,source
        page.route("**/__h_acceptance.html",lambda route:route.fulfill(status=200,content_type="text/html",body=source))
        page.goto(BASE+"__h_acceptance.html")
        page.evaluate("""async()=>{
          const {runtime,bindKeyboard}=await import('./app/input/keyboard.mjs');
          const {mountScreens}=await import('./app/ui/screens.mjs');
          const {AudioManager}=await import('./app/audio/manager.mjs');
          const {bindActivation}=await import('./app/audio/activation.mjs');
          window.hAudio=new AudioManager({enableBGM:true});await hAudio.load();
          bindActivation(hAudio);
          window.hCommit={allow:false,requests:[]};
          const rt=runtime({seedSource:()=>1,onSE:e=>hAudio.event(e),onChange:s=>window.hUI?.sync(s)});
          window.hUI=mountScreens(document.querySelector('#screens'),rt,{audio:hAudio,assetCommit:async(entries,meta)=>{
            hCommit.requests.push({ids:entries.map(x=>x[0]),bytes:meta.bytes});return {committed:hCommit.allow};}});
          window.hRT=rt;bindKeyboard(rt,document.querySelector('#game-input'));
          const frame=t=>{rt.frame(Math.round(t*1000));requestAnimationFrame(frame);};requestAnimationFrame(frame);
        }""")
        def click(a):page.locator(".screen:visible button[data-action="+a+"]").click()
        def screen(s):page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
        def editor(a):return page.locator(".screen:visible [data-editor="+a+"]")
        def choose(id):page.locator(".screen:visible [data-slot='"+id+"']").click()
        def file(name,data):page.locator(".screen:visible [data-file]").set_input_files({"name":name,"mimeType":"application/octet-stream","buffer":data})
        def ready(name):page.wait_for_function("(s)=>document.querySelector('.screen:not([hidden]) [data-meta]').textContent.includes(s)",arg=name)
        def apply():editor("apply").click()
        def message(s):page.wait_for_function("(s)=>document.querySelector('.screen:not([hidden]) [data-message]').textContent.includes(s)",arg=s)
        checks=[]
        click("settings");click("images")
        slots=page.locator(".screen:visible [data-slot]").evaluate_all("els=>els.map(e=>e.dataset.slot)")
        visited=[]
        for id in slots:
            choose(id);screen("EDIT_IMAGE");visited.append(id);editor("cancel").click();screen("IMAGES")
        choose("puyo.color.1")
        png=page.request.get(BASE+"assets/puyo/B.png").body()
        file("green.png",png);ready("green.png")
        apply();message("保存未完了")
        assert page.evaluate("()=>hUI.assets.draft.current.size===0&&hUI.images.custom.size===0&&hUI.assets.runtime.resources.size===0")
        page.locator("#modal [data-no]").click()
        page.wait_for_function("document.activeElement===document.querySelector('#screen-EDIT_IMAGE [data-editor=apply]')")
        checks.append("real UI abort preserves all active resources and focus")
        page.evaluate("hCommit.allow=true")
        apply();screen("IMAGES")
        assert page.evaluate("()=>hUI.assets.draft.current.size===1&&hUI.images.custom.size===1&&hUI.images.custom.has('A')&&!hUI.images.custom.has('B')&&hUI.assets.runtime.resources.has('puyo.color.1')")
        checks.append("committed image applies to one color")
        choose("puyo.color.1");editor("reset").click();page.locator("#modal [data-no]").click();screen("EDIT_IMAGE")
        assert page.evaluate("()=>hUI.images.custom.has('A')")
        editor("reset").click();page.locator("#modal [data-yes]").click();screen("IMAGES")
        assert page.evaluate("()=>!hUI.images.custom.has('A')&&!hUI.assets.runtime.resources.has('puyo.color.1')")
        checks.append("confirmed reset and cancel")
        click("back");click("audio")
        for menu,group,edit in [("chain","CHAIN","EDIT_CHAIN"),("normal","NORMAL","EDIT_NORMAL"),("bgm","BGM","EDIT_BGM")]:
            click(menu);screen(group)
            ids=page.locator(".screen:visible [data-slot]").evaluate_all("els=>els.map(e=>e.dataset.slot)")
            for id in ids:
                choose(id);screen(edit);visited.append(id);editor("cancel").click();screen(group)
            click("back")
        assert len(visited)==38 and len(set(visited))==38
        checks.append("38 actual individual screens")
        click("chain");choose("chain.2")
        wav=page.request.get(BASE+"assets/audio/se/chain-01.wav").body()
        file("tone.wav",wav);ready("tone.wav");apply();screen("CHAIN")
        assert page.evaluate("()=>hAudio.custom.size===1&&hAudio.custom.has('chain.2')&&hAudio.modes.get('chain.2')==='custom'&&!hAudio.modes.has('chain.1')")
        checks.append("committed SE changes only chain.2")
        choose("chain.2")
        # The actual form consumes selection keys, not game operations.
        mode=page.locator(".screen:visible [data-mode]");mode.focus()
        page.keyboard.press("ArrowDown")
        assert page.evaluate("()=>hRT.session.state==='TITLE'&&document.activeElement.matches('[data-mode]')")
        checks.append("TC-C05 actual settings form keyboard isolation")
        editor("cancel").click();screen("CHAIN");click("back");click("bgm");choose("bgm.play")
        ogg=page.request.get(BASE+"assets/audio/bgm/menu.ogg").body()
        file("play.ogg",ogg);ready("play.ogg");apply();screen("BGM")
        assert page.evaluate("()=>hAudio.music.settings.get('bgm.play').mode==='custom'&&!hAudio.music.settings.has('bgm.title')&&!hAudio.music.settings.has('bgm.result')")
        checks.append("committed BGM only selected slot")
        assert not errors,errors
        print(json.dumps({"stage":"02-H","acceptance":{"boundary":boundary,"visited":visited,"checks":checks,"commitRequests":page.evaluate("hCommit.requests")},"errors":errors},ensure_ascii=False))
        browser.close()
if __name__=="__main__":run()
