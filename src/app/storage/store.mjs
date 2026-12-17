// idb-keyval 6.3.0 custom-store contract / entries; explicit atomic transaction,
// blocked/versionchange handling adapted from createStore and idb-migrate.
import {entries} from '../vendor/index.js';
import {DB_NAME,STORE,VERSION,LIMIT,assetKey,defaultMeta,defaultRecord,defaultSettings,safeInt,hasFuture,ledger,checkedAsset,settingsOf,recordOf} from './schema.mjs';
import {readSnapshot} from './migration.mjs';
import {IDS} from '../assets/draft.mjs';
const error=(message,code='storage')=>Object.assign(Error(message),{code});
// Some Chromium native quota aborts have an empty DOMException.message.
// Preserve the actual error type/cause while making the failure actionable.
const storageError=e=>e?.name==='QuotaExceededError'?Object.assign(error('ブラウザの保存容量が不足しています。不要な保存データを整理して再試行してください。','quota'),{name:e.name,cause:e}):e;
export class Storage{
 constructor({name=DB_NAME,timeout=10000,onWarning=()=>{}}={}){this.name=name;this.timeout=timeout;this.onWarning=onWarning;this.db=null;this.opening=null;this.generation=0;this.revision=0;this.readOnly=false;this.available=false;this.pending=false;this.timeoutNotice=false;this.useStore=async(mode,callback)=>{const db=await this.open();return callback(db.transaction(STORE,mode).objectStore(STORE));};}
 open(){
  if(this.db)return Promise.resolve(this.db);if(this.opening)return this.opening;
  const generation=++this.generation;
  this.opening=new Promise((resolve,reject)=>{
   let done=false,req;const finish=(e,db)=>{if(done){db?.close();return;}done=true;clearTimeout(timer);if(e){this.available=false;reject(storageError(e));}else{this.db=db;this.available=true;resolve(db);}};
   const timer=setTimeout(()=>finish(error('保存先の応答が10秒を超えました','timeout')),this.timeout);
   try{req=indexedDB.open(this.name,VERSION);}catch(e){finish(e);return;}
   req.onupgradeneeded=()=>{if(done||generation!==this.generation){req.transaction?.abort();return;}if(!req.result.objectStoreNames.contains(STORE))req.result.createObjectStore(STORE);};
   req.onblocked=()=>this.onWarning('他のタブを閉じ、再読み込みしてください（保存先が使用中）');
   req.onerror=()=>finish(req.error??error('DB open failed'));
   req.onsuccess=()=>{const db=req.result;if(done||generation!==this.generation){db.close();return;}
    db.onversionchange=()=>{db.close();this.db=null;this.available=false;this.onWarning('保存版が変更されました。再読み込みしてください');};
    db.onclose=()=>{this.db=null;this.available=false;};finish(null,db);};
  }).finally(()=>{this.opening=null;});
  return this.opening;
 }
 close(){this.generation++;this.db?.close();this.db=null;this.available=false;}
 async rows(){return new Map(await entries(this.useStore));}
 // Transaction callback is synchronous while requests remain active. No decode/fetch in tx.
 async transact(mutator){
  if(this.pending)throw error('保存処理中','busy');this.pending=true;
  try{const db=await this.open();return await new Promise((resolve,reject)=>{
   const tx=db.transaction(STORE,'readwrite'),store=tx.objectStore(STORE),rows=new Map();let cause=null,value,expired=false;
   const timer=setTimeout(()=>{expired=true;this.timeoutNotice=true;this.onWarning('保存状態不明：完了または中断を確認中');try{tx.abort();}catch{}},this.timeout);
   const abort=e=>{cause=e;try{tx.abort();}catch{}};
   tx.oncomplete=()=>{clearTimeout(timer);if(this.timeoutNotice){this.timeoutNotice=false;this.onWarning('保存完了を確認しました。');}resolve(value);};
   tx.onabort=()=>{clearTimeout(timer);if(expired)this.onWarning('保存中断を確認しました。保存済みデータは維持されています。');reject(storageError(cause??tx.error??error(expired?'保存時間超過・中断確認':'保存中断','abort')));};
   tx.onerror=e=>{cause??=e.target?.error??tx.error;};
   const request=store.openCursor();request.onerror=()=>abort(request.error);
   request.onsuccess=()=>{const cursor=request.result;if(cursor){rows.set(cursor.key,cursor.value);cursor.continue();return;}
    try{value=mutator(rows,store);}catch(e){abort(e);}};
  });}finally{this.pending=false;}
 }
 async load(){
  const token=this.generation;let timer;
  const work=async()=>{
   const rows=await this.rows(),snapshot=await readSnapshot(rows);
   return {rows,snapshot};
  };
  try{
   const {rows,snapshot}=await Promise.race([work(),new Promise((_,reject)=>{timer=setTimeout(()=>reject(error('読込10秒超過','timeout')),this.timeout);})]);
   if(this.generation>token+1)throw error('読込の後着','stale');
   this.revision=snapshot.meta.revision;this.readOnly=snapshot.future;
   if(!snapshot.future&&(snapshot.migration.size||snapshot.repair||!rows.has('meta'))){
    await this.transact((current,store)=>{if(hasFuture(current))throw error('未知版','future');const rawRev=current.get('meta')?.revision;const rev=safeInt(rawRev)?rawRev:0;if(rev!==this.revision)throw error('別タブ更新：再読み込み','conflict');
     for(const [k,v] of snapshot.migration){current.set(k,v);store.put(v,k);}
     if(this.revision>=Number.MAX_SAFE_INTEGER)throw error('revision上限');const m=ledger(current,this.revision+1);store.put(m,'meta');snapshot.meta=m;return m;});
    this.revision=snapshot.meta.revision;
   }
   this.available=true;for(const w of snapshot.warnings)this.onWarning(w);return snapshot;
  }catch(e){this.available=false;this.onWarning(e.message);throw e;}finally{clearTimeout(timer);}
 }
 async commit({assets=[],settings,expectedRevision=this.revision}={}){
  if(this.readOnly)throw error('未知版のため保存禁止','future');if(!this.available)throw error('保存先未確認','unavailable');
  const seen=new Set(),changes=assets.map(([id,r])=>{if(seen.has(id))throw error('重複素材ID');seen.add(id);return [assetKey(id),checkedAsset(id,r)];});
  if(settings!==undefined){if(settings.version!==1)throw error('設定版不正');const result=settingsOf(settings);if(result.warnings.length)throw error(result.warnings.join('／'));changes.push(['settings',result.value]);}
  if(!changes.length)throw error('変更なし');
  const result=await this.transact((rows,store)=>{
   if(hasFuture(rows))throw error('未知版のため保存禁止','future');
   const rev=rows.get('meta')?.revision??0;if(!safeInt(rev)||rev!==expectedRevision)throw error('別タブで変更されました。再読み込みしてください','conflict');if(rev>=Number.MAX_SAFE_INTEGER)throw error('revision上限');
   const before=ledger(rows,rev);for(const [k,v] of changes)rows.set(k,v);
   const meta=ledger(rows,rev+1);if(meta.totalBytes>LIMIT&&meta.totalBytes>=before.totalBytes)throw error('素材合計64MiB超過','capacity');
   for(const [k,v] of changes)store.put(v,k);store.put(meta,'meta');return {committed:true,meta};
  });
  this.revision=result.meta.revision;return result;
 }
 async currentRevision(){return (await this.rows()).get('meta')?.revision??0;}
 async saveScore(score,epoch){
  if(!safeInt(score)||!safeInt(epoch)||this.readOnly||!this.available)throw error('記録保存不可');
  // Same native transaction and deadline as settings/assets; a concurrent
  // connection's future schema must also prohibit record writes.
  return this.transact((rows,store)=>{if(hasFuture(rows))throw error('未知版のため保存禁止','future');const r=recordOf(rows.get('record'));const next=r.epoch===epoch?{...r,score:Math.max(r.score,score)}:r;store.put(next,'record');return next;});
 }
 async resetRecord(){
  if(this.readOnly||!this.available)throw error('記録初期化不可');
  return this.transact((rows,store)=>{if(hasFuture(rows))throw error('未知版のため保存禁止','future');const r=recordOf(rows.get('record'));if(r.epoch>=Number.MAX_SAFE_INTEGER)throw error('epoch上限');const next={version:1,epoch:r.epoch+1,score:0};store.put(next,'record');return next;});
 }
 async resetAssets(ids=IDS){return this.commit({assets:ids.map(id=>[id,{version:1,mode:'standard'}])});}
 async resetSettings(){return this.commit({settings:defaultSettings()});}
 async resetUnknown(confirmed=false){if(!confirmed)throw error('全データ削除の明示確認が必要');await this.transact((rows,store)=>{store.clear();return true;});this.readOnly=false;this.revision=0;return this.load();}
}
