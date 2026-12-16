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
const region=document.querySelector('#game-input');
const startButton=document.querySelector('#start-test');
const rt=runtime({onChange:s=>{startButton.disabled=['READY','FALLING','ERASE','GRAVITY'].includes(s.state);region.dataset.state=s.state;region.dataset.tick=String(s.tick);region.dataset.pose=s.pair?[s.pair.x,s.pair.y,s.pair.r].join(','):'';region.textContent=s.state+' / '+s.score+' / NEXT '+(s.next??'—');}});
bindKeyboard(rt,region,{onMenu:a=>{if(a==='confirm'){if(rt.session.state==='PAUSE')rt.resume();else rt.start();}else if(a==='back'&&rt.session.state==='PAUSE')rt.resume();}});
document.querySelector('#start-test').addEventListener('click',()=>{if(rt.session.state==='PAUSE')rt.resume();else rt.start();region.focus();});
function draw(t){rt.frame(Math.round(t*1000));requestAnimationFrame(draw);}
requestAnimationFrame(draw);
