"""Real persistent Chromium profile, all 38 UI assignments and native DB migration/repair.
No persistence mocks. A fresh process reopens the same profile.
"""
import json, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
BASE="http://127.0.0.1:8000/puyopuyo/"
def run():
    with tempfile.TemporaryDirectory() as td, sync_playwright() as p:
        ctx=selected_engine(p).launch_persistent_context(str(Path(td)/"profile"),headless=True,viewport={"width":1280,"height":900})
        page=ctx.pages[0]
        errors=[]
        network={"http":0,"external":[],"writeRequests":[],"webSockets":[]}
        def request(r):
            if r.url.startswith(("http://","https://")):
                network["http"]+=1
                if not r.url.startswith("http://127.0.0.1:8000/"):network["external"].append(r.url)
                if r.method not in ("GET","HEAD"):network["writeRequests"].append((r.method,r.url))
        ctx.on("request",request)
        page.on("websocket",lambda ws:network["webSockets"].append(ws.url))
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto(BASE)
        page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        slots=page.evaluate("""async()=>{
          const {COLORS}=await import('./app/assets/resolve.mjs');
          const {SE}=await import('./app/audio/se.mjs');
          const {BGM}=await import('./app/audio/bgm.mjs');
          return {...Object.fromEntries(Object.values(COLORS).map(x=>[x.id,x.path])),...SE,...Object.fromEntries(Object.entries(BGM).map(([k,v])=>[k,v[0]]))};
        }""")
        assert len(slots)==38
        def click(a):page.locator(".screen:visible button[data-action="+a+"]").click()
        def screen(s):page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=s)
        click("settings")
        for group,prefix in [("IMAGES","puyo.color."),("CHAIN","chain."),("NORMAL","se."),("BGM","bgm.")]:
            if group=="CHAIN":click("audio")
            click(group.lower());screen(group);click("batch")
            ids=[id for id in slots if id.startswith(prefix)]
            payload=[{"name":id+Path(slots[id]).suffix,"mimeType":"application/octet-stream","buffer":page.request.get(BASE+slots[id]).body()} for id in ids]
            page.locator(".screen:visible [data-file]").set_input_files(payload)
            rows=page.locator(".screen:visible [data-rows] select")
            assert rows.count()==len(ids)
            for i,id in enumerate(ids):rows.nth(i).select_option(id)
            page.locator(".screen:visible [data-editor=validate]").click()
            page.wait_for_function("document.querySelector('.screen:not([hidden]) [data-message]').textContent.includes('全候補')")
            page.locator(".screen:visible [data-editor=apply]").click();screen(group)
            for item in payload:assert item["name"] in page.locator('[data-slot-row="'+item["name"].rsplit(".",1)[0]+'"]').inner_text()
            click("back")
        def snapshot():
            return page.evaluate("""async()=>{
              const {Storage}=await import('./app/storage/store.mjs');const db=new Storage();const rows=await db.rows();const out={};
              for(const [key,r] of rows){if(!String(key).startsWith('asset:'))continue;if(r.mode!=='custom')continue;
                const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',await r.blob.arrayBuffer())),n=>n.toString(16).padStart(2,'0')).join('');
                out[key]={hash,bytes:r.blob.size,name:r.displayName,mode:r.mode};
                if(Object.values(r).some(v=>typeof v==='string'&&v.startsWith('blob:')))throw Error('persisted URL');
              }db.close();return {assets:out,meta:rows.get('meta')};
            }""")
        before=snapshot()
        assert len(before["assets"])==38 and before["meta"]["totalBytes"]==sum(r["bytes"] for r in before["assets"].values())
        ctx.close()
        ctx=selected_engine(p).launch_persistent_context(str(Path(td)/"profile"),headless=True,viewport={"width":1280,"height":900})
        ctx.on("request",request)
        page=ctx.pages[0];page.on("pageerror",lambda e:errors.append(str(e)));page.on("websocket",lambda ws:network["webSockets"].append(ws.url));page.goto(BASE)
        page.locator('#storage-notice[data-ready=true]').wait_for(state='attached')
        after=snapshot();assert after==before,(before,after)
        for key,r in after["assets"].items():assert r["name"] in page.locator('[data-slot-row="'+key[6:]+'"]').text_content()
        click("settings");click("images")
        # Malformed or oversized candidates must never replace the real saved
        # record; compare all existing Blob hashes and the unchanged revision.
        rejected=[]
        def reject(slot,group,payload,pattern):
            page.locator('[data-slot="'+slot+'"]').click()
            page.locator(".screen:visible [data-file]").set_input_files(payload)
            page.wait_for_function("(pattern)=>new RegExp(pattern).test(document.querySelector('.screen:not([hidden]) [data-message]')?.textContent||'')",arg=pattern)
            assert page.locator(".screen:visible [data-editor=apply]").is_disabled()
            assert snapshot()==before
            page.locator("#modal [data-no]").click()
            page.wait_for_function("document.activeElement===document.querySelector('.screen:not([hidden]) [data-file]')")
            page.locator(".screen:visible [data-editor=cancel]").click();screen(group)
            rejected.append(payload["name"])
        reject("puyo.color.1","IMAGES",{"name":"broken.png","mimeType":"image/png","buffer":b"broken png"},"PNG形式")
        reject("puyo.color.1","IMAGES",{"name":"oversized.png","mimeType":"image/png","buffer":bytes(2*1024*1024+1)},"容量超過")
        click("back");click("audio");click("chain");screen("CHAIN")
        reject("chain.2","CHAIN",{"name":"broken.mp3","mimeType":"audio/mpeg","buffer":b"broken mp3"},"MP3")
        reject("chain.2","CHAIN",{"name":"oversized.wav","mimeType":"audio/wav","buffer":bytes(2*1024*1024+1)},"容量超過")
        click("back");click("back");click("images")
        page.locator('[data-slot="puyo.color.1"]').click()
        page.locator(".screen:visible [data-editor=reset]").click();page.locator("#modal [data-yes]").click();screen("IMAGES")
        reset=snapshot();assert len(reset["assets"])==37 and "asset:puyo.color.1" not in reset["assets"]
        assert all(reset["assets"][k]==v for k,v in before["assets"].items() if k!="asset:puyo.color.1")
        # Each slot must also work individually, not just in the four batch editors.
        # Compare actual DB state before/after cancellation, replacement and reset.
        click("back")
        individual={"cancel":0,"replace":0,"reset":0}
        current=snapshot()
        for group,prefix in [("IMAGES","puyo.color."),("CHAIN","chain."),("NORMAL","se."),("BGM","bgm.")]:
            if group=="CHAIN":click("audio")
            click(group.lower());screen(group)
            for slot,path in slots.items():
                if not slot.startswith(prefix):continue
                body=page.request.get(BASE+path).body()
                name="individual-"+slot+Path(path).suffix
                payload={"name":name,"mimeType":"application/octet-stream","buffer":body}
                def select():
                    page.locator('[data-slot="'+slot+'"]').click()
                    page.locator(".screen:visible [data-file]").set_input_files(payload)
                    page.wait_for_function("(name)=>document.querySelector('.screen:not([hidden]) [data-meta]')?.textContent.includes(name)",arg=name)
                select()
                page.locator(".screen:visible [data-editor=cancel]").click();screen(group)
                assert snapshot()==current,("cancel changed DB",slot)
                individual["cancel"]+=1
                select()
                page.locator(".screen:visible [data-editor=apply]").click();screen(group)
                changed=snapshot();key="asset:"+slot
                assert changed["assets"][key]["name"]==name and changed["assets"][key]["hash"]==before["assets"][key]["hash"]
                assert changed["meta"]["revision"]==current["meta"]["revision"]+1
                assert {k:v for k,v in changed["assets"].items() if k!=key}=={k:v for k,v in current["assets"].items() if k!=key}
                individual["replace"]+=1
                page.locator('[data-slot="'+slot+'"]').click()
                page.locator(".screen:visible [data-editor=reset]").click();page.locator("#modal [data-yes]").click();screen(group)
                current=snapshot()
                assert key not in current["assets"] and current["assets"]=={k:v for k,v in changed["assets"].items() if k!=key}
                assert current["meta"]["totalBytes"]==sum(v["bytes"] for v in current["assets"].values())
                individual["reset"]+=1
            click("back")
        assert individual=={"cancel":38,"replace":38,"reset":38} and not current["assets"]
        special=page.evaluate("""async()=>{
          const {Storage}=await import('./app/storage/store.mjs');
          const {defaultSettings,assetKey}=await import('./app/storage/schema.mjs');
          const {validateFile}=await import('./app/assets/validate.mjs');
          const checks=[],check=(ok,name)=>{if(!ok)throw Error(name);checks.push(name);};
          const s=new Storage({name:'migration-acceptance'});await s.load();
          const blob=await (await fetch('assets/puyo/A.png')).blob(),r=await validateFile(new File([blob],'old.png'),'puyo.color.1');
          await s.transact((rows,store)=>{store.put({schema:0,revision:'broken',totalBytes:123},'meta');store.put({master:39},'settings');store.put({score:500},'record');const {version,...old}=r;store.put(old,assetKey('puyo.color.1'));store.put({keep:true},'unknown-key');});
          const migrated=await s.load(),migratedRows=await s.rows();
          check(migrated.settings.master===39&&migrated.settings.bgm===70&&migrated.record.score===500&&migrated.assets.get('puyo.color.1').blob.size===r.bytes,'known v0 migration preserves valid fields');
          check(migratedRows.get('settings').version===1&&migratedRows.get('record').version===1&&migratedRows.get(assetKey('puyo.color.1')).version===1&&migratedRows.get('meta').totalBytes===r.bytes&&migratedRows.get('unknown-key').keep,'atomic migration and corrupt ledger repair');
          await s.transact((rows,store)=>{store.put({...r,blob:new Blob(['bad'],{type:'image/png'}),bytes:3},assetKey('puyo.color.2'));});
          const corrupt=await s.load();check(corrupt.assets.has('puyo.color.1')&&!corrupt.assets.has('puyo.color.2')&&(await s.rows()).get(assetKey('puyo.color.2')).blob.size===3,'corrupt asset fallback preserves healthy and original bytes');
          await s.transact((rows,store)=>{store.put({...defaultSettings(),version:9},'settings');});
          const future=await s.load();let denied=false;try{await s.commit({settings:defaultSettings()});}catch(e){denied=e.code==='future';}
          check(future.future&&denied&&(await s.rows()).get('settings').version===9,'future version blocks overwrite');
          let cancel=false;try{await s.resetUnknown(false);}catch{cancel=true;}check(cancel&&(await s.rows()).has('unknown-key'),'unknown version reset requires explicit confirmation');
          const fresh=await s.resetUnknown(true);check(!fresh.future&&fresh.assets.size===0&&fresh.record.score===0,'confirmed reset only test database');
          s.close();return checks;
        }""")
        assert network["http"]>0 and not network["external"] and not network["writeRequests"] and not network["webSockets"],network
        assert not errors,errors
        print(json.dumps({"stage":"02-I","acceptance":{"all38":len(before["assets"]),"restartHashesMatch":before==after,"bytes":before["meta"]["totalBytes"],"individualResetPreserved":len(reset["assets"]),"individualUI":individual,"rejectedWithOldData":rejected,"network":network,"checks":special},"errors":errors},ensure_ascii=False))
        ctx.close()
if __name__=="__main__":run()
