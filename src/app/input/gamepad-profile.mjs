// 01-D profile contract; binding-store / gamepad-runtime reference (MIT).
import {DEFAULTS} from './actions.mjs';
const plain=v=>v!==null&&typeof v==='object'&&!Array.isArray(v);
const safeInt=v=>Number.isSafeInteger(v)&&v>=0;
export const signatureKey=s=>JSON.stringify([s?.id,s?.mapping,s?.buttonCount,s?.axisCount]);
export const tokenKey=t=>t.kind+':'+t.index+(t.kind==='axis'?':'+t.direction:'');
export const button=index=>({kind:'button',index});
export const axis=(index,direction)=>({kind:'axis',index,direction});
export function signatureOf(p){
 if(!p||typeof p.id!=='string'||typeof p.mapping!=='string'||!safeInt(p.buttons?.length)||!safeInt(p.axes?.length))throw Error('機器情報不正');
 return {id:p.id,mapping:p.mapping,buttonCount:p.buttons.length,axisCount:p.axes.length};
}
export function validToken(t,s){return plain(t)&&safeInt(t.index)&&(t.kind==='button'&&t.index<s.buttonCount||t.kind==='axis'&&t.index<s.axisCount&&[-1,1].includes(t.direction));}
export function validProfile(p){
 if(!plain(p)||!plain(p.signature))return false;
 const s=p.signature;if(typeof s.id!=='string'||typeof s.mapping!=='string'||!safeInt(s.buttonCount)||!safeInt(s.axisCount))return false;
 for(const ctx of ['game','menu']){const m=p[ctx],keys=Object.keys(DEFAULTS[ctx]);if(!plain(m)||Object.keys(m).length!==keys.length)return false;const used=new Set();
 for(const k of keys){const a=m[k];if(!Array.isArray(a)||a.length<1||a.length>2)return false;for(const t of a){if(!validToken(t,s))return false;
 const token=tokenKey(t);if(used.has(token))return false;used.add(token);}}}return true;
}

export function standardProfile(s){
 if(s.mapping!=='standard'||s.buttonCount<16||s.axisCount<4)return null;
 return {signature:{...s},game:{left:[button(14),axis(0,-1)],right:[button(15),axis(0,1)],cw:[button(0)],ccw:[button(2)],soft:[button(13),axis(1,1)],pause:[button(9)]},menu:{previous:[button(12),axis(1,-1)],next:[button(13),axis(1,1)],confirm:[button(0)],back:[button(1)]}};
}
export function emptyProfile(s){return {signature:{...s},...Object.fromEntries(['game','menu'].map(ctx=>[ctx,Object.fromEntries(Object.keys(DEFAULTS[ctx]).map(k=>[k,[]]))]))};}
export function cleanProfile(p){
 const {id,mapping,buttonCount,axisCount}=p.signature;
 return {signature:{id,mapping,buttonCount,axisCount},...Object.fromEntries(['game','menu'].map(c=>[c,Object.fromEntries(Object.keys(DEFAULTS[c]).map(k=>[k,p[c][k].map(t=>t.kind==='button'?button(t.index):axis(t.index,t.direction))]))]))};
}
export function profileFor(s,profiles=[]){const saved=profiles.find(p=>validProfile(p)&&signatureKey(p.signature)===signatureKey(s));return saved?cleanProfile(saved):standardProfile(s);}
export function editBinding(profile,ctx,action,slot,token){
 if(!Object.hasOwn(DEFAULTS[ctx]||{},action)||!Number.isInteger(slot)||slot<0||slot>1)throw Error('操作または枠不正');
 const next=structuredClone(profile),list=next[ctx][action];
 if(token===null){if(slot>=list.length||list.length<=1)throw Error('最後の入力は削除できません');list.splice(slot,1);return next;}
 if(!validToken(token,next.signature)||slot>list.length)throw Error('機器範囲外または枠不正');
 const key=tokenKey(token);
 for(const [a,tokens] of Object.entries(next[ctx]))for(const [i,t] of tokens.entries())if((a!==action||i!==slot)&&tokenKey(t)===key)throw Error('同じ操作区分の入力が重複しています');
 list[slot]={...token};return next;
}
export const tokenLabel=t=>t.kind==='button'?'ボタン '+t.index:'軸 '+t.index+(t.direction===1?' +':' −');
