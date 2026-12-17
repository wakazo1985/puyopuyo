// Fixed 01-D input slices: gamepad-manager Controller._setButton,
// GamepadController._deadZoneScale (MIT), starter OR/edge, rumble-kit neutral fence.
// No unknown-mapping fallback or automatic physical-device switch.
import {signatureOf,signatureKey,tokenKey,button,axis,profileFor} from './gamepad-profile.mjs';
export const DEAD_ZONE=.1,PRESS=.5,RELEASE=.4;
export function scaleMagnitude(m){return m<=DEAD_ZONE?0:Math.min((m-DEAD_ZONE)/(1-DEAD_ZONE),1)/m;}
export const heldAt=(value,held)=>value>=(held?RELEASE:PRESS);
const bounded=(v,min,max)=>typeof v==='number'&&Number.isFinite(v)&&v>=min&&v<=max;
export function valuesOf(p){
 const s=signatureOf(p),b=Array.from(p.buttons,x=>x?.value),a=Array.from(p.axes);
 if(b.some(v=>!bounded(v,0,1))||a.some(v=>!bounded(v,-1,1)))throw Error('コントローラー入力値不正');
 const pairs=s.mapping==='standard'&&a.length>=4?4:0;
 for(let i=0;i<pairs;i+=2){const scale=scaleMagnitude(Math.hypot(a[i],a[i+1]));a[i]*=scale;a[i+1]*=scale;}
 for(let i=pairs;i<a.length;i++)a[i]*=scaleMagnitude(Math.abs(a[i]));
 const v=new Map(b.map((x,i)=>[tokenKey(button(i)),x]));
 a.forEach((x,i)=>{v.set(tokenKey(axis(i,-1)),Math.max(-x,0));v.set(tokenKey(axis(i,1)),Math.max(x,0));});
 return v;
}
const tokens=p=>p?['game','menu'].flatMap(c=>Object.values(p[c]).flat()):[];
export class PadInput{
 constructor({read=()=>navigator.getGamepads(),offer=()=>{},menu=()=>{},lost=()=>{},press=()=>{},changed=()=>{}}={}){
  Object.assign(this,{read,offer,menu,lost,press,changed});this.devices=[];this.selected=null;this.profiles=[];this.profile=null;this.values=new Map();this.latches=new Map();this.active=new Set();this.neutral=false;this.scope=null;this.problem='';this._listKey='';
 }
 setProfiles(profiles,t=0){this.profiles=profiles??[];if(this.selected){const next=profileFor(this.selected.signature,this.profiles);if(JSON.stringify(next)!==JSON.stringify(this.profile)){this.fence(t);this.profile=next;this.changed();}}}
 fence(t){for(const k of this.active)this.offer(k,false,t);this.active.clear();this.menuHeld=new Set();this.latches.clear();this.neutral=false;}
 disconnect(index,t,reason='接続が切断されました'){
  if(this.selected?.index!==index)return false;
  this.fence(t);this.selected=null;this.profile=null;this.scope=null;this.values.clear();this.problem=reason;this.lost(reason);this.changed();return true;
 }
 select(index,t){
  const d=this.devices.find(x=>x.index===index);
  if(!d)return false;this.fence(t);this.selected={index,signature:{...d.signature}};this.profile=profileFor(d.signature,this.profiles);this.scope=null;this.problem='';this.values=new Map();this.changed();return true;
 }
 isNeutral(){return !!this.profile&&this.values.size>0&&tokens(this.profile).every(k=>(this.values.get(tokenKey(k))??1)<RELEASE);}
 poll(t,context='off',scope=context){
  let pads;
  try{pads=Array.from(this.read()??[]).filter(p=>p&&p.connected!==false&&Number.isSafeInteger(p.index)&&p.index>=0);}
  catch(e){this.devices=[];this.problem='コントローラーを取得できません';if(this.selected)this.disconnect(this.selected.index,t,this.problem);else this._publish();return;}
  if(this.problem==='コントローラーを取得できません')this.problem='';
  this.devices=pads.flatMap(p=>{try{return [{index:p.index,signature:signatureOf(p)}];}catch{return[];}});
  this._publish();
  if(!this.selected)return;
  const p=pads.find(p=>p.index===this.selected.index);
  if(!p)return this.disconnect(this.selected.index,t);
  try{
   if(signatureKey(signatureOf(p))!==signatureKey(this.selected.signature))return this.disconnect(this.selected.index,t,'接続機器が変更されました');
   this.values=valuesOf(p);
  }catch{return this.disconnect(this.selected.index,t,'コントローラー入力値不正');}
  if(this.scope!==scope){this.fence(t);this.scope=scope;}
  if(!this.profile||context==='off'){this.fence(t);return;}
  if(!this.neutral){if(tokens(this.profile).every(k=>(this.values.get(tokenKey(k))??1)<RELEASE)){this.neutral=true;this.changed();}return;}
  const next=new Set(),edges=[];
  for(const [key,bindings] of Object.entries(this.profile[context]??{})){
   let active=false;
   for(const binding of bindings){const id=tokenKey(binding),on=heldAt(this.values.get(id)??0,this.latches.get(id));this.latches.set(id,on);active||=on;}
   if(active){next.add(key);if(!this.active.has(key))edges.push(key);}
   if(context==='game'&&this.active.has(key)!==active)this.offer(key,active,t);
  }
  this.active=context==='game'?next:new Set();
  if(context==='menu'){
   // Menu edges are separate from game hold/release delivery.
   const prior=this.menuHeld??new Set(),fresh=[...next].filter(k=>!prior.has(k));this.menuHeld=next;
   if(fresh.length)this.press();if(fresh.length===1)this.menu(fresh[0]);
  }else if(edges.length)this.press();
 }
 _publish(){const k=JSON.stringify([this.devices,this.problem]);if(k!==this._listKey){this._listKey=k;this.changed();}}
}
