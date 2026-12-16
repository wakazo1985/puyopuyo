// Native dialog, boundary wrapping and restore based on focus-trap checkKeyNav.
import {candidates} from './navigation.mjs';
export function modal(dialog,{title,message,confirm='決定',cancel='取消',onConfirm=()=>{},onCancel=()=>{},onlyClose=false}){
 if(dialog.open)return false;const origin=document.activeElement;
 dialog.querySelector('h2').textContent=title;dialog.querySelector('p').textContent=message;
 const yes=dialog.querySelector('[data-yes]'),no=dialog.querySelector('[data-no]');
 yes.textContent=confirm;yes.hidden=onlyClose;no.textContent=onlyClose?'閉じる':cancel;
 let accepted=false;
 const finish=(value)=>{accepted=value;dialog.close();};
 yes.onclick=()=>finish(true);no.onclick=()=>finish(false);
 dialog.oncancel=e=>{e.preventDefault();finish(false);};
 dialog.onkeydown=e=>{if(e.key!=='Tab')return;const list=candidates(dialog),first=list[0],last=list.at(-1);if(e.shiftKey&&document.activeElement===first){e.preventDefault();last?.focus();}else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first?.focus();}};
 dialog.onclose=()=>{if(origin?.isConnected&&!origin.closest('[hidden]'))origin.focus();if(accepted)onConfirm();else onCancel();};
 dialog.showModal();no.focus();return true;
}
