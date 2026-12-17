import {test} from 'node:test';
import assert from 'node:assert/strict';
import {captureStep} from '../../src/app/ui/gamepad-settings.mjs';
import {InputBuffer} from '../../src/app/input/actions.mjs';
import {button,axis,signatureOf,signatureKey,standardProfile,profileFor,emptyProfile,validProfile,editBinding} from '../../src/app/input/gamepad-profile.mjs';
import {PadInput,valuesOf,heldAt,scaleMagnitude} from '../../src/app/input/gamepad.mjs';
const pad=(index=0,mapping='standard',buttons=16,axes=4)=>({index,id:'test pad',mapping,connected:true,buttons:Array.from({length:buttons},()=>({value:0,pressed:false})),axes:Array(axes).fill(0)});
const press=(p,i,v=1)=>{p.buttons[i]={value:v,pressed:v>=.5};};
function rig(p=pad()){const state={pads:[p],fail:false,events:[],menus:[],lost:[],presses:0};let a=new PadInput({read:()=>{if(state.fail)throw Error('denied');return state.pads;},offer:(...x)=>state.events.push(x),menu:x=>state.menus.push(x),lost:x=>state.lost.push(x),press:()=>state.presses++});a.poll(0,'game');assert(a.select(p.index,0));return {a,p,state,tick:(t,ctx='game',scope=ctx)=>a.poll(t,ctx,scope)};}
test('standard map all ten actions, two independent contexts',()=>{const p=standardProfile(signatureOf(pad()));assert(validProfile(p));assert.deepEqual(p.game.left,[button(14),axis(0,-1)]);assert.deepEqual(p.menu.confirm,[button(0)]);assert.equal(Object.keys(p.game).length+Object.keys(p.menu).length,10);});
test('nonstandard and insufficient standard never get guessed defaults',()=>{assert.equal(profileFor(signatureOf(pad(1,''))),null);assert.equal(profileFor(signatureOf(pad(1,'standard',15))),null);assert.equal(profileFor(signatureOf(pad(1,'standard',16,3))),null);});
test('same type profiles reuse but index is not persisted',()=>{const a=pad(0),b=pad(4),s=signatureOf(a);assert.equal(signatureKey(s),signatureKey(signatureOf(b)));const p=editBinding(standardProfile(s),'game','cw',0,button(3));assert.deepEqual(profileFor(signatureOf(b),[p]),p);assert(!('index' in p.signature));p.signature.index=5;p.game.cw[0].unknown=true;const normalized=profileFor(signatureOf(b),[p]);assert(!('index' in normalized.signature));assert(!('unknown' in normalized.game.cw[0]));});
test('draft supports 1–2 valid tokens and rejects duplicate, invalid and last removal',()=>{let p=standardProfile(signatureOf(pad()));assert.throws(()=>editBinding(p,'game','cw',0,button(14)));assert.throws(()=>editBinding(p,'game','cw',0,button(16)));assert.throws(()=>editBinding(p,'game','cw',0,null));p=editBinding(p,'game','cw',1,axis(2,1));assert(validProfile(p));p=editBinding(p,'game','cw',1,null);assert(validProfile(p));assert(!validProfile(emptyProfile(p.signature)));});
test('radial rescale follows fixed source, hysteresis exact threshold',()=>{assert.equal(scaleMagnitude(.1),0);assert.equal(heldAt(.499999,false),false);assert.equal(heldAt(.5,false),true);assert.equal(heldAt(.4,true),true);assert.equal(heldAt(.399999,true),false);const p=pad();p.axes[0]=.3;p.axes[1]=.4;const v=valuesOf(p);assert(Math.abs(v.get('axis:0:1')-(.3*(.4/.9)/.5))<1e-12);p.axes[2]=1;p.axes[3]=1;const w=valuesOf(p);assert(Math.abs(Math.hypot(w.get('axis:2:1'),w.get('axis:3:1'))-1)<1e-12);});
test('values reject NaN, out-of-range and missing button values',()=>{for(const v of [NaN,Infinity,1.01,-1.01]){const p=pad();p.axes[0]=v;assert.throws(()=>valuesOf(p));}const p=pad();delete p.buttons[0];assert.throws(()=>valuesOf(p));});
test('neutral on selection, button/axis union and hysteresis release',()=>{const {p,tick,state}=rig();press(p,14);tick(1);assert.equal(state.events.length,0);press(p,14,0);tick(2);press(p,14,.5);tick(3);p.axes[0]=-1;tick(4);press(p,14,0);tick(5);p.axes[0]=0;tick(6);assert.deepEqual(state.events,[['left',true,3],['left',false,6]]);});
test('menu new edge once and simultaneous fresh inputs never double-click',()=>{const {p,tick,state}=rig();tick(1,'menu','title');press(p,0);tick(2,'menu','title');tick(3,'menu','title');tick(4,'menu','settings');press(p,0,0);tick(5,'menu','settings');press(p,0);press(p,1);tick(6,'menu','settings');assert.deepEqual(state.menus,['confirm']);});
test('disconnect does not switch to same model and reconnect needs explicit select/neutral',()=>{const {p,a,tick,state}=rig();tick(1);press(p,0);tick(2);const other=pad(2);state.pads=[null,other];tick(3);assert.equal(a.selected,null);assert.deepEqual(state.events,[['cw',true,2],['cw',false,3]]);assert.equal(state.lost.length,1);state.pads=[p,other];tick(4);assert.equal(a.selected,null);assert(a.select(0,5));tick(6);assert.equal(state.events.length,2);press(p,0,0);tick(7);press(p,0);tick(8);assert.deepEqual(state.events.at(-1),['cw',true,8]);});
test('permission error, bad axis, physical signature change release selected machine',()=>{for(const corrupt of [({state})=>state.fail=true,({p})=>p.axes[0]=NaN,({p})=>p.id='changed']){const r=rig();r.tick(1);press(r.p,9);r.tick(2);corrupt(r);r.tick(3);assert.equal(r.a.selected,null);assert.deepEqual(r.state.events.at(-1),['pause',false,3]);assert.equal(r.state.lost.length,1);}});
test('keyboard and pad OR, unrelated source release does not clear hold',()=>{const b=new InputBuffer();b.offer('soft',true,0);b.offer('soft',true,1,false,'pad');assert.equal(b.frame(100).soft,true);b.offer('soft',false,2);assert.equal(b.frame(200).soft,true);b.releaseSource('pad',3);assert.equal(b.frame(300).soft,false);});
test('same logical action pressed once then both sources release, fence survives held pad',()=>{const b=new InputBuffer();b.offer('cw',true,0);b.offer('cw',true,1,false,'pad');assert(b.frame(100).cw);b.offer('cw',false,2);assert(!b.frame(200).cw);b.clear();assert(!b.frame(300).cw);b.releaseSource('pad',3);b.offer('cw',true,4,false,'pad');assert(b.frame(400).cw);});

