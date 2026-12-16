import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {Session} from '../../src/app/core/session.mjs';
import {runtime} from '../../src/app/input/keyboard.mjs';
const load=n=>JSON.parse(readFileSync(new URL('../../docs/01/test_data/'+n,import.meta.url),'utf8'));
const normal=load('three-color-opening-seeded-replay-20261216.json').replay;
const high=load('high-chain-placement-replay-20261216.json').results;
const keys={L:'left',R:'right',CW:'cw',CCW:'ccw',soft:'soft'};
function prescribe(s,pairs){if(!pairs)return;let index=0;s.rng={words:0,opening(){this.words+=5;return {current:pairs[index++],next:pairs[index++]};},next(){this.words+=2;return pairs[index++]??'AA';}};}
function record(route,script){
 const s=new Session();s.start(1);prescribe(s,script);
 const inputs=[],digest=createHash('sha256');
 function tick(k){inputs.push(k);s.tick(k?{[k]:true}:{});digest.update(JSON.stringify(s.snapshot()));}
 for(let i=0;i<60;i++)tick(null);
 for(const step of route.steps){
  assert.equal(s.current,step.pair);const turn=s.turn,actions=step.actions??step.commands;let i=0;
  while(s.state==='FALLING'&&s.turn===turn&&i<700)tick(keys[actions[i++]]??null);
  assert.notEqual(s.lockCount,turn-1);
  let n=0;while(['ERASE','GRAVITY'].includes(s.state)&&n++<2000)tick(null);
  assert.ok(n<2000);
 }
 return {inputs,digest:digest.digest('hex'),final:s.snapshot()};
}
function replay(recorded,hz,script){
 const rt=runtime({now:()=>0});rt.start(1);prescribe(rt.session,script);
 const digest=createHash('sha256'),step=rt.session.tick.bind(rt.session);rt.session.tick=f=>{const ok=step(f);digest.update(JSON.stringify(rt.session.snapshot()));return ok;};
 let last=null;const events=[];recorded.inputs.forEach((k,i)=>{const t=Math.floor(i*1000000/60)+1;if(k!==last){if(last)events.push([t,last,false]);if(k)events.push([t,k,true]);last=k;}});
 let i=0;const end=Math.ceil(recorded.inputs.length*1000000/60);
 for(let k=1;;k++){const t=Math.min(end,Math.round(k*1000000/hz));while(i<events.length&&events[i][0]<=t){const [at,key,down]=events[i++];rt.input.offer(key,down,at);}rt.frame(t);if(t===end)break;}
 assert.equal(rt.clock.processed,recorded.inputs.length);assert.equal(digest.digest('hex'),recorded.digest);assert.deepEqual(rt.session.snapshot(),recorded.final);
}
for(const [route,script,expected] of [[normal,null,normal.score],...high.map(h=>[h,h.steps.map(s=>s.pair),175080])]){
 test('TC-R10/R13 replay '+(route.id??'normal-seed')+' five frame cadences',()=>{const r=record(route,script);assert.equal(r.final.score,expected);assert.equal(r.final.lockCount,route.steps.length);for(const hz of [20,30,60,120,144])replay(r,hz,script);});
}
