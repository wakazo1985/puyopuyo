// PC controller settings; uses the existing settings transaction and native dialogs.
import {DEFAULTS} from '../input/actions.mjs';
import {emptyProfile,profileFor,signatureKey,validProfile,editBinding,tokenLabel,button,axis} from '../input/gamepad-profile.mjs';
import {PRESS,RELEASE} from '../input/gamepad.mjs';
import {LABELS} from './help.mjs';
const btn=(action,text)=>{const b=document.createElement('button');b.type='button';b.dataset.action=action;b.textContent=text;return b;};
const time=()=>Math.round(performance.now()*1000);
export const padLabels={PAD_SELECT:'コントローラー選択',PAD_EDIT:'コントローラー割当て',PAD_CAPTURE:'入力を捕捉',PAD_PAUSE_SELECT:'使用機器を選択',PAD_PAUSE_NEUTRAL:'入力を解除'};
export const padMarkup={
 PAD_SELECT:'<p>ボタンを押してブラウザに認識させてください。接続した機器を選びます。</p><p data-pad-state role="status"></p><div class="menu" data-pad-list></div><button data-action="back">戻る</button>',
 PAD_EDIT:'<p data-pad-state role="status"></p><p data-pad-detail role="status"></p><div data-pad-bindings></div><div class="asset-actions"><button data-action="padApply">適用（保存）</button><button data-action="padReset">この機器の割当てを初期化</button><button data-action="back">戻る</button></div>',
 PAD_CAPTURE:'<p data-pad-capture role="status"></p><button data-action="back">取消</button>',
 PAD_PAUSE_SELECT:'<p data-pad-state role="status"></p><div class="menu" data-pad-list></div><button data-action="back">ポーズへ戻る</button>',
 PAD_PAUSE_NEUTRAL:'<p data-pad-state role="status"></p><p>すべての割当て入力を解除してください。ゲームは自動再開しません。</p><button data-action="back">取消</button>'
};
// A capture rejection remains visible until a valid replacement or explicit cancel.
export function captureStep(capture,draft,values){
 if(!capture||!values.size)return null;
 const prompt='割当てたいボタンまたは軸を1つ入力してください。';
 if(capture.waiting){
  if(![...values.values()].every(v=>v<RELEASE))return null;
  return {capture:{...capture,waiting:false},draft,message:(capture.rejection?capture.rejection+'。':'')+prompt,accepted:false};
 }
 const fresh=[...values].filter(([,v])=>v>=PRESS);
 if(!fresh.length)return null;
 const reject=reason=>({capture:{...capture,waiting:true,rejection:reason},draft,message:reason+'。入力をすべて解除して再入力してください。',accepted:false});
 if(fresh.length!==1)return reject('複数入力です');
 try{
  const [kind,i,d]=fresh[0][0].split(':');
  const token=kind==='button'?button(Number(i)):axis(Number(i),Number(d));
  const next=editBinding(draft,capture.ctx,capture.key,capture.slot,token);
  return {capture:null,draft:next,message:'',accepted:true};
 }catch(e){return reject(e.message);}
}
export function mountGamepadSettings(root,pad,service,{show,current,confirm,updated=()=>{}}){
 let draft=null,saved='',capture=null,busy=false,listKey='',detail='';
 const node=id=>root.querySelector('#screen-'+id);
 const profiles=()=>service?.settings.gamepad?.profiles??[];
 const state=()=>pad?.selected?pad.selected.signature.id+(pad.profile?'（選択中）':'（未設定）')+(pad.problem?' ／ '+pad.problem:''):pad?.problem||'未選択・キーボード操作可能';
 function renderStatus(){for(const el of root.querySelectorAll('[data-pad-state]')){const v=state();if(el.textContent!==v)el.textContent=v;}}
 function renderDevices(){
  if(!pad)return;const k=JSON.stringify([pad.devices,pad.selected?.index]);if(k===listKey)return;listKey=k;
  for(const el of root.querySelectorAll('[data-pad-list]')){
   const previous=document.activeElement?.dataset.padIndex;
   el.replaceChildren(...pad.devices.map(d=>{const b=btn('padChoose',d.signature.id+'（'+(d.index+1)+'番・'+(d.signature.mapping||'非標準')+'・'+d.signature.buttonCount+'ボタン/'+d.signature.axisCount+'軸'+(pad.selected?.index===d.index?'・使用中':'')+'）');b.dataset.padIndex=d.index;return b;}));
   if(!pad.devices.length){const p=document.createElement('p');p.textContent='認識済みコントローラーがありません。';el.append(p);}
   if(!el.closest('[hidden]')&&previous!==undefined)el.querySelector('[data-pad-index="'+previous+'"]')?.focus();
  }
 }
 function renderEdit(){
  if(!draft)return;const prior=document.activeElement?.dataset;const restore=prior?.ctx&&prior?.key&&prior?.slot!==undefined?{action:prior.action,ctx:prior.ctx,key:prior.key,slot:prior.slot}:null;const section=node('PAD_EDIT'),target=section.querySelector('[data-pad-bindings]');target.replaceChildren();
  for(const ctx of ['game','menu']){
   const h=document.createElement('h2');h.textContent=ctx==='game'?'ゲーム操作':'メニュー操作';target.append(h);
   for(const k of Object.keys(DEFAULTS[ctx])){
    const row=document.createElement('div');row.className='pad-binding';const title=document.createElement('strong');title.textContent=LABELS[k];row.append(title);
    const list=draft[ctx][k];for(let i=0;i<Math.min(list.length+1,2);i++){
     const b=btn('padCapture',list[i]?tokenLabel(list[i]):'入力を追加');Object.assign(b.dataset,{ctx,key:k,slot:i});row.append(b);
     if(list[i]&&list.length>1){const del=btn('padRemove','削除');Object.assign(del.dataset,{ctx,key:k,slot:i});del.setAttribute('aria-label',LABELS[k]+'の'+tokenLabel(list[i])+'を削除');row.append(del);}
    }target.append(row);
   }
  }
  section.querySelector('[data-pad-detail]').textContent=detail||draft.signature.id+'：'+(draft.signature.mapping||'非標準')+'／'+(validProfile(draft)?'10操作設定済み':'未設定操作があります')+(!service?.writable&&!busy?'／保存先未確認・保存不可':'');
  target.setAttribute('aria-busy',String(busy));
  for(const b of target.querySelectorAll('button'))b.disabled=busy;
  section.querySelector('[data-action=back]').disabled=busy;
  section.querySelector('[data-action=padApply]').disabled=busy||!validProfile(draft)||!service?.writable;
  section.querySelector('[data-action=padReset]').disabled=busy||!service?.writable;
  if(restore&&!section.hidden)[...target.querySelectorAll('button')].find(b=>Object.entries(restore).every(([k,v])=>b.dataset[k]===v))?.focus();
 }
 function focusBinding(c){if(c)[...node('PAD_EDIT').querySelectorAll('[data-action=padCapture]')].find(b=>b.dataset.ctx===c.ctx&&b.dataset.key===c.key&&Number(b.dataset.slot)===c.slot)?.focus();}
 function refresh(){renderStatus();renderDevices();}
 function open(paused=false){draft=null;capture=null;detail='';refresh();show(paused?'PAD_PAUSE_SELECT':'PAD_SELECT');}
 function warning(message){
  if(busy&&message.startsWith('保存状態不明')){detail=message;node('PAD_EDIT').querySelector('[data-pad-detail]').textContent=detail;}
 }
 async function save(reset=false){
  if(busy||!service?.writable||!draft)return;
  busy=true;detail='保存中：完了を確認しています。';renderEdit();
  const sig=draft.signature;let failure=null;
  try{let next=profiles().filter(p=>signatureKey(p.signature)!==signatureKey(sig));
   if(!reset){if(!validProfile(draft))throw Error('全10操作を設定してください');next=[...next,draft];}
   await service.save({gamepad:{version:1,profiles:next}});draft=profileFor(sig,next)??emptyProfile(sig);saved=JSON.stringify(draft);detail=reset?'この機器の割当てを初期化しました。':'保存しました。';updated();
  }catch(e){detail=e.message||'保存中断';failure=detail;}
  finally{
   busy=false;renderEdit();
   if(current()==='PAD_EDIT'){
    const button=node('PAD_EDIT').querySelector('[data-action="'+(reset?'padReset':'padApply')+'"]');
    if(button&&!button.disabled)button.focus();else node('PAD_EDIT').querySelector('[data-action=back]')?.focus();
    if(failure)confirm({title:'保存できません',message:failure,onlyClose:true});
   }
  }
 }
 function handle(a,el,screen){
  if(!screen.startsWith('PAD_'))return false;if(busy)return true;
  if(a==='padChoose'&&['PAD_SELECT','PAD_PAUSE_SELECT'].includes(screen)){
   if(!pad.select(Number(el.dataset.padIndex),time()))return true;
   if(screen==='PAD_PAUSE_SELECT'){if(!pad.profile){detail='この機器は未設定です。タイトルの操作設定で割当てを保存してください。';confirm({title:'機器未設定',message:detail,onlyClose:true});return true;}show('PAD_PAUSE_NEUTRAL');return true;}
   draft=pad.profile?structuredClone(pad.profile):emptyProfile(pad.selected.signature);saved=JSON.stringify(draft);detail='';renderEdit();show('PAD_EDIT');return true;
  }
  if(screen==='PAD_EDIT'){
   if(a==='padCapture'){capture={ctx:el.dataset.ctx,key:el.dataset.key,slot:Number(el.dataset.slot),waiting:true};node('PAD_CAPTURE').querySelector('[data-pad-capture]').textContent='入力をすべて解除してください。';show('PAD_CAPTURE');return true;}
   if(a==='padRemove'){try{draft=editBinding(draft,el.dataset.ctx,el.dataset.key,Number(el.dataset.slot),null);detail='未保存の候補です。';}catch(e){detail=e.message;}renderEdit();return true;}
   if(a==='padApply'){save();return true;}
   if(a==='padReset'){confirm({title:'この機器の割当てを初期化しますか？',message:'キーボードと他機器の設定は変更しません。',onConfirm:()=>save(true)});return true;}
   if(a==='back'){const leave=()=>{draft=null;show('PAD_SELECT');};if(JSON.stringify(draft)!==saved)confirm({title:'未保存の変更を破棄しますか？',message:'保存済みの割当ては維持します。',onConfirm:leave});else leave();return true;}
  }
  if(a==='back'){
   if(screen==='PAD_CAPTURE'){const previous=capture;capture=null;renderEdit();show('PAD_EDIT');focusBinding(previous);}
   else if(screen==='PAD_SELECT')show('CONTROLS');
   else if(screen==='PAD_PAUSE_SELECT'||screen==='PAD_PAUSE_NEUTRAL')show('PAUSE');
   return true;
  }
  return true;
 }
 function frame(){
  if(busy||document.querySelector('#modal')?.open)return;
  const s=current();
  if(s==='PAD_PAUSE_NEUTRAL'){if(!pad.selected)show('PAD_PAUSE_SELECT');else if(pad.isNeutral())show('PAUSE');return;}
  if(!['PAD_CAPTURE','PAD_EDIT'].includes(s)||!draft)return;
  if(!pad.selected||signatureKey(pad.selected.signature)!==signatureKey(draft.signature)){capture=null;draft=null;show('PAD_SELECT');return;}
  if(s!=='PAD_CAPTURE'||!capture||!pad.values.size)return;
  const msg=node(s).querySelector('[data-pad-capture]');
  const previous=capture,result=captureStep(capture,draft,pad.values);
  if(!result)return;
  capture=result.capture;draft=result.draft;
  if(result.accepted){detail='未保存の候補です。';renderEdit();show('PAD_EDIT');focusBinding(previous);}
  else msg.textContent=result.message;
 }
 return {open,handle,refresh,frame,warning,get busy(){return busy;},get capturing(){return !!capture;}};
}
