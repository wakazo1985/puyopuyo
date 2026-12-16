// Adapted NEON-RUSH Menu.show/hideAll/delegation; one visible DOM screen.
// Jeweled title/result centered action layout, no upstream branding or leaderboard.
import {FLOW,SLOTS,destination} from './flow.mjs';
import {initialFocus,bindMenu} from './navigation.mjs';
import {modal} from './dialog.mjs';
import {keyText,keyRows} from './help.mjs';
import {ACTIVE} from '../core/session.mjs';
import {ImageStore} from '../assets/resolve.mjs';
import {drawBoard} from '../render/board.mjs';
import {mountAssetEditor,editorMarkup,GROUPS} from './asset-editor.mjs';
const labels={TITLE:'連鎖パズル',HELP:'遊び方',CREDITS:'クレジット',SETTINGS:'設定',AUDIO:'音声',IMAGES:'画像',CONTROLS:'操作',DISPLAY:'表示',STORAGE:'保存',CHAIN:'連鎖SE',NORMAL:'通常SE',BGM:'BGM',VOLUME:'音量',PAUSE:'ポーズ',RESULT:'ゲームオーバー'};
const btn=(id,label,disabled=false)=>'<button type="button" data-action="'+id+'"'+(disabled?' disabled':'')+'>'+label+'</button>';
const back=btn('back','戻る');
const future='<p class="pending">この機能は後続工程で実装します。現在は変更・保存できません。</p>';
const categories={SETTINGS:[['audio','音声'],['images','画像'],['controls','操作'],['display','表示'],['storage','保存']],AUDIO:[['volume','音量'],['chain','連鎖SE（19種類）'],['normal','通常SE（11種類）'],['bgm','BGM（3種類）']]};
const section=(id,body)=>'<section class="screen" id="screen-'+id+'" hidden aria-labelledby="heading-'+id+'"><h1 id="heading-'+id+'">'+labels[id]+'</h1>'+body+'</section>';
const listSlots=(prefix)=>SLOTS.filter(s=>s.id.startsWith(prefix)).map(s=>'<li data-slot-row="'+s.id+'"><span>'+s.id+' — '+s.role+' <small data-asset-state></small></span><button data-action="select" data-slot="'+s.id+'">変更</button></li>').join('');
export function mountScreens(root,rt,{notices='./THIRD_PARTY_NOTICES.md',audio,assetCommit=null}={}){
 let current='BOOT',best=0,last=null;const dialog=document.querySelector('#modal');
 root.innerHTML=section('TITLE','<p>最高点 <output data-best>0</output></p><div class="menu">'+btn('start','ゲーム開始')+btn('help','遊び方')+btn('settings','設定')+btn('credits','クレジット')+'</div>')+
 section('HELP','<p>同じ色のぷよを上下左右に4個以上つなげると消えます。消去後の落下で続けて消えると連鎖します。</p><p>軸ぷよを中心に子ぷよが回転します。3列目の出現位置がふさがるとゲームオーバーです。</p><p data-keys></p><p>コントローラー・素材差し替え・保存は後続実装です。</p>'+back)+
 section('CREDITS','<p>連鎖パズル（仮称）／独自制作。公式ゲーム素材は使用しません。</p><p><a href="'+notices+'" target="_blank" rel="noopener">使用コード・ライセンス全文</a></p>'+back)+
 Object.entries(categories).map(([id,items])=>section(id,'<div class="menu">'+items.map(([a,l])=>btn(a,l)).join('')+back+'</div>')).join('')+
 [['IMAGES','puyo.color.'],['CHAIN','chain.'],['NORMAL','se.'],['BGM','bgm.']].map(([id,prefix])=>section(id,'<ul class="slot-list">'+listSlots(prefix)+'</ul>'+btn('batch','一括割当て')+btn('resetGroup','分類を標準へ戻す')+back)).join('')+
 Object.keys(GROUPS).flatMap(g=>[false,true].map(batch=>{const id=(batch?'BATCH_':'EDIT_')+(g==='IMAGES'?'IMAGE':g);labels[id]=(batch?'一括割当て':'素材変更')+'｜'+labels[g];return section(id,editorMarkup(batch));})).join('')+
 section('VOLUME',future+'<p>全体／BGM／SE 音量、ミュート</p>'+btn('apply','適用（保存）',true)+back)+
 section('CONTROLS',future+'<div id="key-list"></div>'+btn('pad','コントローラー設定',true)+btn('reset','キー初期化',true)+back)+
 section('DISPLAY',future+'<p>色識別記号／演出軽減／文字倍率 100・125・150%</p>'+btn('apply','適用（保存）',true)+back)+
 section('STORAGE',future+'<p>使用量：未取得（上限64 MiB）。ブラウザ内保存・別端末非同期。</p><p>ブラウザデータの削除で失われます。バックアップは後続の説明を参照。</p>'+btn('resetAssets','素材全初期化')+btn('resetSettings','設定全初期化',true)+btn('resetRecord','記録初期化',true)+back)+
 '<section class="screen play" id="screen-PLAY" hidden aria-label="プレイ"><div id="game-input" tabindex="0" aria-label="ゲーム入力領域"><div class="hud"><div>得点 <output id="score">0</output></div><div>最高点 <output data-best>0</output></div><div>NEXT <span id="next" class="sr-only">—</span><canvas id="next-canvas" aria-label="次の組"></canvas></div><div>連鎖 <output id="chain">0</output></div></div><canvas id="board" role="img" aria-label="6列12段の盤面"></canvas><div id="ready-message"></div><p id="effect-message" aria-live="off"></p><p id="image-warning" role="status"></p></div><button id="pause-button" data-action="pause">ポーズ</button><p data-keys></p></section>'+
 section('PAUSE','<p id="pause-reason">ゲームを停止しています。</p><div class="menu">'+btn('resume','再開')+btn('retry','再挑戦')+btn('title','タイトルへ')+btn('pad','使用機器を選ぶ',true)+'</div>')+
 section('RESULT','<p>得点 <output id="result-score">0</output></p><p>最高点 <output data-best>0</output></p><p>記録の永続保存は未実装です。</p><div class="menu">'+btn('retry','再挑戦')+btn('title','タイトルへ戻る')+'</div>');
 const board=root.querySelector('#board'),nextCanvas=root.querySelector('#next-canvas');const store=new ImageStore({onWarning:m=>{const el=root.querySelector('#image-warning');el.textContent+=(el.textContent?' ／ ':'')+m;}});let renderOptions={marks:true,reduced:false};store.load();
 const editor=mountAssetEditor(root,{audio,images:store,show,confirm:options=>modal(dialog,options),commit:assetCommit});
 function updateKeys(){for(const el of root.querySelectorAll('[data-keys]'))el.textContent=keyText(rt.mapping);root.querySelector('#key-list').replaceChildren(...keyRows(rt.mapping).map(r=>{const el=document.createElement('p');el.textContent=r.label+'：'+r.code;return el;}));}
 function show(name,{focus=true}={}){
  if(editor.active&&!/^(EDIT|BATCH)_/.test(name))editor.leave();
  const target=name==='READY'?'PLAY':name;const section=root.querySelector('#screen-'+target);if(!section)throw Error('screen unavailable '+name);
  // Mark state before changing focus to avoid a false play focus-loss pause.
  current=name;root.dataset.screen=name;
  for(const el of root.querySelectorAll('.screen'))el.hidden=el!==section;
  if(focus){if(target==='PLAY')root.querySelector('#game-input').focus();else initialFocus(section);}
 }
 function sync(s,{preserveFocus=false}={}){last=s;const target=ACTIVE.has(s.state)?(s.state==='READY'?'READY':'PLAY'):s.state;
  if(s.state==='RESULT')best=Math.max(best,s.score);
  for(const el of root.querySelectorAll('[data-best]'))el.textContent=String(best);
  const input=root.querySelector('#game-input');input.dataset.state=s.state;input.dataset.tick=String(s.tick);input.dataset.pose=s.pair?[s.pair.x,s.pair.y,s.pair.r].join(','):'';
  if(ACTIVE.has(s.state)||s.state==='PAUSE'){
   root.querySelector('#score').textContent=String(s.score);root.querySelector('#next').textContent=s.next??'—';root.querySelector('#chain').textContent=String(s.chain);root.querySelector('#ready-message').textContent=s.state==='READY'?'準備中':'';
   const effect=drawBoard(board,nextCanvas,s,store,renderOptions);root.querySelector('#effect-message').textContent=effect.allClear?'全消し！':s.chain?s.chain+'連鎖':'';
  }
  if(s.state==='RESULT')root.querySelector('#result-score').textContent=String(s.score);
  if(s.state==='TITLE'&&(/^(EDIT|BATCH)_/.test(current)||['HELP','CREDITS','SETTINGS','AUDIO','IMAGES','CHAIN','NORMAL','BGM','VOLUME','CONTROLS','DISPLAY','STORAGE'].includes(current)))return;
  if(current!==target)show(target,{focus:!preserveFocus&&!(current==='READY'&&target==='PLAY')});
 }
 function error(){audio?.playSE('se.warning');modal(dialog,{title:'開始できません',message:'乱数シードの取得に失敗しました。現在の状態を維持します。',onlyClose:true});}
 function layoutOK(){
 // HUD and board share a measured content width, not the expanded grid track.
 // Probe at 120px first, measure fixed overhead, then enlarge up to 240px.
 const play=root.querySelector('#screen-PLAY'),wasHidden=play.hidden;
 const input=play.querySelector('#game-input'),hud=play.querySelector('.hud'),board=play.querySelector('#board');
 const savedStyle=play.getAttribute('style'),previousWidth=board.style.width;
 try{
  if(wasHidden){
   const rootRect=root.getBoundingClientRect();
   Object.assign(play.style,{visibility:'hidden',position:'fixed',top:Math.max(0,rootRect.top)+'px',left:rootRect.left+'px',width:rootRect.width+'px',margin:'0'});
   play.hidden=false;
  }
  const compact=window.innerWidth<568;
  const css=getComputedStyle(input);
  const inner=input.clientWidth-parseFloat(css.paddingLeft)-parseFloat(css.paddingRight);
  const gap=parseFloat(css.columnGap)||0;
  // HUD is a flexible track, therefore its current width is not a minimum.
  const maxWidth=Math.floor(Math.min(240,inner-(compact?0:160+gap)));
  if(maxWidth<120)return false;
  board.style.width='120px';
  const top=play.getBoundingClientRect().top;
  const fixedHeight=play.getBoundingClientRect().height-240;
  const maxHeightWidth=Math.floor((window.innerHeight-top-fixedHeight-8)/2);
  const width=Math.min(maxWidth,maxHeightWidth);
  if(width<120)return false;
  board.style.width=width+'px';
  const b=board.getBoundingClientRect(),p=play.getBoundingClientRect(),h=hud.getBoundingClientRect();
  const ok=b.width>=120&&b.width<=240&&p.bottom<=window.innerHeight&&p.right<=window.innerWidth&&b.right<=window.innerWidth&&h.right<=window.innerWidth;
  if(!ok)board.style.width=previousWidth;
  return ok;
 }finally{
  if(wasHidden){play.hidden=true;if(savedStyle===null)play.removeAttribute('style');else play.setAttribute('style',savedStyle);}
 }
 }
 function layoutError(){audio?.playSE('se.warning');modal(dialog,{title:'ウィンドウを広げてください',message:'盤面と操作情報を表示できる大きさに調整してから開始・再開してください。',onlyClose:true});}
 function start(){if(!layoutOK()){layoutError();return;}if(!rt.start())error();}
 function action(a,el){
  if(dialog.open)return;
  if(editor.active&&a==='back'){editor.back();return;}
  if(GROUPS[current]&&a==='select'&&el?.dataset.slot){editor.open(current,el.dataset.slot);return;}
  if(GROUPS[current]&&a==='batch'){editor.open(current);return;}
  if(GROUPS[current]&&a==='resetGroup'){const g=current;editor.open(g);editor.reset(SLOTS.filter(x=>x.id.startsWith(GROUPS[g])).map(x=>x.id));return;}
  if(current==='STORAGE'&&a==='resetAssets'){modal(dialog,{title:'全素材を標準へ戻しますか？',message:'他の設定や最高点は変更しません。',onConfirm:async()=>{try{editor.draft.modes(SLOTS.map(s=>s.id),'standard');await editor.draft.apply();editor.updateLists();}catch(e){modal(dialog,{title:'保存できません',message:e.message,onlyClose:true});}}});return;}
  if(a==='pause'&&['READY','PLAY'].includes(current)){rt.pause();return;}
  if(current==='PAUSE'){
   if(a==='resume'){if(!layoutOK()){layoutError();return;}rt.resume();audio?.playSE('se.menu.select');return;}
   if(a==='retry'||a==='title'){modal(dialog,{title:a==='retry'?'再挑戦しますか？':'タイトルへ戻りますか？',message:'現在のプレイ内容は破棄されます。',confirm:a==='retry'?'再挑戦':'タイトルへ',onConfirm:()=>a==='retry'?start():rt.title(),onCancel:()=>audio?.playSE('se.menu.cancel')});return;}
  }
  if(current==='RESULT'&&a==='retry'){start();return;}if(current==='RESULT'&&a==='title'){rt.title();return;}
  if(current==='TITLE'&&a==='start'){start();return;}
  const to=FLOW[current]?.[a];if(to&&root.querySelector('#screen-'+to)){audio?.playSE(a==='back'?'se.menu.cancel':'se.menu.select');show(destination(current,a));}
 }
 root.addEventListener('click',e=>{const el=e.target.closest('button[data-action]');if(el&&!el.disabled)action(el.dataset.action,el);});
 bindMenu(root,rt.mapping,()=>!dialog.open&&!ACTIVE.has(rt.session.state),()=>{if(current==='PAUSE')action('resume');else action('back');});
 window.addEventListener('resize',()=>{if(ACTIVE.has(rt.session.state)&&!layoutOK())rt.pause(true);});
 updateKeys();show('TITLE');return {sync,action,show,get current(){return current;},updateKeys,images:store,assets:editor,setRenderOptions(options){renderOptions={...renderOptions,...options};}};
}
