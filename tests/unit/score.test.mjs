import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {stageScore,addScore} from '../../src/app/core/score.mjs';
test('185500 arithmetic event upper bound, not a reachable board',()=>{const f=JSON.parse(readFileSync(new URL('../../docs/01/test_data/maximum-score-event-vector-20261216.json',import.meta.url),'utf8'));let total=0;for(const s of f.stages){const n=stageScore(s.chain,[{color:'A',cells:Array(s.group).fill(null)}]);assert.equal(n,s.score);total=addScore(total,n);}assert.equal(total,f.total);});
test('safe integer saturation and invalid input',()=>{assert.equal(addScore(Number.MAX_SAFE_INTEGER-1,2),Number.MAX_SAFE_INTEGER);assert.equal(addScore(10,20),30);for(const n of [-1,NaN,Infinity,0.5])assert.throws(()=>addScore(n,1));});
