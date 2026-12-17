import {defaultSettings,defaultRecord,recordOf} from '../storage/schema.mjs';
import {DEFAULTS,remap} from '../input/actions.mjs';
import {keyRows} from './help.mjs';
const stepButtons=(k,label)=>'<button type="button" data-setting-step="'+k+'" data-step="-1" aria-label="'+label+'を下げる">−</button><button type="button" data-setting-step="'+k+'" data-step="1" aria-label="'+label+'を上げる">＋</button>';
export const volumeMarkup=['master','bgm','se'].map((k,i)=>{const label=['全体','BGM','SE'][i];return '<div class="setting-row"><label>'+label+' <input type="range" min="0" max="100" step="1" data-setting="'+k+'"><output data-value="'+k+'"></output></label>'+stepButtons(k,label)+'</div>';}).join('')+'<label><input type="checkbox" data-setting="mute"> ミュート</label>';
export const displayMarkup='<label><input type="checkbox" data-setting="symbols"> 色識別記号</label><div class="setting-row"><label>演出軽減 <select data-setting="reducedMotion"><option value="system">OS設定</option><option value="on">オン</option><option value="off">オフ</option></select></label>'+stepButtons('reducedMotion','演出軽減')+'</div><div class="setting-row"><label>文字倍率 <select data-setting="textScale"><option>100</option><option>125</option><option>150</option></select></label>'+stepButtons('textScale','文字倍率')+'</div>';
export class SettingsSave{
 constructor(storage,{onSettings=()=>{},onRecord=()=>{},onWarning=()=>{}}={}){
  this.storage=storage;this.settings=defaultSettings();this.record=defaultRecord();this.pendingMax=0;this.gameEpoch=0;this.busy=false;this.onSettings=onSettings;this.onRecord=onRecord;this.onWarning=onWarning;this.ready=false;
 }
 accept(snapshot){this.settings=snapshot.settings;this.record=snapshot.record;this.pendingMax=0;this.onSettings(this.settings);this.onRecord(this.record.score);this.ready=true;}
 get writable(){return this.ready&&this.storage.available&&!this.storage.readOnly&&!this.busy;}
 async save(patch){if(!this.writable)throw Error('保存先未確認・保存処理中');this.busy=true;try{const next={...this.settings,...patch};await this.storage.commit({settings:next});this.settings=next;this.onSettings(next);return true;}finally{this.busy=false;}}
 async reset(){return this.save(defaultSettings());}
 async begin(){if(!this.ready||!this.storage.available){this.gameEpoch=this.record.epoch;return;}try{const r=recordOf((await this.storage.rows()).get('record'));if(r.epoch!==this.record.epoch){this.pendingMax=0;this.record=r;}else this.record.score=Math.max(r.score,this.record.score);this.onRecord(this.record.score);}catch(e){this.onWarning(e.message);}this.gameEpoch=this.record.epoch;}
 async result(score){const epoch=this.gameEpoch;if(epoch!==this.record.epoch)return;this.pendingMax=Math.max(this.pendingMax,score);this.record.score=Math.max(this.record.score,score);this.onRecord(this.record.score);
  try{const r=await this.storage.saveScore(this.pendingMax,epoch);if(r.epoch!==this.record.epoch){this.record=r;this.pendingMax=0;}else{this.record.score=Math.max(this.record.score,r.score);if(r.score>=this.pendingMax)this.pendingMax=0;}this.onRecord(this.record.score);}catch(e){this.onWarning('記録未保存：'+e.message);}
 }
 async resetRecord(){if(!this.writable)throw Error('保存先未確認');this.busy=true;try{this.record=await this.storage.resetRecord();this.pendingMax=0;this.onRecord(this.record.score);}finally{this.busy=false;}}
}
export function mountSettings(root,service,{confirm,show,updateKeys,onError=()=>{}}){
 let capturing=null,keys=null,saving=false;
 const controls=()=>root.querySelector('#screen-CONTROLS');
 const refresh=()=>{
  if(!service)return;
  for(const el of root.querySelectorAll('[data-setting]')){const v=service.settings[el.dataset.setting];if(el.type==='checkbox')el.checked=v;else el.value=String(v);}
  for(const el of root.querySelectorAll('[data-value]'))el.textContent=service.settings[el.dataset.value]+'%';
  const canSave=service.ready&&service.storage.available&&!service.storage.readOnly;
  root.querySelectorAll('#screen-VOLUME [data-action=apply],#screen-DISPLAY [data-action=apply],#screen-CONTROLS [data-action=reset],#screen-STORAGE [data-action=resetSettings],#screen-STORAGE [data-action=resetRecord]').forEach(b=>b.disabled=!canSave);
  controls().querySelectorAll('[data-key-action]').forEach(b=>{b.textContent=service.settings.keys[b.dataset.ctx][b.dataset.keyAction];b.disabled=!service.writable;});
 };
 const cancel=()=>{capturing=null;keys=null;controls().querySelector('[data-capture]').textContent='';controls().querySelector('[data-cancel-key]').hidden=true;controls().querySelector('[data-save-keys]').hidden=true;refresh();};
 async function run(fn){
  if(saving)return;const section=root.querySelector('.screen:not([hidden])'),origin=document.activeElement;
  const controls=Array.from(section.querySelectorAll('button,input,select')).map(el=>[el,el.disabled]);let failed=null;
  saving=true;root.dataset.saving='true';for(const [el] of controls)el.disabled=true;
  try{await fn();}catch(e){failed=e;}finally{
   for(const [el,disabled] of controls)if(el.isConnected)el.disabled=disabled;
   saving=false;delete root.dataset.saving;if(!failed)refresh();
   if(origin?.isConnected&&!origin.disabled&&!origin.closest('[hidden]'))origin.focus();
   else section.querySelector('button:not([disabled]):not([hidden])')?.focus();
  }
  if(failed)onError(failed.message);
 }
 function handle(a,el,screen){
  if(!service)return false;
  if(saving)return true;
  if(a==='apply'&&['VOLUME','DISPLAY'].includes(screen)){const p={};for(const e of root.querySelectorAll('#screen-'+screen+' [data-setting]'))p[e.dataset.setting]=e.type==='checkbox'?e.checked:['master','bgm','se','textScale'].includes(e.dataset.setting)?Number(e.value):e.value;run(()=>service.save(p));return true;}
  if(screen==='CONTROLS'&&a==='capture'){capturing={ctx:el.dataset.ctx,key:el.dataset.keyAction};keys=null;controls().querySelector('[data-capture]').textContent='新しいキーを押してください（取消可能）';controls().querySelector('[data-cancel-key]').hidden=false;controls().querySelector('[data-save-keys]').hidden=true;return true;}
  if(a==='cancelKey'){cancel();return true;}
  if(a==='saveKeys'&&keys){run(async()=>{await service.save({keys});cancel();updateKeys();});return true;}
  if(screen==='CONTROLS'&&a==='reset'){confirm({title:'キー設定を初期化しますか？',message:'キーだけ標準へ戻します。',onConfirm:()=>run(async()=>{await service.save({keys:structuredClone(DEFAULTS)});cancel();updateKeys();})});return true;}
  if(screen==='STORAGE'&&a==='resetSettings'){confirm({title:'設定を初期化しますか？',message:'素材・最高点は変更しません。',onConfirm:()=>run(async()=>{await service.reset();updateKeys();})});return true;}
  if(screen==='STORAGE'&&a==='resetRecord'){confirm({title:'最高点を初期化しますか？',message:'最高点のみ0へ戻します。',onConfirm:()=>run(()=>service.resetRecord())});return true;}
  if(screen==='STORAGE'&&a==='resetUnknown'){confirm({title:'保存データをすべて削除しますか？',message:'未知版の設定・全素材・最高点が消去されます。',onConfirm:()=>run(async()=>{await service.storage.resetUnknown(true);location.reload();})});return true;}
  return false;
 }
 window.addEventListener('keydown',e=>{if(!capturing||!controls().matches(':not([hidden])'))return;if(e.code==='Tab')return;e.stopImmediatePropagation();e.preventDefault();if(e.repeat||e.isComposing||e.ctrlKey||e.metaKey||e.altKey||e.shiftKey)return;
  try{keys=remap(service.settings.keys,capturing.ctx,capturing.key,e.code);controls().querySelector('[data-capture]').textContent=e.key+' ('+e.code+')：適用待ち';capturing=null;controls().querySelector('[data-save-keys]').hidden=false;}catch(err){controls().querySelector('[data-capture]').textContent='無効または重複：別のキーを入力してください';}
 },true);
 root.addEventListener('click',e=>{const b=e.target.closest('[data-setting-step]');if(!b||b.disabled||saving)return;const el=b.closest('.setting-row')?.querySelector('[data-setting]');if(!el)return;const delta=Number(b.dataset.step);if(el.type==='range'){el.value=String(Math.max(Number(el.min),Math.min(Number(el.max),Number(el.value)+delta*Number(el.step||1))));}else if(el.tagName==='SELECT'){el.selectedIndex=Math.max(0,Math.min(el.options.length-1,el.selectedIndex+delta));}el.dispatchEvent(new Event('input',{bubbles:true}));});
 root.addEventListener('input',e=>{const key=e.target.dataset.setting,output=root.querySelector('[data-value="'+key+'"]');if(output)output.textContent=e.target.value+'%';});
 return {handle,refresh,cancel,get capturing(){return !!capturing;},get saving(){return saving;}};
}
