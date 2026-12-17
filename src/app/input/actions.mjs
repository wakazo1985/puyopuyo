// CONTROL_SPEC: ten actions, separate contexts.
export const DEFAULTS=Object.freeze({game:Object.freeze({left:'ArrowLeft',right:'ArrowRight',cw:'KeyX',ccw:'KeyZ',soft:'ArrowDown',pause:'Escape'}),menu:Object.freeze({previous:'ArrowUp',next:'ArrowDown',confirm:'Enter',back:'Escape'})});
export function validateMapping(mapping){
 if(!mapping||Object.keys(mapping).length!==2)return false;
 for(const ctx of ['game','menu']){
  const keys=Object.keys(DEFAULTS[ctx]),m=mapping[ctx];if(!m||Object.keys(m).length!==keys.length)return false;
  const used=new Set();
  for(const k of keys){const c=m[k];if(typeof c!=='string'||!(/^(Key[A-Z]|Digit[0-9]|Arrow(Left|Right|Up|Down)|Space|Enter|Numpad[0-9]|Escape)$/.test(c))||(c==='Escape'&&!['pause','back'].includes(k))||used.has(c))return false;used.add(c);}
 }
 return true;
}
export function remap(mapping,ctx,action,code){if(!Object.hasOwn(DEFAULTS[ctx]||{},action))throw Error('unknown action');const next={game:{...mapping.game},menu:{...mapping.menu}};next[ctx][action]=code;if(!validateMapping(next))throw Error('invalid or duplicate key');return next;}
// Adapted from Canvas Arcade InputBuffer (MIT); timestamp queue, release fence.
export class InputBuffer {
 constructor(){this.sources=new Map();this.physical=new Set();this.held=new Set();this.blocked=new Set();this.pending=[];this.seq=0;this.direction=null;this.age=0;}
 // Fold inputs from independent devices into one logical OR before the existing
 // timestamp queue (web-gamepad-starter physical-key/edge reference).
 offer(key,down,t,repeat=false,source='keyboard'){
  if(!Number.isSafeInteger(t))throw Error('input timestamp');
  let sources=this.sources.get(key);
  if(down){if(repeat||sources?.has(source))return;if(!sources){sources=new Set();this.sources.set(key,sources);}sources.add(source);if(this.physical.has(key))return;this.physical.add(key);}
  else{if(!sources?.delete(source))return;if(sources.size)return;this.sources.delete(key);this.physical.delete(key);}
  this.pending.push({key,down,t,seq:this.seq++});
 }
 releaseSource(source,t){for(const key of [...this.sources.keys()])if(this.sources.get(key).has(source))this.offer(key,false,t,false,source);}
 clear({forget=false}={}){if(forget){this.physical.clear();this.sources.clear();}this.pending=[];this.held=new Set(this.physical);this.blocked=new Set(this.held);this.direction=null;this.age=0;}
 blockHeld(){this.blocked=new Set(this.held);this.direction=null;this.age=0;}
 frame(boundary){
  const pressed=new Set(),released=new Set();this.pending.sort((a,b)=>a.t-b.t||a.seq-b.seq);
  while(this.pending.length&&this.pending[0].t*60<=boundary){
   const e=this.pending.shift();
   if(e.down){if(!this.held.has(e.key)){this.held.add(e.key);if(!this.blocked.has(e.key))pressed.add(e.key);}}
   else{this.held.delete(e.key);this.blocked.delete(e.key);released.add(e.key);}
  }
  const held=new Set([...this.held].filter(k=>!this.blocked.has(k)));
  const active=k=>held.has(k)||pressed.has(k);
  const l=active('left'),r=active('right'),dir=l===r?null:l?'left':'right';let move=false;
  if(dir===null){this.direction=null;this.age=0;}
  else if(dir!==this.direction||pressed.has(dir)){this.direction=dir;this.age=0;move=true;}
  else{this.age++;move=this.age>=10&&(this.age-10)%3===0;}
  return {left:move&&dir==='left',right:move&&dir==='right',cw:active('cw')&&active('ccw')||pressed.has('cw'),ccw:active('cw')&&active('ccw')||pressed.has('ccw'),soft:active('soft'),pause:pressed.has('pause'),held,pressed,released};
 }
}
