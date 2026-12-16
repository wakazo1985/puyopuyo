import {MiB,validateFile} from './validate.mjs';
import {SLOTS} from '../ui/flow.mjs';
export const IDS=Object.freeze(SLOTS.map(s=>s.id));
const idSet=new Set(IDS);
export const standard=()=>({version:1,mode:'standard',displayName:'標準',mime:null,blob:null,bytes:0,width:null,height:null,duration:null,channels:null});
export function modeRecord(id,mode){
 if(!idSet.has(id)||!['standard','common','silent'].includes(mode)||mode==='common'&&!id.startsWith('chain.')||mode==='silent'&&id.startsWith('puyo.'))throw Error('対象ID/モード不正');
 return {...standard(),mode,displayName:mode==='common'?'共通':mode==='silent'?'無音':'標準'};
}
export function checkAssignments(entries,current=new Map()){
 const next=new Map(current),seen=new Set();
 for(const [id,record] of entries){if(!idSet.has(id)||seen.has(id)||!record)throw Error('重複IDまたは未割当て');seen.add(id);next.set(id,record);}
 const bytes=[...next.values()].reduce((n,r)=>n+(r.mode==='custom'?r.bytes:0),0);
 if(!Number.isSafeInteger(bytes)||bytes>64*MiB)throw Error('素材合計64MiB超過');
 return {next,bytes};
}
export class AssetDraft{
 constructor({validate=validateFile,commit=null,prepare=async()=>null,discard=()=>{},onCommitted=()=>{}}={}){this.validate=validate;this.commitService=commit;this.prepare=prepare;this.discard=discard;this.onCommitted=onCommitted;this.current=new Map();this.pending=new Map();this.generation=0;this.busy=false;}
 cancel(){if(this.busy)return false;this.generation++;this.pending.clear();return true;}
 async select(id,file){if(this.busy||!idSet.has(id))throw Error('対象ID/処理中');const token=++this.generation;this.pending.clear();const record=await this.validate(file,id);if(token!==this.generation)return false;this.pending.set(id,record);return true;}
 async batch(assignments){if(!assignments.length)throw Error('割当てファイルなし');if(this.busy)throw Error('処理中');const token=++this.generation;this.pending.clear();const ids=new Set(),records=[];for(const [id,file] of assignments){if(!idSet.has(id)||ids.has(id)||!file)throw Error('未割当て/重複ID');ids.add(id);}
 for(const [id,file] of assignments){const r=await this.validate(file,id);if(token!==this.generation)return false;records.push([id,r]);}
 checkAssignments(records,this.current);this.pending=new Map(records);return true;}
 modes(ids,mode){if(this.busy)throw Error('処理中');this.generation++;this.pending=new Map(ids.map(id=>[id,modeRecord(id,mode)]));}
 async apply(){if(this.busy||!this.pending.size)throw Error('候補なし/処理中');if(!this.commitService)throw Error('保存機能は02-Iで接続します。旧設定を維持します。');
 const entries=[...this.pending],{next,bytes}=checkAssignments(entries,this.current);this.busy=true;
 let staged;try{staged=await this.prepare(entries);const result=await this.commitService(entries,{bytes});if(result?.committed!==true)throw Error('保存未完了');await this.onCommitted(entries,staged);this.current=next;this.pending.clear();return true;}catch(e){this.discard(staged);throw e;}finally{this.busy=false;}}
}
