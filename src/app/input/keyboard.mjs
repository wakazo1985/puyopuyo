// Canvas Arcade InputBuffer key events adapted to PC-only CONTROL_SPEC.
import {DEFAULTS,validateMapping,InputBuffer} from './actions.mjs';
import {Clock} from '../core/clock.mjs';
import {Session,ACTIVE} from '../core/session.mjs';
export function runtime({mapping=DEFAULTS,now=()=>Math.round(performance.now()*1000),seedSource,onChange=()=>{},onResult}={}){
 if(!validateMapping(mapping))throw Error('invalid mapping');
 const clock=new Clock(),input=new InputBuffer();
 const session=new Session({seedSource,onResult,onFence:()=>input.blockHeld()});
 function start(seed){if(!session.start(seed))return false;input.clear();clock.reset(now());clock.resume(now());onChange(session.snapshot());return true;}
 function pause(forget=false){if(session.pause()){clock.pause();input.clear({forget});onChange(session.snapshot());return true;}input.clear({forget});return false;}
 function resume(){if(!session.resume())return false;input.clear();clock.resume(now());onChange(session.snapshot());return true;}
 function title(){if(!session.title())return false;clock.reset(now());input.clear();onChange(session.snapshot());return true;}
 function frame(t=now()){
  clock.advance(t,b=>{const f=input.frame(b),ok=session.tick(f);if(!ok)input.clear();return ok;},reason=>{if(reason==='gap')pause();else input.clear();});
  onChange(session.snapshot());
 }
 return {clock,input,session,mapping,start,pause,resume,title,frame};
}
export function bindKeyboard(rt,region,{win=window,doc=document,onMenu=()=>{},now=()=>Math.round(performance.now()*1000)}={}){
 const physical=new Map();
 const editable=target=>target?.closest?.('input,textarea,select,button,[contenteditable="true"],dialog');
 function down(e){
  if(e.repeat||e.isComposing||e.altKey||e.ctrlKey||e.metaKey||e.shiftKey)return;
  if(editable(e.target))return;
  if(physical.has(e.code))return;
  const active=ACTIVE.has(rt.session.state);
  const focused=region.contains(doc.activeElement);
  const ctx=active?'game':'menu';
  const action=Object.keys(rt.mapping[ctx]).find(k=>rt.mapping[ctx][k]===e.code);
  if(!action||!focused)return;
  e.preventDefault();physical.set(e.code,{action,ctx});
  if(ctx==='game')rt.input.offer(action,true,now());else onMenu(action);
 }
 function up(e){const held=physical.get(e.code);if(!held)return;physical.delete(e.code);if(held.ctx==='game')rt.input.offer(held.action,false,now());}
 function fence(){physical.clear();rt.pause(true);}
 function visibility(){if(doc.hidden)fence();}
 function regionBlur(e){if(!region.contains(e.relatedTarget)&&!region.closest('#screen-PLAY')?.contains(e.relatedTarget)&&ACTIVE.has(rt.session.state))fence();}
 win.addEventListener('keydown',down);win.addEventListener('keyup',up);win.addEventListener('blur',fence);win.addEventListener('resize',fence);doc.addEventListener('visibilitychange',visibility);region.addEventListener('focusout',regionBlur);
 return ()=>{win.removeEventListener('keydown',down);win.removeEventListener('keyup',up);win.removeEventListener('blur',fence);win.removeEventListener('resize',fence);doc.removeEventListener('visibilitychange',visibility);region.removeEventListener('focusout',regionBlur);};
}
