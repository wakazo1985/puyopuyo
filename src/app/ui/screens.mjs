// Adapted NEON-RUSH Menu.show/hideAll/delegation; one visible DOM screen.
// Jeweled title/result centered action layout, no upstream branding or leaderboard.
import {FLOW,SLOTS,destination} from './flow.mjs';
import {initialFocus,bindMenu,moveFocus} from './navigation.mjs';
import {mountGamepadSettings,padLabels,padMarkup} from './gamepad-settings.mjs';
import {modal} from './dialog.mjs';
import {keyText,keyRows,keyLabel,LABELS} from './help.mjs';
import {tokenLabel} from '../input/gamepad-profile.mjs';
import {ACTIVE} from '../core/session.mjs';
import {ImageStore} from '../assets/resolve.mjs';
import {drawBoard} from '../render/board.mjs';
import {mountAssetEditor,editorMarkup,GROUPS} from './asset-editor.mjs';
import {mountSettings,volumeMarkup,displayMarkup} from './settings-save.mjs';
const labels={...padLabels,TITLE:'連鎖パズル',HELP:'遊び方',CREDITS:'クレジット',SETTINGS:'設定',AUDIO:'音声',IMAGES:'画像',CONTROLS:'操作',DISPLAY:'表示',STORAGE:'保存',CHAIN:'連鎖SE',NORMAL:'通常SE',BGM:'BGM',VOLUME:'音量',PAUSE:'ポーズ',RESULT:'ゲームオーバー'};
const btn=(id,label,disabled=false)=>'<button type="button" data-action="'+id+'"'+(disabled?' disabled':'')+'>'+label+'</button>';
const back=btn('back','戻る');
const future='<p class="pending">この機能は後続工程で実装します。現在は変更・保存できません。</p>';
const categories={SETTINGS:[['audio','音声'],['images','画像'],['controls','操作'],['display','表示'],['storage','保存']],AUDIO:[['volume','音量'],['chain','連鎖SE（19種類）'],['normal','通常SE（11種類）'],['bgm','BGM（3種類）']]};
const section=(id,body)=>'<section class="screen" id="screen-'+id+'" hidden aria-labelledby="heading-'+id+'"><h1 id="heading-'+id+'">'+labels[id]+'</h1>'+body+'</section>';
const listSlots=(prefix)=>SLOTS.filter(s=>s.id.startsWith(prefix)).map(s=>'<li data-slot-row="'+s.id+'"><span>'+s.id+' — '+s.role+' <small data-asset-state></small></span><button data-action="select" data-slot="'+s.id+'">変更</button></li>').join('');
export function mountScreens(root,rt,{notices='./THIRD_PARTY_NOTICES.md',audio,assetCommit=null,settingsService=null,pad=null}={}){
 let current='BOOT',best=0,last=null,starting=false;const dialog=document.querySelector('#modal');
 root.innerHTML=section('TITLE','<p>最高点 <output data-best>0</output></p><div class="menu">'+btn('start','ゲーム開始')+btn('help','遊び方')+btn('settings','設定')+btn('credits','クレジット')+'</div>')+
 section('HELP','<p>同じ色のぷよを上下左右に4個以上つなげると消えます。消去後の落下で続けて消えると連鎖します。</p><p>軸ぷよを中心に子ぷよが回転します。3列目の出現位置がふさがるとゲームオーバーです。</p><h2>キーボード操作</h2><p data-keys></p><p data-menu-keys></p><h2>コントローラー操作</h2><p data-pad-keys></p><p data-pad-menu-keys></p><p>設定 → 操作 → コントローラー設定で接続機器を選び、割当てを適用できます。</p><h2>画像・音声の差し替え</h2><p>設定 → 画像、または設定 → 音声 → 連鎖SE・通常SE・BGMから対象を選び、ファイルを選択してプレビューや試聴を確認し、適用（保存）します。複数割当ても可能です。</p><p>設定・素材・最高点はこのブラウザ内に保存されます。別の端末には同期されません。設定 → 保存から個別の初期化を選択できます。</p>'+back)+
 section('CREDITS','<p>連鎖パズル（仮称）／独自制作。公式ゲーム素材は使用しません。</p><p><a href="'+notices+'" target="_blank" rel="noopener">使用コード・ライセンス全文</a></p>'+back)+
 Object.entries(categories).map(([id,items])=>section(id,'<div class="menu">'+items.map(([a,l])=>btn(a,l)).join('')+back+'</div>')).join('')+
 [['IMAGES','puyo.color.'],['CHAIN','chain.'],['NORMAL','se.'],['BGM','bgm.']].map(([id,prefix])=>section(id,'<ul class="slot-list">'+listSlots(prefix)+'</ul>'+btn('batch','一括割当て')+btn('resetGroup','分類を標準へ戻す')+back)).join('')+
 Object.keys(GROUPS).flatMap(g=>[false,true].map(batch=>{const id=(batch?'BATCH_':'EDIT_')+(g==='IMAGES'?'IMAGE':g);labels[id]=(batch?'一括割当て':'素材変更')+'｜'+labels[g];return section(id,editorMarkup(batch));})).join('')+
 section('VOLUME',volumeMarkup+btn('apply','適用（保存）',!settingsService)+back)+
 section('CONTROLS','<div id="key-list"></div><p data-capture role="status"></p><button data-action="cancelKey" data-cancel-key hidden>捕捉取消</button><button data-action="saveKeys" data-save-keys hidden>適用（保存）</button>'+btn('pad','コントローラー設定',!pad)+btn('reset','キー初期化',!settingsService)+back)+
 Object.entries(padMarkup).map(([id,markup])=>section(id,markup)).join('')+
 section('DISPLAY',displayMarkup+btn('apply','適用（保存）',!settingsService)+back)+
 section('STORAGE','<p data-storage-size>使用量：未取得（上限64 MiB）。</p><p>ブラウザ内保存。自動バックアップ・別端末同期なし。ブラウザデータの削除で設定・最高点を失います。原本を別フォルダに保管し、割当て名・設定値を控えてください。</p>'+btn('resetAssets','素材全初期化')+btn('resetSettings','設定全初期化',!settingsService)+btn('resetRecord','記録初期化',!settingsService)+'<button data-action="resetUnknown" hidden>未知版の全データ初期化</button>'+back)+
 '<section class="screen play" id="screen-PLAY" hidden aria-label="プレイ"><div id="game-input" tabindex="0" aria-label="ゲーム入力領域"><div class="hud"><div>得点 <output id="score">0</output></div><div>最高点 <output data-best>0</output></div><div>NEXT <span id="next" class="sr-only">—</span><canvas id="next-canvas" aria-label="次の組"></canvas></div><div>連鎖 <output id="chain">0</output></div></div><canvas id="board" role="img" aria-label="6列12段の盤面"></canvas><div class="play-status"><div id="ready-message"></div><p id="effect-message" aria-live="off"></p></div><p id="image-warning" role="status"></p></div><button id="pause-button" data-action="pause">ポーズ</button><p data-keys></p></section>'+
 section('PAUSE','<p id="pause-reason">ゲームを停止しています。</p><div class="menu">'+btn('resume','再開')+btn('retry','再挑戦')+btn('title','タイトルへ')+btn('pad','使用機器を選ぶ',!pad)+'</div>')+
 section('RESULT','<p>得点 <output id="result-score">0</output></p><p>最高点 <output data-best>0</output></p><p>最高点はブラウザ内に保存されます。</p><div class="menu">'+btn('retry','再挑戦')+btn('title','タイトルへ戻る')+'</div>');
 const board=root.querySelector('#board'),nextCanvas=root.querySelector('#next-canvas');const store=new ImageStore({onWarning:m=>{const el=root.querySelector('#image-warning');el.textContent+=(el.textContent?' ／ ':'')+m;}});let renderOptions={marks:true,reduced:false};store.load();
 const canSave=()=>!settingsService||settingsService.ready&&settingsService.storage.available&&!settingsService.storage.readOnly;
 const editor=mountAssetEditor(root,{audio,images:store,show,confirm:options=>modal(dialog,options),commit:assetCommit,canCommit:canSave});
 const settingUI=mountSettings(root,settingsService,{confirm:o=>modal(dialog,o),show,updateKeys,onError:message=>modal(dialog,{title:'保存できません',message,onlyClose:true})});
 const padUI=mountGamepadSettings(root,pad,settingsService,{show,current:()=>current,confirm:o=>modal(dialog,o),updated:()=>refreshPad()});
 function refreshPad(){padUI.refresh();const describe=ctx=>pad?.profile?Object.entries(pad.profile[ctx]).map(([k,v])=>LABELS[k]+' '+v.map(tokenLabel).join(' / ')).join(' ／ '):'';for(const el of root.querySelectorAll('[data-pad-keys]'))el.textContent=describe('game')||'コントローラー未設定';for(const el of root.querySelectorAll('[data-pad-menu-keys]'))el.textContent=describe('menu');}
 function updateKeys(){for(const el of root.querySelectorAll('[data-keys]'))el.textContent=keyText(rt.mapping);for(const el of root.querySelectorAll('[data-menu-keys]'))el.textContent=keyRows(rt.mapping).filter(r=>r.ctx==='menu').map(r=>r.label+' '+keyLabel(r.code)).join(' ／ ');root.querySelector('#key-list').replaceChildren(...keyRows(rt.mapping).map(r=>{const el=document.createElement('p');el.textContent=r.label+'：';const b=document.createElement('button');b.dataset.action='capture';b.dataset.ctx=r.ctx;b.dataset.keyAction=r.k;b.textContent=r.code;b.disabled=!settingsService?.writable;el.append(b);return el;}));}
 function show(name,{focus=true}={}){
  if(editor.active&&!/^(EDIT|BATCH)_/.test(name))editor.leave();
  const target=name==='READY'?'PLAY':name;const section=root.querySelector('#screen-'+target);if(!section)throw Error('screen unavailable '+name);
  // Mark state before changing focus to avoid a false play focus-loss pause.
  if(current==='CONTROLS'&&name!==current)settingUI.cancel();
  current=name;root.dataset.screen=name;
  if(['CONTROLS','VOLUME','DISPLAY'].includes(name))settingUI.refresh();
  if(name==='STORAGE')refreshStorage();
  for(const el of root.querySelectorAll('.screen'))el.hidden=el!==section;
  if(focus){if(target==='PLAY')root.querySelector('#game-input').focus();else initialFocus(section);}
 }
 function refreshStorage(){if(!settingsService)return;const db=settingsService.storage;root.querySelector('[data-storage-size]').textContent='使用量：'+(editor.draft.current.size?[...editor.draft.current.values()].reduce((n,r)=>n+(r.bytes||0),0):0)+' bytes（上限64 MiB）';root.querySelectorAll('[data-action=resetGroup],[data-action=resetAssets]').forEach(b=>b.disabled=!canSave());const unknown=root.querySelector('[data-action=resetUnknown]');unknown.hidden=!db.readOnly;unknown.disabled=!settingsService.ready||!db.available||!db.readOnly;}
 function refreshBest(){for(const el of root.querySelectorAll('[data-best]'))el.textContent=String(best);}
 function sync(s,{preserveFocus=false}={}){last=s;const target=ACTIVE.has(s.state)?(s.state==='READY'?'READY':'PLAY'):s.state;
  if(s.state==='RESULT'&&!settingsService)best=Math.max(best,s.score);
  refreshBest();
  const input=root.querySelector('#game-input');input.dataset.state=s.state;input.dataset.tick=String(s.tick);input.dataset.pose=s.pair?[s.pair.x,s.pair.y,s.pair.r].join(','):'';
  if(ACTIVE.has(s.state)||s.state==='PAUSE'){
   root.querySelector('#score').textContent=String(s.score);root.querySelector('#next').textContent=s.next??'—';root.querySelector('#chain').textContent=String(s.chain);root.querySelector('#ready-message').textContent=s.state==='READY'?'準備中':'';
   const effect=drawBoard(board,nextCanvas,s,store,renderOptions);root.querySelector('#effect-message').textContent=effect.allClear?'全消し！':s.chain?s.chain+'連鎖':'';
  }
  if(s.state==='RESULT')root.querySelector('#result-score').textContent=String(s.score);
  if(s.state==='PAUSE'&&current.startsWith('PAD_PAUSE_'))return;
  if(s.state==='TITLE'&&(/^(EDIT|BATCH|PAD)_/.test(current)||['HELP','CREDITS','SETTINGS','AUDIO','IMAGES','CHAIN','NORMAL','BGM','VOLUME','CONTROLS','DISPLAY','STORAGE'].includes(current)))return;
  if(current!==target)show(target,{focus:!preserveFocus&&!(current==='READY'&&target==='PLAY')});
 }
 function error(){audio?.playSE('se.warning');modal(dialog,{title:'開始できません',message:'乱数シードの取得に失敗しました。現在の状態を維持します。',onlyClose:true});}
 function visiblePlayFits(){
  const play=root.querySelector('#screen-PLAY'),board=play.querySelector('#board'),hud=play.querySelector('.hud');
  const b=board.getBoundingClientRect(),p=play.getBoundingClientRect(),h=hud.getBoundingClientRect();
  const separated=h.right<=b.left+.5||h.bottom<=b.top+.5||b.right<=h.left+.5||b.bottom<=h.top+.5;
  return b.width>=119.9&&b.width<=240.1&&Math.abs(b.height-2*b.width)<1.1&&separated&&p.top>=-.5&&p.left>=-.5&&p.bottom<=window.innerHeight+.5&&p.right<=window.innerWidth+.5&&b.right<=window.innerWidth+.5&&h.right<=window.innerWidth+.5;
 }
 function layoutOK(){
  // Measure every permitted board size against the worst supported HUD text.
  // READY and chain share one persistent status row, so entering READY/PLAY
  // cannot add unbudgeted grid height after the start/resume probe.
  const play=root.querySelector('#screen-PLAY'),wasHidden=play.hidden,input=play.querySelector('#game-input'),board=play.querySelector('#board');
  const savedStyle=play.getAttribute('style'),previousWidth=board.style.width;
  const probes=[['#score','9007199254740991'],['[data-best]','9007199254740991'],['#chain','19'],['#ready-message','準備中'],['#effect-message','']];
  const original=probes.map(([selector,value])=>{const el=play.querySelector(selector);return {el,value,text:el.textContent};});
  let success=false;
  try{
   if(wasHidden){
    const rr=root.getBoundingClientRect();
    Object.assign(play.style,{visibility:'hidden',position:'fixed',top:Math.max(0,rr.top)+'px',left:rr.left+'px',width:rr.width+'px',margin:'0'});
    play.hidden=false;
   }
   for(const e of original)e.el.textContent=e.value;
   const css=getComputedStyle(input),inner=input.clientWidth-parseFloat(css.paddingLeft)-parseFloat(css.paddingRight);
   const compact=innerWidth<568,gap=parseFloat(css.columnGap)||0;
   const max=Math.floor(Math.min(240,inner-(compact?0:160+gap)));
   // Binary search using measured geometry rather than subtracting an
   // estimated fixed height (wide HUD wrapping changes with board width).
   let lo=120,hi=max,bestSize=0;
   while(lo<=hi){const width=Math.floor((lo+hi)/2);board.style.width=width+'px';if(visiblePlayFits()){bestSize=width;lo=width+1;}else hi=width-1;}
   if(bestSize<120)return false;
   board.style.width=bestSize+'px';success=true;return true;
  }finally{
   for(const e of original)e.el.textContent=e.text;
   if(!success)board.style.width=previousWidth;
   if(wasHidden){play.hidden=true;if(savedStyle===null)play.removeAttribute('style');else play.setAttribute('style',savedStyle);}
  }
 }
 function ensurePlayFits(){
  if(!ACTIVE.has(rt.session.state)||!['READY','PLAY'].includes(current)||visiblePlayFits())return;
  if(!layoutOK()&&rt.pause(true))root.querySelector('#pause-reason').textContent='ウィンドウを広げてから再開してください。';
 }
 function layoutError(){audio?.playSE('se.warning');modal(dialog,{title:'ウィンドウを広げてください',message:'盤面と操作情報を表示できる大きさに調整してから開始・再開してください。',onlyClose:true});}
 async function start(){if(starting)return;window.scrollTo(0,0);if(!layoutOK()){layoutError();return;}starting=true;try{if(settingsService)await settingsService.begin();if(!rt.start())error();}finally{starting=false;}}
 function action(a,el){
  if(dialog.open||settingUI.saving||editor.draft.busy||padUI.busy||starting)return;
  if(pad&&a==='pad'&&['CONTROLS','PAUSE'].includes(current)){padUI.open(current==='PAUSE');return;}
  if(pad&&padUI.handle(a,el,current))return;
  if(settingUI.handle(a,el,current))return;
  if(editor.active&&a==='back'){editor.back();return;}
  if(GROUPS[current]&&a==='select'&&el?.dataset.slot){editor.open(current,el.dataset.slot);return;}
  if(GROUPS[current]&&a==='batch'){editor.open(current);return;}
  if(GROUPS[current]&&a==='resetGroup'){const g=current;editor.open(g);editor.reset(SLOTS.filter(x=>x.id.startsWith(GROUPS[g])).map(x=>x.id));return;}
  if(current==='STORAGE'&&a==='resetAssets'){modal(dialog,{title:'全素材を標準へ戻しますか？',message:'他の設定や最高点は変更しません。',onConfirm:async()=>{
    const controls=[...root.querySelectorAll('#screen-STORAGE button')].map(b=>[b,b.disabled]);let failure=null;
    root.dataset.saving='true';for(const [b] of controls)b.disabled=true;
    try{editor.draft.modes(SLOTS.map(s=>s.id),'standard');await editor.draft.apply();editor.updateLists();}catch(e){failure=e;}finally{for(const [b,disabled] of controls)b.disabled=disabled;delete root.dataset.saving;refreshStorage();el?.focus();}
    if(failure)modal(dialog,{title:'保存できません',message:failure.message,onlyClose:true});
  }});return;}
  if(a==='pause'&&['READY','PLAY'].includes(current)){rt.pause();return;}
  if(current==='PAUSE'){
   if(a==='resume'){window.scrollTo(0,0);if(!layoutOK()){layoutError();return;}rt.resume();audio?.playSE('se.menu.select');return;}
   if(a==='retry'||a==='title'){modal(dialog,{title:a==='retry'?'再挑戦しますか？':'タイトルへ戻りますか？',message:'現在のプレイ内容は破棄されます。',confirm:a==='retry'?'再挑戦':'タイトルへ',onConfirm:()=>a==='retry'?start():rt.title(),onCancel:()=>audio?.playSE('se.menu.cancel')});return;}
  }
  if(current==='RESULT'&&a==='retry'){start();return;}if(current==='RESULT'&&a==='title'){rt.title();return;}
  if(current==='TITLE'&&a==='start'){start();return;}
  const to=FLOW[current]?.[a];if(to&&root.querySelector('#screen-'+to)){audio?.playSE(a==='back'?'se.menu.cancel':'se.menu.select');show(destination(current,a));}
 }
 root.addEventListener('click',e=>{const el=e.target.closest('button[data-action]');if(el&&!el.disabled)action(el.dataset.action,el);});
 window.addEventListener('keydown',e=>{if(current==='PAD_CAPTURE'&&!dialog.open&&e.code==='Escape'){e.preventDefault();e.stopImmediatePropagation();action('back');}},true);
 bindMenu(root,rt.mapping,()=>!dialog.open&&!settingUI.capturing&&!settingUI.saving&&!padUI.capturing&&!ACTIVE.has(rt.session.state),()=>{if(current==='PAUSE')action('resume');else action('back');});
 window.addEventListener('resize',ensurePlayFits);
 // A warning, number wrap or asynchronous notice can change layout without a viewport resize.
 let geometryFrame=0;
 if(typeof ResizeObserver==='function'){const observer=new ResizeObserver(()=>{if(!geometryFrame)geometryFrame=requestAnimationFrame(()=>{geometryFrame=0;ensurePlayFits();});});observer.observe(document.body);observer.observe(root.querySelector('#screen-PLAY'));}
 function padContext(){if(root.inert||settingUI.saving||editor.draft.busy||padUI.busy||settingUI.capturing||padUI.capturing||current==='PAD_PAUSE_NEUTRAL')return 'off';return ACTIVE.has(rt.session.state)?'game':'menu';}
 function padMenu(a){const target=dialog.open?dialog:root;if(a==='previous'||a==='next'){moveFocus(target,a==='previous'?-1:1);return;}if(a==='back'&&dialog.open){dialog.querySelector('[data-no]')?.click();return;}if(a==='back'){action(current==='PAUSE'?'resume':'back');return;}if(a==='confirm'&&target.contains(document.activeElement))document.activeElement.click();}
 updateKeys();refreshPad();show('TITLE');return {sync,action,show,padContext,padMenu,padFrame:()=>padUI.frame(),padChanged:refreshPad,padWarning:message=>padUI.warning(message),padScope:()=>current+':'+(dialog.open?'dialog':'screen'),get current(){return current;},updateKeys,images:store,assets:editor,refreshSettings:()=>{updateKeys();settingUI.refresh();refreshStorage();},setBest(score){best=score;refreshBest();},setRenderOptions(options){renderOptions={...renderOptions,...options};}};
}
