import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {create,resolveChains} from '../../src/app/core/rules.mjs';
import {groups,defeated} from '../../src/app/core/board.mjs';
import {spawn,valid,rotate,stepPair,applyPair} from '../../src/app/core/pair.mjs';
import {generator,secureSeed} from '../../src/app/core/random.mjs';
const fixture=name=>JSON.parse(readFileSync(new URL('../../docs/01/test_data/'+name,import.meta.url),'utf8'));
for(const f of fixture('final-board-fixtures-20261216.json').results)test(f.id,()=>{
 const r=resolveChains(create(f.rows),{connectivityOnly:f.mode==='connectivity-only'});
 assert.deepEqual(r.stages.map(({chain,colors,removed,score})=>({chain,colors,removed,score})),f.expected.chain_steps);
 assert.equal(r.gain,f.expected.tsu_style_score_candidate);assert.equal(r.remaining,f.expected.remaining);assert.equal(r.removed,f.expected.total_removed);assert.deepEqual(r.rows,f.actual.rows);
});
for(const f of fixture('high-chain-reference-20261216.json').results)test(f.id,()=>{
 const r=resolveChains(create(f.rows));assert.equal(r.stages.length,19);assert.equal(r.gain,175080);assert.equal(r.remaining,0);assert.equal(r.removed,76);
 assert.deepEqual(r.stages.map(s=>s.after),f.result.stages.map(s=>s.after));
 assert.equal(r.events.filter(e=>e.type==='ERASE').length,19);assert.equal(r.events.filter(e=>e.type==='ALL_CLEAR').length,1);
});
test('hidden row excluded, defeat center only',()=>{const b=create();b[0]=[...'AAAA..'];assert.equal(groups(b).length,0);assert.equal(defeated(b),true);b[0][2]='.';assert.equal(defeated(b),false);});
test('axis upper bound, child discard, duplicate LOCK',()=>{const b=create(),p=spawn('AB');p.y=-2;assert.equal(valid(b,p),false);p.y=-1;assert.equal(valid(b,p),true);assert.deepEqual(applyPair(b,p),{discard:1});assert.throws(()=>applyPair(b,p));assert.equal(b[0][2],'A');});
test('wall and floor kicks',()=>{const b=create(),p=spawn('AB');p.x=0;assert.equal(rotate(b,p,-1,1),true);assert.equal(p.x,1);p.x=2;p.y=11;p.r=1;assert.equal(rotate(b,p,1,2),true);assert.equal(p.y,10);});
test('quick turn 1..15 and expiry',()=>{for(const delay of [0,1,15,16]){const b=create(),p=spawn('AB');p.y=5;b[6][1]=b[6][3]='C';assert.equal(rotate(b,p,1,1),false);assert.equal(rotate(b,p,1,1+delay),delay>=1&&delay<=15);}});
test('contact 30, no duplicate lock',()=>{const b=create(),p=spawn('AB');p.y=11;for(let i=1;i<=30;i++)assert.equal(stepPair(b,p,{},i).lock,i===30);applyPair(b,p);assert.throws(()=>stepPair(b,p));});
test('soft descent only beyond previous depth',()=>{const b=create(),p=spawn('AB');for(let i=1;i<=3;i++)assert.equal(stepPair(b,p,{soft:true},i).delta,i===3?1:0);p.y=0;for(let i=4;i<=6;i++)assert.equal(stepPair(b,p,{soft:true},i).delta,0);});
test('seed 1 exact opening and following pairs',()=>{const g=generator(1);assert.equal(g.words,0);const o=g.opening();assert.equal(o.current,'BE');assert.equal(o.next,'DD');assert.equal(g.words,5);assert.deepEqual(Array.from({length:8},()=>g.next()),['DB','ED','BD','CB','CD','CB','DD','BD']);assert.equal(g.words,21);assert.throws(()=>generator(0));assert.throws(()=>secureSeed({getRandomValues:a=>a.fill(0)}));});
