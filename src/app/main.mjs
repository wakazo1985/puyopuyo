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
import {mountScreens} from './ui/screens.mjs';
import {AudioManager} from './audio/manager.mjs';
const soundNotice=document.createElement('p');soundNotice.id='audio-notice';soundNotice.setAttribute('role','status');document.querySelector('#status').after(soundNotice);
const audio=new AudioManager({onWarning:m=>{soundNotice.textContent=m;},onState:s=>{soundNotice.dataset.state=s;if(s==='UNLOCKED')soundNotice.textContent='';else soundNotice.textContent='音声を有効にするにはクリックまたはキー操作してください。';}});audio.load();
function activateAudio(e){if(e.isTrusted&&audio.state!=='UNLOCKED'&&audio.state!=='REQUEST')audio.unlock();}
window.addEventListener('pointerdown',activateAudio,true);window.addEventListener('keydown',activateAudio,true);window.addEventListener('blur',()=>audio.stopAll());document.addEventListener('visibilitychange',()=>{if(document.hidden)audio.suspend();});
let ui;const rt=runtime({onSE:e=>audio.event(e),onChange:(s,meta)=>ui?.sync(s,meta)});
ui=mountScreens(document.querySelector('#screens'),rt,{audio});
bindKeyboard(rt,document.querySelector('#game-input'));
// UI focus transitions are handled by native controls; gameplay clock remains sole owner.
function draw(t){rt.frame(Math.round(t*1000));requestAnimationFrame(draw);}
requestAnimationFrame(draw);
