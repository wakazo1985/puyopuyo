import {DEFAULTS,validateMapping} from '../input/actions.mjs';
import {IDS,standard,modeRecord} from '../assets/draft.mjs';
import {MiB,typeOf,validateFile} from '../assets/validate.mjs';
export const DB_NAME='wakazo1985-puyopuyo-v1',STORE='records',VERSION=1,LIMIT=64*MiB;
export const assetKey=id=>'asset:'+id;
export const defaultMeta=()=>({schema:1,revision:0,totalBytes:0,slotBytes:{}});
export const defaultRecord=()=>({version:1,epoch:0,score:0});
export const defaultSettings=()=>({version:1,master:80,bgm:70,se:80,mute:false,keys:structuredClone(DEFAULTS),gamepad:{version:1,profiles:[]},symbols:true,reducedMotion:'system',textScale:100});
export const safeInt=v=>Number.isSafeInteger(v)&&v>=0;
const plain=v=>v!==null&&typeof v==='object'&&!Array.isArray(v);
export function validProfile(p){
 if(!plain(p)||!plain(p.signature))return false;
 const s=p.signature;if(typeof s.id!=='string'||typeof s.mapping!=='string'||!safeInt(s.buttonCount)||!safeInt(s.axisCount))return false;
 for(const ctx of ['game','menu']){const m=p[ctx],keys=Object.keys(DEFAULTS[ctx]);if(!plain(m)||Object.keys(m).length!==keys.length)return false;const used=new Set();
 for(const k of keys){const a=m[k];if(!Array.isArray(a)||a.length<1||a.length>2)return false;for(const t of a){if(!plain(t)||!safeInt(t.index)||!['button','axis'].includes(t.kind))return false;
 if(t.kind==='button'&&t.index>=s.buttonCount||t.kind==='axis'&&(t.index>=s.axisCount||![-1,1].includes(t.direction)))return false;
 const token=t.kind+':'+t.index+(t.kind==='axis'?':'+t.direction:'');if(used.has(token))return false;used.add(token);}}}return true;
}
export function settingsOf(raw){
 const d=defaultSettings(),warnings=[];
 if(raw===undefined)return {value:d,warnings};
 if(!plain(raw)){warnings.push('設定データ不正');return {value:d,warnings};}
 for(const k of ['master','bgm','se'])if(Number.isInteger(raw[k])&&raw[k]>=0&&raw[k]<=100)d[k]=raw[k];else if(raw[k]!==undefined)warnings.push(k+'不正');
 for(const k of ['mute','symbols'])if(typeof raw[k]==='boolean')d[k]=raw[k];else if(raw[k]!==undefined)warnings.push(k+'不正');
 if(['system','on','off'].includes(raw.reducedMotion))d.reducedMotion=raw.reducedMotion;else if(raw.reducedMotion!==undefined)warnings.push('演出設定不正');
 if([100,125,150].includes(raw.textScale))d.textScale=raw.textScale;else if(raw.textScale!==undefined)warnings.push('文字倍率不正');
 if(validateMapping(raw.keys))d.keys=structuredClone(raw.keys);else if(raw.keys!==undefined)warnings.push('キー割当て不正');
 if(raw.gamepad?.version===1&&Array.isArray(raw.gamepad.profiles)){const seen=new Set();for(const p of raw.gamepad.profiles){const sig=JSON.stringify(p?.signature);if(validProfile(p)&&!seen.has(sig)){d.gamepad.profiles.push(structuredClone(p));seen.add(sig);}else warnings.push('パッド設定不正');}}
 else if(raw.gamepad!==undefined)warnings.push('パッド設定不正');
 return {value:d,warnings};
}
export function recordOf(r){return {version:1,epoch:safeInt(r?.epoch)?r.epoch:0,score:safeInt(r?.score)?r.score:0};}
export function hasFuture(rows){for(const [key,value] of rows){if(key==='meta'){if(value?.schema!==undefined&&value.schema!==0&&value.schema!==1)return true;}
 else if(key==='settings'||key==='record'||IDS.some(id=>key===assetKey(id))){if(value?.version!==undefined&&value.version!==0&&value.version!==1)return true;}
 if(key==='settings'&&value?.gamepad?.version!==undefined&&value.gamepad.version!==1)return true;}return false;}
export function ledger(rows,revision=0){
 const slotBytes={};let totalBytes=0;
 for(const id of IDS){const b=rows.get(assetKey(id))?.blob;const n=b instanceof Blob?b.size:0;if(n){slotBytes[id]=n;totalBytes+=n;}}
 return {schema:1,revision,totalBytes,slotBytes};
}
export function checkedAsset(id,r){
 if(!IDS.includes(id)||!plain(r)||r.version!==1)throw Error('素材ID/版不正');
 if(r.mode!=='custom')return modeRecord(id,r.mode);
 const kind=typeOf(id),limit=(kind==='bgm'?16:2)*MiB;
 if(!(r.blob instanceof Blob)||r.blob.size!==r.bytes||!safeInt(r.bytes)||r.bytes<1||r.bytes>limit||typeof r.displayName!=='string')throw Error('素材Blob/容量不正');
 if(kind==='image'){if(r.mime!=='image/png'||!Number.isInteger(r.width)||!Number.isInteger(r.height)||r.width<1||r.width>1024||r.height<1||r.height>1024)throw Error('画像メタデータ不正');}
 else if(!['audio/wav','audio/mpeg','audio/ogg'].includes(r.mime)||![1,2].includes(r.channels)||!Number.isFinite(r.duration)||r.duration<=0||r.duration>(kind==='bgm'?180:5))throw Error('音声メタデータ不正');
 // Never persist an object URL; retain only validated scalar metadata and local Blob.
 return {version:1,mode:'custom',displayName:r.displayName,mime:r.mime,blob:r.blob,bytes:r.bytes,width:r.width??null,height:r.height??null,duration:r.duration??null,channels:r.channels??null,format:r.format??({'image/png':'png','audio/wav':'wav','audio/mpeg':'mp3','audio/ogg':'ogg'})[r.mime],peak:Number.isFinite(r.peak)?r.peak:null};
}
export async function restoreAsset(id,raw){
 if(raw===undefined)return standard();
 if(!plain(raw))throw Error('素材データ不正');
 const r={...raw,version:1};
 if(r.mode!=='custom')return checkedAsset(id,r);
 if(!(r.blob instanceof Blob))throw Error('素材Blobなし');
 const file=new File([r.blob],typeof r.displayName==='string'?r.displayName:id,{type:r.blob.type});
 const decoded=await validateFile(file,id);
 if(raw.version===1){const checked=checkedAsset(id,raw);for(const k of ['bytes','mime','width','height','channels'])if(checked[k]!==decoded[k])throw Error('素材メタデータ不一致');if(checked.duration!==null&&Math.abs(checked.duration-decoded.duration)>.02)throw Error('音声時間不一致');}
 return checkedAsset(id,decoded);
}
