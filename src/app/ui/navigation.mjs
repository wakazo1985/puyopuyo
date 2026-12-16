// Adapted from NEON-RUSH Menu.focusables/update/bindMouse and tabbable filtering.
export function candidates(root){return [...root.querySelectorAll('button:not(:disabled),a[href],input:not(:disabled),select:not(:disabled),[tabindex="0"]')].filter(el=>!el.closest('[hidden],[inert]')&&el.getClientRects().length&&el.tabIndex>=0);}
export function moveFocus(root,delta){const a=candidates(root);if(!a.length)return;const i=a.indexOf(document.activeElement);a[i<0?(delta>0?0:a.length-1):(i+delta+a.length)%a.length].focus();}
export function initialFocus(root){(root.querySelector('[data-initial]:not(:disabled)')||candidates(root)[0]||root).focus();}
export function bindMenu(root,mapping,enabled,back){
 // Native Enter/Space activation retained; only custom confirm is dispatched.
 const held=new Set();
 function down(e){if(e.repeat||held.has(e.code)||e.isComposing||e.ctrlKey||e.altKey||e.metaKey||e.shiftKey)return;held.add(e.code);if(!enabled()||!root.contains(e.target)||e.target.closest('input,textarea,select,[contenteditable],dialog'))return;
 const m=mapping.menu;
 if(e.code===m.previous||e.code===m.next){e.preventDefault();moveFocus(root,e.code===m.previous?-1:1);}
 else if(e.code===m.back){e.preventDefault();back();}
 else if(e.code===m.confirm){if(e.code==='Enter'&&e.target.matches('button,a'))return;e.preventDefault();document.activeElement?.click();}
 }
 window.addEventListener('keydown',down);window.addEventListener('keyup',e=>held.delete(e.code));window.addEventListener('blur',()=>held.clear());
}
