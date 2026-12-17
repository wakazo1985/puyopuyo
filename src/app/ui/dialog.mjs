// Native dialog, boundary wrapping and restore based on focus-trap checkKeyNav.
import {candidates} from './navigation.mjs';
export function modal(dialog,{title,message,confirm='決定',cancel='取消',onConfirm=()=>{},onCancel=()=>{},onlyClose=false}){
 if(dialog.open)return false;const origin=document.activeElement;
 dialog.querySelector('h2').textContent=title;dialog.querySelector('p').textContent=message;
 const yes=dialog.querySelector('[data-yes]'),no=dialog.querySelector('[data-no]');
 yes.textContent=confirm;yes.hidden=onlyClose;no.textContent=onlyClose?'閉じる':cancel;
 let settled=false;
 const settle=value=>{if(settled)return;settled=true;if(origin?.isConnected&&!origin.closest('[hidden]')&&!origin.disabled)origin.focus();if(value)onConfirm();else onCancel();};
 // close() queues a native close event. Restore focus and dispatch the user's
 // action before another input can arrive; stale close events must not steal focus.
 const finish=value=>{if(settled)return;dialog.close();settle(value);};
 yes.onclick=()=>finish(true);no.onclick=()=>finish(false);
 dialog.oncancel=e=>{e.preventDefault();finish(false);};
 dialog.onkeydown=e=>{if(e.key!=='Tab')return;const list=candidates(dialog),first=list[0],last=list.at(-1);if(e.shiftKey&&document.activeElement===first){e.preventDefault();last?.focus();}else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first?.focus();}};
 dialog.onclose=()=>{if(!dialog.open)settle(false);};
 dialog.showModal();no.focus();return true;
}
