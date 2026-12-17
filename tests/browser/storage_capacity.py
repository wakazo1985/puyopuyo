"""Real IndexedDB capacity, measured operations, native quota and blocked open.
All data belongs to temporary Chromium contexts, not a user's browser.
"""
import json, tempfile, subprocess, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]
BASE="http://127.0.0.1:8000/puyopuyo/"
ORIGIN="http://127.0.0.1:8000"
def run():
    with tempfile.TemporaryDirectory() as td, sync_playwright() as p:
        fixtures=Path(td)
        subprocess.run([sys.executable,str(ROOT/"docs/01/test_data/boundary_fixture_probe.py"),td],check=True,capture_output=True)
        browser=p.chromium.launch()
        context=browser.new_context()
        page=context.new_page()
        page.route("**/__capacity/*",lambda r:r.fulfill(path=str(fixtures/r.request.url.rsplit("/",1)[-1])))
        page.goto(BASE)
        page.locator('#storage-notice[data-ready=true]').wait_for(state="attached")
        result=page.evaluate("""async()=>{
          const {Storage}=await import('./app/storage/store.mjs');
          const {validateFile,MiB}=await import('./app/assets/validate.mjs');
          const {AssetDraft,standard}=await import('./app/assets/draft.mjs');
          const s=new Storage({name:'capacity-performance'});await s.load();
          const checks=[],samples={},check=(ok,n)=>{if(!ok)throw Error(n);checks.push(n);};
          const load=async name=>new File([await(await fetch('__capacity/'+name)).blob()],name);
          const png=await load('png-2m.png'),se=await load('se-2m.wav'),bgm=await load('bgm-180s.wav'),maxBgm=await load('bgm-16m.wav');
          const p95=a=>[...a].sort((x,y)=>x-y)[Math.ceil(.95*a.length)-1];
          const measure=async(name,f,limit)=>{const a=[];for(let i=0;i<10;i++){const t=performance.now();await f(i);a.push(performance.now()-t);}
            samples[name]={n:a.length,p95:p95(a),max:Math.max(...a),limit,values:a};
            check(p95(a)<=limit,name+' p95 '+limit+'ms');};
          let imageRecord,seRecord,bgmRecord;
          await measure('PNG 2MiB validate',async()=>{imageRecord=await validateFile(png,'puyo.color.1');},2000);
          await measure('SE 2MiB validate',async()=>{seRecord=await validateFile(se,'chain.1');},2000);
          await measure('BGM 180s validate',async()=>{await validateFile(bgm,'bgm.title');},5000);
          await measure('BGM 16MiB validate',async()=>{bgmRecord=await validateFile(maxBgm,'bgm.title');},5000);
          for(const [id,r] of [['puyo.color.1',imageRecord],['chain.1',seRecord],['bgm.title',bgmRecord]]){
            await measure('single save '+id,async i=>{const out=await s.commit({assets:[[id,{...r,displayName:r.displayName+'-'+i}]]});if(!out.committed)throw Error('not committed');},2000);
          }
          await s.resetAssets();
          const rows=[...['bgm.title','bgm.play','bgm.result'].map(id=>[id,bgmRecord]),...Array.from({length:8},(_,i)=>['chain.'+(i+1),seRecord])];
          await measure('64MiB atomic save',async i=>{const r=await s.commit({assets:rows.map(([id,v])=>[id,{...v,displayName:id+'-'+i}])});if(!r.committed||r.meta.totalBytes!==64*MiB)throw Error('64MiB commit');},10000);
          await measure('64MiB restore',async()=>{const reader=new Storage({name:'capacity-performance'});try{const x=await reader.load();if(x.meta.totalBytes!==64*MiB||!rows.every(([id,r])=>x.assets.get(id)?.bytes===r.bytes))throw Error('64MiB restore');}finally{reader.close();}},10000);
          const before=await s.rows(),revision=before.get('meta').revision;
          let over=false;try{await s.commit({assets:[['chain.9',seRecord]]});}catch(e){over=e.code==='capacity';}
          const after=await s.rows();check(over&&after.get('meta').revision===revision&&!after.get('asset:chain.9')?.blob,'64MiB overflow native DB preserves old');
          check(rows.every(([id,v])=>after.get('asset:'+id)?.blob.size===v.bytes),'actual 11 Blobs at exact 64MiB');
          const small=await validateFile(new File([await(await fetch('assets/audio/se/chain-01.wav')).blob()],'small.wav'),'chain.1');
          const replaced=await s.commit({assets:[['chain.1',small]]});check(replaced.meta.totalBytes===64*MiB-seRecord.bytes+small.bytes,'replacement subtracts old actual size');
          const reopened=new Storage({name:'capacity-performance'});const restored=await reopened.load();check(restored.meta.totalBytes===replaced.meta.totalBytes&&restored.assets.get('chain.1').bytes===small.bytes,'actual large DB reopen');
          await s.resetAssets();check((await s.rows()).get('meta').totalBytes===0,'all asset reset releases ledger');s.close();reopened.close();
          return {samples,checks};
        }""")
        print(json.dumps({"stage":"02-I","capacity":result},ensure_ascii=False),flush=True)
        context.close()
        # Chromium quota override is browser-enforced, not a mocked IDB failure.
        context=browser.new_context()
        page=context.new_page()
        page.route("**/__capacity/*",lambda r:r.fulfill(path=str(fixtures/r.request.url.rsplit("/",1)[-1])))
        # Set quota before the first IndexedDB connection: Chromium caches available
        # bucket space for up to 30 seconds after a successful write.
        page.goto(BASE+"assets/puyo/A.png")
        cdp=context.new_cdp_session(page)
        cdp.send("Storage.overrideQuotaForOrigin",{"origin":ORIGIN,"quotaSize":1048576})
        quota_info=cdp.send("Storage.getUsageAndQuota",{"origin":ORIGIN})
        assert quota_info["overrideActive"] and quota_info["quota"]==1048576,quota_info
        page.goto(BASE)
        page.locator('#storage-notice[data-ready=true]').wait_for(state="attached")
        page.evaluate("""async()=>{
          const {Storage}=await import('./app/storage/store.mjs');
          const {validateFile}=await import('./app/assets/validate.mjs');
          const {defaultSettings}=await import('./app/storage/schema.mjs');
          window.quotaStore=new Storage({name:'quota-native'});await quotaStore.load();
          const b=await(await fetch('assets/puyo/A.png')).blob();
          const r=await validateFile(new File([b],'original.png'),'puyo.color.1');await quotaStore.commit({assets:[['puyo.color.1',r]],settings:{...defaultSettings(),master:39}});
          window.quotaBefore=await quotaStore.rows();
          window.quotaCandidate=await validateFile(new File([await(await fetch('__capacity/bgm-16m.wav')).blob()],'large.wav'),'bgm.title');
        }""")
        quota=page.evaluate("""async()=>{
          const {defaultSettings}=await import('./app/storage/schema.mjs');
          let rejected=null;try{await quotaStore.commit({assets:[['bgm.title',quotaCandidate]],settings:{...defaultSettings(),master:12}});}catch(e){rejected={name:e.name,message:e.message};}
          const rows=await quotaStore.rows();
          if(rejected?.name!=='QuotaExceededError'||!rejected.message.includes('保存容量が不足'))throw Error('expected native QuotaExceededError and user message: '+JSON.stringify(rejected));
          if(rows.get('meta').revision!==quotaBefore.get('meta').revision||rows.has('asset:bgm.title')||rows.get('settings').master!==39||rows.get('asset:puyo.color.1').blob.size!==quotaBefore.get('asset:puyo.color.1').blob.size)throw Error('quota rollback');
          return {rejected,oldDataPreserved:true};
        }""")
        print(json.dumps({"stage":"02-I","nativeQuota":quota,"quotaConfiguration":quota_info},ensure_ascii=False),flush=True)
        # The same browser-enforced quota must surface a useful error in the
        # actual editor and preserve the candidate and all existing product data.
        def qclick(a):page.locator(".screen:visible [data-action="+a+"]").click()
        def qscreen(name):page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=name)
        def product_rows():
            return page.evaluate("""async()=>{
              const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();
              const rows=await s.rows(),assets={};
              for(const [k,v] of rows)if(String(k).startsWith('asset:')&&v.mode==='custom'){
                const a=await crypto.subtle.digest('SHA-256',await v.blob.arrayBuffer());
                assets[k]={name:v.displayName,bytes:v.blob.size,hash:Array.from(new Uint8Array(a)).join(',')};
              }s.close();return {assets,meta:rows.get('meta'),settings:rows.get('settings')??null};
            }""")
        qclick("settings");qclick("images")
        page.locator('[data-slot="puyo.color.1"]').click()
        data=page.request.get(BASE+"assets/puyo/A.png").body()
        page.locator(".screen:visible [data-file]").set_input_files({"name":"old.png","mimeType":"image/png","buffer":data})
        page.wait_for_function("document.querySelector('.screen:not([hidden]) [data-meta]')?.textContent.includes('old.png')")
        page.locator(".screen:visible [data-editor=apply]").click();qscreen("IMAGES")
        product_before=product_rows()
        qclick("back");qclick("audio");qclick("bgm")
        page.locator('[data-slot="bgm.title"]').click()
        page.locator(".screen:visible [data-file]").set_input_files(str(fixtures/"bgm-16m.wav"))
        page.wait_for_function("document.querySelector('.screen:not([hidden]) [data-meta]')?.textContent.includes('bgm-16m.wav')")
        page.locator(".screen:visible [data-editor=apply]").click()
        page.wait_for_function("document.querySelector('.screen:not([hidden]) [data-message]')?.textContent.includes('保存容量が不足')")
        assert product_rows()==product_before
        assert page.locator(".screen:visible [data-editor=apply]").is_enabled()
        assert "bgm-16m.wav" in page.locator(".screen:visible [data-meta]").inner_text()
        page.locator("#modal [data-no]").click()
        page.wait_for_function("document.activeElement===document.querySelector('.screen:not([hidden]) [data-editor=apply]')")
        cdp.send("Storage.overrideQuotaForOrigin",{"origin":ORIGIN})
        page.locator(".screen:visible [data-editor=apply]").click();qscreen("BGM")
        product_after=product_rows()
        assert product_after["assets"]["asset:puyo.color.1"]==product_before["assets"]["asset:puyo.color.1"]
        assert product_after["assets"]["asset:bgm.title"]["bytes"]==16*1024*1024
        assert product_after["meta"]["revision"]==product_before["meta"]["revision"]+1
        print(json.dumps({"stage":"02-I","nativeQuotaUI":{"message":True,"oldDataPreserved":True,"candidatePreserved":True,"focusRestored":True,"retryCommitted":True}},ensure_ascii=False),flush=True)
        blocked=page.evaluate("""async()=>{
          const {Storage}=await import('./app/storage/store.mjs');
          const name='blocked-native',warnings=[];
          const held=await new Promise((resolve,reject)=>{const r=indexedDB.open(name,1);r.onupgradeneeded=()=>r.result.createObjectStore('records');r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error);});
          const deletion=indexedDB.deleteDatabase(name);
          const blockedEvent=new Promise((resolve,reject)=>{deletion.onblocked=resolve;deletion.onerror=()=>reject(deletion.error);});
          await blockedEvent;
          const s=new Storage({name,timeout:150,onWarning:m=>warnings.push(m)});
          let failure;try{await s.load();}catch(e){failure=e.code;}
          if(failure!=='timeout'||s.available)throw Error('blocked open timeout');
          const complete=new Promise((resolve,reject)=>{deletion.onsuccess=resolve;deletion.onerror=()=>reject(deletion.error);});
          held.close();await complete;
          // The old open request may subsequently complete; it must not become active.
          await new Promise(r=>setTimeout(r,300));
          if(s.available||s.db)throw Error('stale open revived');
          const snapshot=await s.load();if(!s.available||snapshot.meta.totalBytes!==0)throw Error('explicit retry failed');
          s.close();return {failure,warnings,retry:true};
        }""")
        context.close()
        print(json.dumps({"stage":"02-I","blocked":blocked},ensure_ascii=False),flush=True)
        # Measure actual settings screens rather than just the validation/storage API.
        # Wall time includes the file selection, decoded preview and UI transition.
        context=browser.new_context(viewport={"width":1280,"height":900})
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto(BASE)
        page.locator('#storage-notice[data-ready=true]').wait_for(state="attached")
        ui={}
        def click(a):page.locator(".screen:visible [data-action="+a+"]").click()
        def screen(name):page.wait_for_function("(s)=>document.querySelector('#screens').dataset.screen===s",arg=name)
        def ms(start):return (time.perf_counter()-start)*1000
        for group,slot,fixture,limit in [
          ("IMAGES","puyo.color.1","png-2m.png",2000),
          ("CHAIN","chain.1","se-2m.wav",2000),
          ("BGM","bgm.title","bgm-180s.wav",5000),
          ("BGM","bgm.title","bgm-16m.wav",5000)
        ]:
            preview,save,restore=[],[],[]
            for i in range(10):
                click("settings")
                if group!="IMAGES":click("audio")
                click(group.lower());screen(group)
                page.locator('[data-slot="'+slot+'"]').click()
                name=fixture
                t=time.perf_counter()
                page.locator(".screen:visible [data-file]").set_input_files(str(fixtures/fixture))
                page.wait_for_function("(name)=>document.querySelector('.screen:not([hidden]) [data-meta]')?.textContent.includes(name)",arg=name)
                page.locator(".screen:visible [data-editor=preview]").click()
                if group=="IMAGES":
                    page.wait_for_function("(()=>{const i=document.querySelector('.screen:not([hidden]) [data-image]');return i&&!i.hidden&&i.complete&&i.naturalWidth>0})()")
                else:
                    page.wait_for_function("(()=>{const m=document.querySelector('.screen:not([hidden]) [data-message]')?.textContent;return m==='試聴中'||m==='試聴終了'})()")
                preview.append(ms(t))
                t=time.perf_counter()
                page.locator(".screen:visible [data-editor=apply]").click();screen(group)
                save.append(ms(t))
                assert name in page.locator('[data-slot-row="'+slot+'"]').inner_text()
                t=time.perf_counter()
                page.reload();page.locator('#storage-notice[data-ready=true]').wait_for(state="attached");screen("TITLE")
                restore.append(ms(t))
                assert name in page.locator('[data-slot-row="'+slot+'"]').text_content()
            def summary(values,threshold):
                return {"n":len(values),"p95":sorted(values)[-1],"values":values,"limit":threshold}
            ui[fixture]={"preview":summary(preview,limit),"save":summary(save,2000),"restore":summary(restore,10000)}
            print(json.dumps({"stage":"02-I","uiTiming":{fixture:ui[fixture]}},ensure_ascii=False),flush=True)
            assert max(preview)<=limit and max(save)<=2000 and max(restore)<=10000,ui[fixture]
        assert not errors,errors
        context.close();browser.close()
        print(json.dumps({"stage":"02-I","capacity":result,"nativeQuota":quota,"blocked":blocked,"uiTiming":ui,"errors":errors},ensure_ascii=False))
if __name__=="__main__":run()
