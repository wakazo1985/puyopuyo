// Trusted PC input only; never queue old SE after browser permission changes.
export function bindActivation(audio,{win=window,doc=document,accept=()=>true}={}){
 const activate=e=>{if(e.isTrusted&&accept(e)&&audio.state!=='UNLOCKED'&&audio.state!=='REQUEST')audio.unlock();};
 const hide=()=>{if(doc.hidden)audio.suspend();};
 const blur=()=>audio.suspend();
 win.addEventListener('pointerdown',activate,true);win.addEventListener('keydown',activate,true);
 win.addEventListener('blur',blur);doc.addEventListener('visibilitychange',hide);
 return ()=>{win.removeEventListener('pointerdown',activate,true);win.removeEventListener('keydown',activate,true);win.removeEventListener('blur',blur);doc.removeEventListener('visibilitychange',hide);};
}
