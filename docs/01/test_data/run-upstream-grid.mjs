// Research only. Node.js v22.16.0, no runtime packages.
import {readFileSync} from 'node:fs';
import Grid from '../third_party/sergiss-grid/grid.mjs';
import Pair from '../third_party/sergiss-grid/research-only/pair.js';
import {run} from './verify-upstream-grid.mjs';
const fixtures=['TC-R01','TC-R02','TC-R03','TC-R04','TC-R05','TC-R06','TC-R11','edge-fixtures'].map(n=>JSON.parse(readFileSync(new URL(n+'.json',import.meta.url),'utf8')));
const result=run(Grid,Pair,fixtures);
const reproduced=result.results.length===14&&result.results.every(c=>c.pass)&&result.limitations.length===3&&result.limitations.every(c=>!c.pass);
console.log(JSON.stringify({scope:'upstream research, not game implementation',reproduced,...result},null,2));
if(!reproduced)process.exitCode=1;