test('every standard operation emits its own edge, release and context fence',()=>{
 const {p,tick,state}=rig();let t=0;
 const game={left:14,right:15,cw:0,ccw:2,soft:13,pause:9};
 tick(++t,'game');
 for(const [k,b] of Object.entries(game)){
  const before=state.events.length;press(p,b);tick(++t,'game');tick(++t,'game');press(p,b,0);tick(++t,'game');
  assert.deepEqual(state.events.slice(before).map(([key,down])=>[key,down]),[[k,true],[k,false]],k);
 }
 const menu={previous:12,next:13,confirm:0,back:1};tick(++t,'menu');
 for(const [k,b] of Object.entries(menu)){
  const before=state.menus.length;press(p,b);tick(++t,'menu');tick(++t,'menu');press(p,b,0);tick(++t,'menu');
  assert.deepEqual(state.menus.slice(before),[k],k);
 }
});
test('simultaneous opposing and rotating/soft signals delivered independently; off fences every held action',()=>{
 const {p,tick,state}=rig();tick(1);for(const b of [14,15,0,2,13])press(p,b);tick(2);
 assert.deepEqual(state.events.filter(x=>x[1]).map(x=>x[0]).sort(),['ccw','cw','left','right','soft']);
 tick(3,'off');assert.deepEqual(state.events.filter(x=>!x[1]).map(x=>x[0]).sort(),['ccw','cw','left','right','soft']);
 tick(4,'game');assert.equal(state.events.length,10);
 for(const b of [14,15,0,2,13])press(p,b,0);tick(5,'game');press(p,15);tick(6,'game');assert.deepEqual(state.events.at(-1),['right',true,6]);
});

test('capture preserves duplicate rejection after neutral and never alters draft on refusal',()=>{
 const d=standardProfile(signatureOf(pad()));
 let c={ctx:'game',key:'cw',slot:0,waiting:true},v=new Map([['button:14',0]]);
 let r=captureStep(c,d,v);assert.match(r.message,/1つ入力/);assert.equal(r.capture.waiting,false);c=r.capture;
 v.set('button:14',1);r=captureStep(c,d,v);assert.match(r.message,/重複/);assert.equal(r.draft,d);assert.equal(r.capture.waiting,true);c=r.capture;
 assert.equal(captureStep(c,d,v),null);
 v.set('button:14',0);r=captureStep(c,d,v);assert.match(r.message,/重複/);assert.match(r.message,/1つ入力/);assert.equal(r.draft,d);assert.equal(r.capture.waiting,false);
 v.set('button:3',1);r=captureStep(r.capture,d,v);assert(r.accepted);assert.equal(r.capture,null);assert.deepEqual(r.draft.game.cw,[button(3)]);assert.deepEqual(d.game.cw,[button(0)]);
});
test('capture rejects simultaneous presses, requires complete neutral and retains visible reason',()=>{
 const d=standardProfile(signatureOf(pad())), c={ctx:'game',key:'cw',slot:0,waiting:false};
 const v=new Map([['button:3',1],['button:4',1]]);let r=captureStep(c,d,v);assert.match(r.message,/複数入力/);assert.equal(r.draft,d);assert(r.capture.waiting);
 v.set('button:3',0);assert.equal(captureStep(r.capture,d,v),null);
 v.set('button:4',.4);assert.equal(captureStep(r.capture,d,v),null);
 v.set('button:4',.399);r=captureStep(r.capture,d,v);assert.match(r.message,/複数入力/);assert.match(r.message,/1つ入力/);
 v.set('button:3',1);r=captureStep(r.capture,d,v);assert(r.accepted);assert.deepEqual(r.draft.game.cw,[button(3)]);
});

test('enumeration permission failure clears after successful read without selecting a device automatically',()=>{let denied=true;const p=pad();const a=new PadInput({read:()=>{if(denied)throw Error('denied');return [p];}});a.poll(1);assert.match(a.problem,/取得できません/);assert.equal(a.devices.length,0);denied=false;a.poll(2);assert.equal(a.problem,'');assert.equal(a.devices.length,1);assert.equal(a.selected,null);});
