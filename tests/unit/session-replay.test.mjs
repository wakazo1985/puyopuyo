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
 const inputs=[],digest=createHash('sha256'),candidateCuts=[];
 function tick(k){inputs.push(k);s.tick(k?{[k]:true}:{});const snap=s.snapshot();digest.update(JSON.stringify(snap));if(inputs.length%3===0&&!k&&!snap.pair?.quick)candidateCuts.push({tick:inputs.length,state:s.state});}
 for(let i=0;i<60;i++)tick(null);
 for(const step of route.steps){
  assert.equal(s.current,step.pair);const turn=s.turn,actions=step.actions??step.commands;let i=0;
  while(s.state==='FALLING'&&s.turn===turn&&i<700)tick(keys[actions[i++]]??null);
  assert.notEqual(s.lockCount,turn-1);
  let n=0;while(['ERASE','GRAVITY'].includes(s.state)&&n++<2000)tick(null);
  assert.ok(n<2000);
 }
 const cuts=['READY','FALLING','ERASE','GRAVITY'].map(state=>candidateCuts.find(c=>c.state===state&&c.tick<inputs.length&&!inputs[c.tick]));assert.ok(cuts.every(Boolean));return {inputs,cuts:cuts.map(c=>c.tick*1000000/60).sort((a,b)=>a-b),digest:digest.digest('hex'),final:s.snapshot()};
}
function replay(recorded,hz,script,{pause=false,defeat=false}={}){
 let now=0,resultCount=0;const rt=runtime({now:()=>now,onResult:()=>resultCount++});rt.start(1);prescribe(rt.session,script);
 const digest=createHash('sha256'),step=rt.session.tick.bind(rt.session);let hash=true;rt.session.tick=f=>{const ok=step(f);if(hash)digest.update(JSON.stringify(rt.session.snapshot()));return ok;};
 let last=null;const events=[];recorded.inputs.forEach((k,i)=>{const t=Math.floor(i*1000000/60)+1;if(k!==last){if(last)events.push([t,last,false]);if(k)events.push([t,k,true]);last=k;}});
 let i=0,begin=0,offset=0,pauses=0;const end=Math.ceil(recorded.inputs.length*1000000/60);
 for(const stop of [...(pause?recorded.cuts:[]),end]){
  for(let k=1;;k++){const t=Math.min(stop,begin+Math.round(k*1000000/hz));while(i<events.length&&events[i][0]<=t){const [at,key,down]=events[i++];rt.input.offer(key,down,at+offset);}now=t+offset;rt.frame(now);if(t===stop)break;}
  if(stop!==end){const before=rt.session.snapshot(),phase=rt.clock.phase,processed=rt.clock.processed;
   assert.ok(rt.pause(true));now+=300000;rt.frame(now);rt.input.offer('cw',true,now+10000,true);now+=200000;offset+=500000;assert.ok(rt.resume());assert.deepEqual(rt.session.snapshot(),before);assert.equal(rt.clock.phase,phase);assert.equal(rt.clock.processed,processed);pauses++;
  }
  begin=stop;
 }
 assert.equal(rt.clock.processed,recorded.inputs.length);assert.equal(digest.digest('hex'),recorded.digest);assert.deepEqual(rt.session.snapshot(),recorded.final);if(pause)assert.equal(pauses,4);
 if(defeat){hash=false;const begin=now;rt.input.offer('soft',true,now+1);for(let k=1;k<=hz*60&&rt.session.state!=='RESULT';k++){now=begin+Math.round(k*1000000/hz);rt.frame(now);}
  assert.equal(rt.session.state,'RESULT');assert.equal(rt.session.score,14129);assert.equal(rt.session.rng.words,57);assert.equal(rt.clock.processed,7218);assert.equal(resultCount,1);rt.frame(now+100000);assert.equal(resultCount,1);}
}
for(const [route,script,expected] of [[normal,null,normal.score],...high.map(h=>[h,h.steps.map(s=>s.pair),175080])]){
 test('TC-R10/R13 replay '+(route.id??'normal-seed')+' five frame cadences',()=>{const r=record(route,script);assert.equal(r.final.score,expected);assert.equal(r.final.lockCount,route.steps.length);for(const hz of [20,30,60,120,144]){replay(r,hz,script);replay(r,hz,script,{pause:true});if(!script)replay(r,hz,script,{defeat:true});}});
}

const oracle=load('integrated-clock-regression-20261216.json').result.randomized;
function randomEvents(seed){let x=seed;const rand=()=>{x^=x<<13;x^=x>>>17;x^=x<<5;return x>>>0};const keys=['left','right','cw','ccw','soft'];let out=[];for(let i=0;i<500;i++){const t=1000000+rand()%14000000,k=keys[rand()%5];out.push([t,k,true,false]);if(i%7===0)out.push([t+10,k,true,true]);out.push([t+1+rand()%70000,k,false,false]);}return out.sort((a,b)=>a[0]-b[0]);}
for(let seed=1;seed<=20;seed++)test('TC-R14 random timed input seed '+seed+' across five frame cadences',()=>{
 const events=randomEvents(seed+112);let reference;
 for(const hz of [20,30,60,120,144]){
  const rt=runtime({now:()=>0});rt.start(seed);
  const digest=createHash('sha256'),step=rt.session.tick.bind(rt.session);rt.session.tick=f=>{const ok=step(f);digest.update(JSON.stringify(rt.session.snapshot()));return ok;};
  let i=0;for(let n=1;n<=hz*16;n++){const t=Math.round(n*1000000/hz);while(i<events.length&&events[i][0]<=t){const [at,k,down,repeat]=events[i++];rt.input.offer(k,down,at,repeat);}rt.frame(t);}
  const expected=oracle.find(o=>o.seed===seed&&o.hz===hz);assert.equal(rt.clock.processed,expected.ticks);assert.equal(rt.session.score,expected.score);assert.equal(rt.session.state,expected.state);
  const actual=digest.digest('hex');if(reference===undefined)reference=actual;else assert.equal(actual,reference);
 }
});
