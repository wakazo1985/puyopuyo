import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {create,resolveChains,openingPairs,advancePair} from '../../src/app/core/rules.mjs';
import {groups,gravity,defeated} from '../../src/app/core/board.mjs';
import {spawn,rotate,valid,stepPair,applyPair} from '../../src/app/core/pair.mjs';
import {generator,secureSeed} from '../../src/app/core/random.mjs';
const fixture=name=>JSON.parse(readFileSync(new URL('../../docs/01/test_data/'+name,import.meta.url),'utf8'));
const pose=p=>[p.x,p.y,p.r];
const set=(p,q)=>{[p.x,p.y,p.r]=q;p.deepest=p.y;return p;};
const boardAt=occupied=>{const b=create();for(const [x,y] of occupied)b[y+1][x]='C';return b;};
const blocked=(x=2,y=5)=>boardAt([[x-1,y],[x+1,y]]);
for(const f of fixture('movement-reference-20261216.json').rotation)test('TC-R07 '+f.name,()=>{
 const b=boardAt(f.occupied),p=set(spawn('AB'),f.p);
 // Legacy ceiling case places the axis at y=-2, prohibited by final RULE_SPEC §1/14.
 if(f.p[1]===-2){assert.equal(valid(b,p),false);return;}
 rotate(b,p,f.dir,1);assert.deepEqual(pose(p),f.expect);assert.ok(valid(b,p));
});
for(const r of [0,2])for(const d of [-1,1])for(const reverse of [false,true])for(let delay=1;delay<=20;delay++){
 test('quick turn '+r+' '+d+' '+reverse+' '+delay,()=>{
 const b=blocked(),p=set(spawn('AB'),[2,5,r]);assert.equal(rotate(b,p,d,1),false);
 const success=rotate(b,p,reverse?-d:d,1+delay),expected=!reverse&&delay<=15;
 assert.equal(success,expected);assert.deepEqual(pose(p),expected?[2,5+(r===0?-1:1),(r+2)%4]:[2,5,r]);assert.ok(valid(b,p));
 });
}
test('quick turn clears on dual rotation, descent, successful horizontal move',()=>{
 let b=blocked(),p=set(spawn('AB'),[2,5,0]);rotate(b,p,1,1);stepPair(b,p,{cw:true,ccw:true},2);assert.equal(p.quick,null);
 b=blocked();p=set(spawn('AB'),[2,5,0]);rotate(b,p,1,1);p.phase=35;stepPair(b,p,{},2);assert.equal(p.quick,null);
 b=blocked();p=set(spawn('AB'),[2,5,0]);rotate(b,p,1,1);b[6][1]='.';stepPair(b,p,{left:true},2);assert.equal(p.quick,null);
});
test('TC-R07 seventh recontact no lock, eighth locks once',()=>{
 const b=boardAt([[2,9],[2,10],[2,11]]),p=set(spawn('AB'),[2,8,0]);let tick=0;
 assert.equal(stepPair(b,p,{},++tick).lock,false);
 for(let i=1;i<=8;i++){assert.equal(stepPair(b,p,{left:true},++tick).lock,false);assert.equal(stepPair(b,p,{right:true},++tick).lock,i===8);assert.equal(p.recontacts,i);assert.equal(p.contact,i+1);}
 assert.throws(()=>stepPair(b,p,{},++tick));applyPair(b,p);assert.throws(()=>applyPair(b,p));
});
test('TC-R07 both lock thresholds simultaneously',()=>{const b=create(),p=set(spawn('AB'),[2,11,0]);Object.assign(p,{contact:29,recontacts:7,ever:true,grounded:false});assert.equal(stepPair(b,p,{},1).lock,true);assert.equal(p.contact,30);assert.equal(p.recontacts,8);applyPair(b,p);assert.throws(()=>applyPair(b,p));});
test('TC-R08 blocked spawn after resolution consumes zero random output',()=>{
 const g=generator(1),o=openingPairs(g),b=create();for(let y=0;y<=11;y++)b[y+1][2]='ABCDE'[y%5];assert.ok(resolveChains(b).defeated);const words=g.words;assert.deepEqual(advancePair(b,o.next,g),{gameOver:true,current:null,next:null});assert.equal(g.words,words);
});
test('TC-R08 other column upper cell not defeat, NEXT promoted +2 words',()=>{
 const g=generator(1),o=openingPairs(g),b=create();b[1][0]='A';assert.equal(defeated(b),false);assert.deepEqual(advancePair(b,o.next,g),{gameOver:false,current:'DD',next:'DB'});assert.equal(g.words,7);
});
test('TC-R12 hidden row excluded from group and gravity participates',()=>{
 const b=boardAt([[0,-1],[0,0],[0,1],[0,2]]);assert.equal(groups(b).length,0);
 const c=boardAt([[0,-1]]);assert.deepEqual(gravity(c),[{x:0,y:-1,to:11,color:'C'}]);assert.equal(c[12][0],'C');
});
test('TC-R12 65536 fixed seeds obey opening color limit and draw count',()=>{
 for(let i=1;i<=65536;i++){const g=generator(i),o=openingPairs(g);assert.ok(new Set(o.current+o.next).size<=3);assert.ok(g.words>=5&&g.words<=68);}
});
test('TC-R12 raw xorshift vector',()=>{const f=fixture('movement-reference-20261216.json'),g=generator(f.seed);assert.deepEqual(f.words.map(()=>g.draw()),f.words);});
test('TC-R12 seed API errors and retry',()=>{let n=0;assert.equal(secureSeed({getRandomValues:a=>a[0]=++n===3?123:0}),123);assert.equal(n,3);assert.throws(()=>secureSeed({getRandomValues(){throw Error('denied');}}));});
test('TC-R09 three soft-drop cells, no gain at floor',()=>{const b=create(),p=spawn('AB');let gain=0;for(let i=1;i<=9;i++)gain+=stepPair(b,p,{soft:true},i).delta;assert.equal(gain,3);p.y=11;p.deepest=11;p.phase=0;for(let i=10;i<=15;i++)assert.equal(stepPair(b,p,{soft:true},i).delta,0);});
