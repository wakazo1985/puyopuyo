import { CONTRACTS, CONTRACT_VERSION } from './contracts.mjs';
import * as idbKeyval from './vendor/index.js';

const status = document.querySelector('#status');
const required = ['board', 'clock', 'input', 'screens', 'renderer', 'audio', 'assets', 'storage', 'gamepad'];
const ready = Boolean(
  status &&
  CONTRACT_VERSION === 1 &&
  required.every((id) => CONTRACTS[id]?.operations?.length > 0) &&
  typeof globalThis.Howler?.volume === 'function' &&
  typeof globalThis.Howl === 'function' &&
  typeof idbKeyval.createStore === 'function' &&
  typeof idbKeyval.setMany === 'function'
);
document.body.dataset.stage = ready ? '02-A-ready' : '02-A-error';
if (status) {
  status.textContent = ready
    ? '工程02-A：固定ライブラリと共通契約の読み込みが完了しました。ゲーム進行・入力の統合検査中です。'
    : '工程02-A：基盤の読込に失敗しました。';
}
if (!ready) throw new Error('02-A bootstrap contract validation failed');

import {runtime,bindKeyboard} from './input/keyboard.mjs';
import {PadInput} from './input/gamepad.mjs';
import {mountScreens} from './ui/screens.mjs';
import {AudioManager} from './audio/manager.mjs';
import {bindActivation} from './audio/activation.mjs';
import {Storage} from './storage/store.mjs';
import {SettingsSave} from './ui/settings-save.mjs';
import {IDS,standard} from './assets/draft.mjs';
const soundNotice=document.createElement('p');soundNotice.id='audio-notice';soundNotice.setAttribute('role','status');document.querySelector('#status').after(soundNotice);
const showAudioPermission=(s,muted)=>{soundNotice.dataset.state=s;soundNotice.textContent=s==='UNLOCKED'||muted?'':'音声を有効にするにはクリックまたはキー操作してください。';};
const audio=new AudioManager({enableBGM:true,onBGM:s=>{soundNotice.dataset.bgm=s.slot??'';soundNotice.dataset.bgmPlaying=String(s.playing);},onWarning:m=>{if(!audio.muted||!m.startsWith('音声を有効に'))soundNotice.textContent=m;},onState:s=>showAudioPermission(s,audio.muted)});audio.load();
bindActivation(audio,{accept:e=>Boolean(e.target?.closest?.('#screens,#modal,#audio-notice'))});
let ui,lastState='TITLE';const storageNotice=document.createElement('p');storageNotice.id='storage-notice';storageNotice.setAttribute('role','status');soundNotice.after(storageNotice);
const warn=m=>{storageNotice.textContent=m;ui?.padWarning(m);};const storage=new Storage({onWarning:warn});
const pad=new PadInput({offer:(k,d,t)=>rt.input.offer(k,d,t,false,'pad'),menu:a=>ui?.padMenu(a),lost:m=>{if(rt.pause(true))document.querySelector('#pause-reason').textContent=m;},press:()=>{if(!audio.muted&&audio.state!=='UNLOCKED'&&audio.state!=='REQUEST')audio.unlock();},changed:()=>ui?.padChanged()});
const settings=new SettingsSave(storage,{onWarning:warn,onRecord:score=>ui?.setBest(score),onSettings:s=>{pad.setProfiles(s.gamepad.profiles,Math.round(performance.now()*1000));const wasMuted=audio.muted;audio.setVolume({master:s.master/100,bgm:s.bgm/100,se:s.se/100,muted:s.mute});if(wasMuted!==audio.muted)showAudioPermission(audio.state,audio.muted);rt.setMapping(s.keys);ui?.setRenderOptions({marks:s.symbols,reduced:s.reducedMotion==='on'||s.reducedMotion==='system'&&matchMedia('(prefers-reduced-motion: reduce)').matches});document.documentElement.style.fontSize=(16*s.textScale/100)+'px';ui?.refreshSettings();}});
const rt=runtime({onResult:score=>settings.result(score),onSE:e=>audio.event(e),onChange:(s,meta)=>{ui?.sync(s,meta);if(s.state!==lastState){lastState=s.state;audio.sceneChanged(s.state);}}});
ui=mountScreens(document.querySelector('#screens'),rt,{audio,pad,settingsService:settings,assetCommit:async assets=>{if(!settings.writable)throw Error('保存先未確認・保存禁止');return storage.commit({assets});}});
const boot=async()=>{const root=document.querySelector('#screens');root.inert=true;try{const snap=await storage.load();const entries=IDS.map(id=>[id,snap.assets.get(id)??standard()]);const staged=await ui.assets.runtime.prepare(entries);ui.assets.runtime.activate(entries,staged);ui.assets.draft.current=new Map(entries);settings.accept(snap);ui.assets.updateLists();storageNotice.dataset.ready='true';}catch(e){warn('標準設定で続行：'+e.message);}finally{root.inert=false;storageNotice.dataset.loaded='true';ui.refreshSettings();ui.show('TITLE');}};
await boot();
if(ready)status.classList.add('sr-only');
window.addEventListener('focus',async()=>{if(!settings.ready||rt.session.state!=='TITLE')return;try{if(await storage.currentRevision()!==storage.revision)warn('別タブで設定が変更されました。再読み込みしてください。');}catch(e){warn(e.message);}});
bindKeyboard(rt,document.querySelector('#game-input'));
// UI focus transitions are handled by native controls; gameplay clock remains sole owner.
window.addEventListener('gamepaddisconnected',e=>pad.disconnect(e.gamepad.index,Math.round(performance.now()*1000)));
window.addEventListener('blur',()=>pad.fence(Math.round(performance.now()*1000)));
document.addEventListener('visibilitychange',()=>{if(document.hidden)pad.fence(Math.round(performance.now()*1000));});
function draw(t){const us=Math.round(t*1000);const ctx=document.hidden||!document.hasFocus()?'off':ui.padContext();pad.poll(us,ctx,ctx+':'+ui.padScope());if(!document.hidden&&document.hasFocus())ui.padFrame();rt.frame(us);requestAnimationFrame(draw);}
requestAnimationFrame(draw);
