// idb-migrate context.ts cursor/transaction reference; no extra runtime.
import {IDS} from '../assets/draft.mjs';
import {assetKey,defaultMeta,settingsOf,recordOf,hasFuture,ledger,restoreAsset,safeInt} from './schema.mjs';
export async function readSnapshot(rows){
 const warnings=[],assets=new Map(),migration=new Map(),future=hasFuture(rows),meta=rows.get('meta')??defaultMeta();
 if(future)warnings.push('未知または将来の保存版：保存禁止、明示初期化が必要');
 const settingsRaw=rows.get('settings'),recordRaw=rows.get('record');
 const settingsResult=settingsOf(settingsRaw?.version>1?undefined:settingsRaw);warnings.push(...settingsResult.warnings);
 const record=recordOf(recordRaw?.version>1?undefined:recordRaw);
 for(const id of IDS){const k=assetKey(id),raw=rows.get(k);if(raw===undefined)continue;
  try{if(raw.version>1)throw Error('未知版');const r=await restoreAsset(id,raw);assets.set(id,r);if(raw.version===undefined||raw.version===0)migration.set(k,r);}catch(e){warnings.push(id+'：'+e.message+'（標準を使用、元データ保持）');}}
 if(settingsRaw&&(settingsRaw.version===undefined||settingsRaw.version===0))migration.set('settings',settingsResult.value);
 if(recordRaw&&(recordRaw.version===undefined||recordRaw.version===0))migration.set('record',record);
 const revision=safeInt(meta.revision)?meta.revision:0,actual=ledger(rows,revision);
 const repair=meta.schema!==1||!safeInt(meta.revision)||meta.totalBytes!==actual.totalBytes||JSON.stringify(meta.slotBytes??{})!==JSON.stringify(actual.slotBytes);
 return {settings:settingsResult.value,record,assets,meta:actual,warnings,future,migration,repair};
}
