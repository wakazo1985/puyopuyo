"""Real Chromium IndexedDB transaction tests; no fake-indexeddb."""
import json
from playwright.sync_api import sync_playwright
from browser_backend import normal_storage_browser
def run():
    with sync_playwright() as p:
        b=normal_storage_browser(p)
        context=b.new_context()
        page=context.new_page()
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        result=page.evaluate("""async()=>{
          const {Storage}=await import('./app/storage/store.mjs');
          const {defaultSettings,assetKey}=await import('./app/storage/schema.mjs');
          const {validateFile}=await import('./app/assets/validate.mjs');
          const checks=[],check=(ok,n)=>{if(!ok)throw Error(n);checks.push(n);};
          const s=new Storage({name:'storage-contract-test'}),t=new Storage({name:'storage-contract-test'});
          let initial=await s.load(),other=await t.load();
          check(initial.meta.totalBytes===0&&initial.record.score===0,'empty real DB');
          const blob=await(await fetch('assets/puyo/A.png')).blob();
          const file=new File([blob],'red.png'),r=await validateFile(file,'puyo.color.1');
          const settings=defaultSettings();settings.master=34;settings.keys.game.cw='KeyV';
          const commit=await s.commit({assets:[['puyo.color.1',r]],settings});check(commit.committed&&commit.meta.totalBytes===r.bytes,'atomic asset/settings commit');
          let conflict=false;try{await t.commit({settings:defaultSettings()});}catch(e){conflict=e.code==='conflict';}
          check(conflict,'concurrent stale revision rejected');
          const snapshot=await t.load();check(snapshot.settings.master===34&&snapshot.settings.keys.game.cw==='KeyV'&&snapshot.assets.get('puyo.color.1').blob.size===r.bytes,'fresh connection restore');
          const sha=async b=>Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',await b.arrayBuffer())),x=>x.toString(16).padStart(2,'0')).join('');
          check(await sha(snapshot.assets.get('puyo.color.1').blob)===await sha(r.blob),'exact Blob SHA');
          let aborted=false;try{await s.transact((rows,store)=>{store.put(defaultSettings(),'settings');throw Error('test abort');});}catch(e){aborted=true;}
          check(aborted&&(await s.load()).settings.master===34,'native transaction abort rollback');
          await Promise.all([s.saveScore(400,0),t.saveScore(250,0)]);check((await s.load()).record.score===400,'atomic maximum across two connections');
          const rec=await t.resetRecord();await s.saveScore(900,0);check(rec.epoch===1&&(await s.load()).record.score===0,'old epoch cannot resurrect record');
          await s.resetAssets(['puyo.color.1']);const reset=await s.load();check(reset.assets.get('puyo.color.1').mode==='standard'&&reset.settings.master===34,'asset reset isolation');
          await s.saveScore(42,1);await s.resetSettings();check((await s.load()).record.score===42,'settings reset preserves record');
          // A second connection must not bypass future-schema restrictions on
          // record writes just because its last snapshot was a known schema.
          await t.transact((rows,store)=>store.put({...defaultSettings(),version:9},'settings'));
          let blockedSave=false,blockedReset=false;
          try{await s.saveScore(999,1);}catch(e){blockedSave=e.code==='future';}
          try{await s.resetRecord();}catch(e){blockedReset=e.code==='future';}
          check(blockedSave&&blockedReset&&(await s.rows()).get('record').score===42,'stale connection cannot write record under future schema');
          await t.resetUnknown(true);
          await s.load();await s.saveScore(17,0);
          // Native readwrite lock. An accelerated timeout checks the same
          // abort/complete code path; full ten-second UI deadline is separate.
          const warnings=[],short=new Storage({name:'storage-contract-test',timeout:150,onWarning:m=>warnings.push(m)});await short.load();
          const lock=(await t.open()).transaction('records','readwrite'),ls=lock.objectStore('records');let holding=true;
          const lockDone=new Promise((resolve,reject)=>{lock.oncomplete=resolve;lock.onerror=()=>reject(lock.error);});
          await new Promise((resolve,reject)=>{const keep=()=>{const x=ls.get('record');x.onsuccess=()=>{resolve();if(holding)keep();};x.onerror=()=>reject(x.error);};keep();});
          // Release the lock after the deadline so no blocked write can commit.
          const release=setTimeout(()=>{holding=false;},400);
          let delayed=false;try{await short.resetRecord();}catch(e){delayed=true;}finally{clearTimeout(release);holding=false;}
          await lockDone;check(delayed&&warnings.some(w=>w.includes('保存状態不明'))&&(await s.rows()).get('record').score===17,'native delayed record reset preserves old score');
          const retry=await short.resetRecord();check(retry.score===0&&retry.epoch===1,'record reset explicit retry after abort');
          short.close();s.close();t.close();return {checks};
        }""")
        print(json.dumps({"stage":"02-I","storage":result},ensure_ascii=False))
        b.close()
if __name__=="__main__":run()
