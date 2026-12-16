"""01-D/01-E: test native storage across a real Chromium process restart.
Research only, no game implementation. Requires Python Playwright + Chromium.
"""
import argparse, json, tempfile
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright, Error

HTML = '<!doctype html><meta charset="utf-8"><title>01 storage research</title>'
JS = r'''async (phase) => {
 const db = await new Promise((ok,no)=>{
   const r=indexedDB.open('puyo-research',1);
   r.onupgradeneeded=()=>{r.result.createObjectStore('settings');r.result.createObjectStore('assets')};
   r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error);
 });
 const result={}; const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const cfg={volume:.75,key:'KeyZ',asset:'chain.2'};
 const bytes=Uint8Array.from({length:1048576},(_,i)=>(i*17+3)%256);
 const blob=new Blob([bytes],{type:'application/octet-stream'});
 const complete=t=>new Promise((ok,no)=>{t.oncomplete=()=>ok();t.onabort=()=>no(t.error||Error('aborted'));t.onerror=()=>no(t.error)});
 const request=r=>new Promise((ok,no)=>{r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error)});
 async function write(value,abort=false){
   const t=db.transaction(['settings','assets'],'readwrite'); const done=complete(t);
   t.objectStore('settings').put(value,'current');t.objectStore('assets').put(blob,'chain.2');
   if(abort)t.abort(); await done;
 }
 async function read(){
   const t=db.transaction(['settings','assets'],'readonly');
   const [c,b]=await Promise.all([request(t.objectStore('settings').get('current')),request(t.objectStore('assets').get('chain.2'))]);
   const x=b instanceof Blob?new Uint8Array(await b.arrayBuffer()):new Uint8Array();
   return {config:equal(c,cfg),blob:x.length===bytes.length&&x.every((v,i)=>v===bytes[i]),type:b?.type};
 }
 try {
   if(phase==='write'){
     localStorage.setItem('puyo-research',JSON.stringify(cfg));
     await write(cfg);const a=await read();result.write_settings=a.config;result.write_blob=a.blob&&a.type===blob.type;
     let rejected=false;try{await write({...cfg,volume:.1},true)}catch(e){rejected=true}
     const b=await read();result.abort_preserves_previous=rejected&&b.config&&b.blob;
   }else{
     const a=await read();result.restart_settings=a.config;result.restart_blob=a.blob&&a.type===blob.type;
     result.restart_local_storage=equal(JSON.parse(localStorage.getItem('puyo-research')),cfg);
   }
 }finally{db.close()} return result;
}'''

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.end_headers(); self.wfile.write(HTML.encode())
    def log_message(self,*args): pass

CASES=['write_settings','write_blob','abort_preserves_previous','restart_settings','restart_blob','restart_local_storage']

def run(exe):
    result={'phase':'01','scope':'native browser research; not game implementation','date_utc':datetime.now(timezone.utc).isoformat(),'cases':{k:'not_run' for k in CASES},'errors':[]}
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/'
    try:
        with tempfile.TemporaryDirectory(prefix='puyo-storage-') as profile, sync_playwright() as p:
            for phase in ('write','restart'):
                context=p.chromium.launch_persistent_context(profile,executable_path=exe,headless=True,args=['--no-sandbox'])
                try:
                    page=context.pages[0]
                    result['browser']=page.evaluate('navigator.userAgent')
                    page.goto(url,timeout=10000)
                    result['origin']=page.evaluate('location.origin')
                    if result['origin']!=url.rstrip('/'): raise RuntimeError('Unexpected document origin')
                    values=page.evaluate(JS,phase)
                    for key,value in values.items(): result['cases'][key]='pass' if value else 'fail'
                except (Error,RuntimeError) as exc:
                    result['errors'].append({'stage':phase,'error':str(exc).splitlines()[0]})
                    break
                finally: context.close()
    finally: server.shutdown();server.server_close()
    result['passed']=sum(v=='pass' for v in result['cases'].values())
    result['failed']=sum(v=='fail' for v in result['cases'].values())
    result['not_run']=sum(v=='not_run' for v in result['cases'].values())
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--chromium',default='/usr/bin/chromium');parser.add_argument('--output',default='storage-restart-results.json');args=parser.parse_args()
    result=run(args.chromium);data=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
    with open(args.output,'w',encoding='utf-8') as f:f.write(data)
    print(data);raise SystemExit(1 if result['failed'] else 2 if result['not_run'] else 0)
