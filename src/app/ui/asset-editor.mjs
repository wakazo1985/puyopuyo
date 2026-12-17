import {AssetDraft,IDS,standard} from '../assets/draft.mjs';
import {typeOf,MiB} from '../assets/validate.mjs';
import {SLOTS} from './flow.mjs';
import {COLORS} from '../assets/resolve.mjs';
import {SE} from '../audio/se.mjs';
import {BGM} from '../audio/bgm.mjs';
import {batchRows} from './asset-batch.mjs';
export const GROUPS={IMAGES:'puyo.color.',CHAIN:'chain.',NORMAL:'se.',BGM:'bgm.'};
const color=id=>Object.keys(COLORS).find(c=>COLORS[c].id===id);
const stockPath=id=>COLORS[color(id)]?.path??SE[id]??BGM[id]?.[0];
const formatOf=id=>id.startsWith('bgm.')?'ogg':'wav';
const label=id=>SLOTS.find(s=>s.id===id)?.role??id;
const urlFor=path=>new URL('../../'+path,import.meta.url).href;
const text=(el,value)=>{el.textContent=value;};
export function editorMarkup(batch=false){
 return '<p>利用権限のあるローカル素材のみ使用してください。外部送信は行いません。</p><p data-current></p><label>ファイル選択 <input data-file type="file" '+(batch?'multiple':'')+'></label><div data-drop tabindex="0">ここにファイルをドロップ</div><div data-rows></div><label '+(batch?'hidden':'')+'>素材設定 <select data-mode></select></label><label '+(!batch?'hidden':'')+'>試聴・画像確認対象 <select data-preview-id></select></label><div data-preview><img data-image hidden alt="素材プレビュー"><p data-meta></p></div><p data-message role="status"></p><div class="asset-actions"><button data-editor="validate" '+(!batch?'hidden':'')+'>割当てを検証</button><button data-editor="preview">確認・試聴</button><button data-editor="stop">停止</button><button data-editor="apply">適用（保存）</button><button data-editor="reset">標準へ戻す</button><button data-editor="cancel">取消・戻る</button></div>';
}
function release(resource){if(!resource)return;resource.h?.stop();resource.h?.unload();if(resource.image)resource.image.removeAttribute('src');if(resource.url)URL.revokeObjectURL(resource.url);}
async function loadHowl(audio,url,format,gain,signal){
 let h,timer;
 try{
  await new Promise((resolve,reject)=>{
   let settled=false;
   const finish=error=>{if(settled)return;settled=true;clearTimeout(timer);signal?.removeEventListener('abort',abort);if(error){h?.stop();h?.unload();h=null;reject(error);}else resolve();};
   const abort=()=>finish(Error('試聴取消'));
   if(signal?.aborted){abort();return;}
   signal?.addEventListener('abort',abort,{once:true});
   timer=setTimeout(()=>finish(Error('音声読込タイムアウト')),10000);
   try{h=new audio.Howl({src:[url],format:[format],preload:false,volume:gain,onload:()=>finish(),onloaderror:()=>finish(Error('音声読込失敗'))});h.load();}catch(e){finish(e);}
  });return h;
 }catch(e){clearTimeout(timer);h?.unload();throw e;}
}
// Only prepared resources enter the active stores after a real commit response.
export class AssetRuntime{
 constructor(audio,images){this.audio=audio;this.images=images;this.resources=new Map();}
 async prepare(entries){
  const staged=new Map();
  try{for(const [id,r] of entries){if(r.mode!=='custom')continue;const url=URL.createObjectURL(r.blob),item={url};staged.set(id,item);
    if(typeOf(id)==='image'){item.image=new Image();item.image.src=url;await item.image.decode();}
    else if(typeOf(id)==='se'){item.h=await loadHowl(this.audio,url,r.format,.15*this.audio.se/Math.max(1,r.peak||1));item.h.assetGain=1/Math.max(1,r.peak||1);}
   }return staged;}catch(e){for(const item of staged.values())release(item);throw e;}
 }
 discard(staged){if(staged)for(const item of staged.values())release(item);}
 activate(entries,staged){
  for(const [id,r] of entries){const next=staged.get(id),old=this.resources.get(id);
   if(typeOf(id)==='image'){if(next)this.images.set(color(id),next.image);else this.images.reset(color(id));}
   else if(typeOf(id)==='bgm')this.audio.music.setMode(id,r.mode,next?{url:next.url,format:r.format,gain:1/Math.max(1,r.peak||1)}:undefined);
   else{for(const v of [...this.audio.active.values()])if(v.slot===id)this.audio.stopVoice(v);this.audio.custom.delete(id);this.audio.setMode(id,r.mode,next?.h);}
   if(next)this.resources.set(id,next);else this.resources.delete(id);release(old);
  }
 }
}
export function mountAssetEditor(root,{audio,images,show,confirm,commit=null,canCommit=()=>true}){
 const runtime=new AssetRuntime(audio,images);
 const draft=new AssetDraft({commit,prepare:e=>runtime.prepare(e),discard:x=>runtime.discard(x),onCommitted:(e,x)=>runtime.activate(e,x)});
 let section=null,group=null,id=null,batch=false,assignment=()=>[],generation=0,preview=null,previewURL=null,previewKind=null,previewAbort=null;
 function msg(m){if(section)text(section.querySelector('[data-message]'),m);}
 function failure(error,target){if(!section)return;const message=String(error?.message??error);msg(message);update();const origin=section.querySelector(target);if(origin&&!origin.disabled)origin.focus();confirm({title:'素材を反映できません',message:message+'。保存済みの素材は変更していません。',onlyClose:true});}
 function stop(){generation++;previewAbort?.abort();previewAbort=null;if(preview){preview.stop();preview.unload();preview=null;}if(previewURL){if(section)section.querySelector('[data-image]').removeAttribute('src');URL.revokeObjectURL(previewURL);previewURL=null;}if(previewKind==='bgm')audio.music?.endPreview();previewKind=null;if(section)section.querySelector('[data-image]').hidden=true;}
 function leave(){if(draft.busy)return false;stop();draft.cancel();section=null;return true;}
 function update(){if(!section)return;const selected=batch?section.querySelector('[data-preview-id]').value:id,r=draft.pending.get(selected);
  text(section.querySelector('[data-meta]'),r?r.displayName+' / '+r.mode+(r.bytes?' / '+r.bytes+' bytes':''):'候補なし');section.querySelector('[data-editor=apply]').disabled=!draft.pending.size||draft.busy||!canCommit();section.querySelector('[data-editor=reset]').disabled=draft.busy||!canCommit();
  section.querySelector('[data-editor=preview]').disabled=!selected||draft.busy;
  section.querySelectorAll('[data-file],[data-mode],[data-preview-id],[data-rows] select,[data-editor=validate],[data-editor=stop],[data-editor=cancel]').forEach(el=>el.disabled=draft.busy);
 }
 function updateLists(){for(const li of root.querySelectorAll('[data-slot-row]')){const r=draft.current.get(li.dataset.slotRow)??standard();text(li.querySelector('[data-asset-state]'),r.displayName+'（'+r.mode+'）');}}
 function open(g,slot=null){
  if(!leave())return;group=g;id=slot;batch=!slot;const name=(batch?'BATCH_':'EDIT_')+(g==='IMAGES'?'IMAGE':g);
  section=root.querySelector('#screen-'+name);section.querySelector('[data-file]').value='';section.querySelector('[data-file]').accept=g==='IMAGES'?'.png,image/png':'.wav,.mp3,.ogg,audio/wav,audio/mpeg,audio/ogg';
  section.querySelector('[data-rows]').replaceChildren();assignment=()=>[];const ids=IDS.filter(x=>x.startsWith(GROUPS[g]));
  const m=section.querySelector('[data-mode]');m.replaceChildren(...(g==='IMAGES'?['standard','custom']:g==='CHAIN'?['standard','custom','common','silent']:['standard','custom','silent']).map(x=>new Option(({standard:'標準',custom:'カスタム',common:'共通',silent:'無音'})[x],x)));m.value='custom';
  const sel=section.querySelector('[data-preview-id]');sel.replaceChildren(...ids.map(x=>new Option(label(x),x)));
  text(section.querySelector('[data-current]'),batch?'各ファイルの対象IDを明示してください。':label(id)+'：'+(draft.current.get(id)??standard()).displayName);
  msg('候補は保存成功まで反映されません。');update();show(name);
 }
 async function selectFiles(files){
  if(!section||draft.busy)return;stop();draft.cancel();update();const token=generation;
  try{if(batch){assignment=batchRows(section.querySelector('[data-rows]'),files,IDS.filter(x=>x.startsWith(GROUPS[group])),()=>{stop();draft.cancel();update();});msg('対象IDを選択後、割当てを検証してください。');}
   else if(files[0]){section.querySelector('[data-mode]').value='custom';msg('検証中');if(await draft.select(id,files[0])&&token===generation)msg('候補の検証が完了しました。');}
  }catch(e){if(token===generation)failure(e,'[data-file]');}if(token===generation)update();
 }
 async function validateBatch(){stop();draft.cancel();update();const token=generation;try{msg('検証中');if(await draft.batch(assignment())&&token===generation)msg('全候補を検証しました。');}catch(e){if(token===generation)failure(e,'[data-editor=validate]');}if(token===generation)update();}
 async function audition(){
  if(!section)return;stop();const token=generation,slot=batch?section.querySelector('[data-preview-id]').value:id,r=draft.pending.get(slot)??draft.current.get(slot)??standard(),kind=typeOf(slot);
  if(r.mode==='silent'){msg('無音設定');return;}
  let path=r.mode==='common'?stockPath('se.clear'):stockPath(slot),format=r.mode==='custom'?r.format:formatOf(slot),url=r.mode==='custom'?URL.createObjectURL(r.blob):urlFor(path);
  if(r.mode==='custom')previewURL=url;
  if(kind==='image'){const img=section.querySelector('[data-image]');img.src=url;img.hidden=false;msg('画像プレビュー');return;}
  const controller=new AbortController();previewAbort=controller;previewKind=kind;audio.stopAll();if(kind==='bgm')audio.music?.beginPreview();
  try{if(audio.state!=='UNLOCKED'&&!await audio.unlock())throw Error('音声許可を再試行してください');if(token!==generation)return;
   let h;try{h=await loadHowl(audio,url,format,(kind==='bgm'?.35*audio.bgm:.15*audio.se)/Math.max(1,r.peak||1),controller.signal);}
   catch(e){if(r.mode!=='custom'&&kind==='bgm'&&token===generation)h=await loadHowl(audio,urlFor(BGM[slot][1]),'wav',.35*audio.bgm,controller.signal);else throw e;}
   if(token!==generation){h?.unload();return;}previewAbort=null;preview=h;h.once('end',()=>{if(token===generation){stop();msg('試聴終了');}});h.once('playerror',()=>{if(token===generation){stop();failure('試聴できません。再試行してください。','[data-editor=preview]');}});h.play();msg('試聴中');
  }catch(e){if(token===generation){stop();failure(e,'[data-editor=preview]');}}
 }
 async function apply(action='apply'){if(!section)return;stop();try{msg('保存処理中');const pending=draft.apply();update();if(await pending){updateLists();const g=group;leave();show(g);}}catch(e){failure(e,'[data-editor='+action+']');}}
 function reset(ids){confirm({title:'標準素材へ戻しますか？',message:'指定した素材だけを標準へ戻します。',onConfirm:()=>{stop();draft.modes(ids,'standard');update();apply('reset');}});}
 root.addEventListener('change',e=>{if(!section||draft.busy||!section.contains(e.target))return;if(e.target.matches('[data-file]'))selectFiles([...e.target.files]);else if(e.target.matches('[data-mode]')){stop();draft.cancel();if(e.target.value!=='custom')draft.modes([id],e.target.value);update();}else if(e.target.matches('[data-preview-id]'))stop();});
 root.addEventListener('dragover',e=>{if(section&&e.target.closest('[data-drop]'))e.preventDefault();});
 root.addEventListener('drop',e=>{if(section&&e.target.closest('[data-drop]')){e.preventDefault();selectFiles([...e.dataTransfer.files]);}});
 root.addEventListener('click',e=>{const el=e.target.closest('[data-editor]');if(!el||!section||draft.busy||!section.contains(el))return;switch(el.dataset.editor){case'cancel':{const g=group;if(leave())show(g);break;}case'validate':validateBatch();break;case'preview':audition();break;case'stop':stop();msg('停止しました。');break;case'apply':apply();break;case'reset':reset(batch?IDS.filter(x=>x.startsWith(GROUPS[group])):[id]);break;}});
 window.addEventListener('blur',stop);document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});
 updateLists();return {open,leave,stop,reset,updateLists,draft,runtime,get active(){return !!section;},back(){const g=group;if(leave())show(g);}};
}
