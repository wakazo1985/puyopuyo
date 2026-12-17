import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,readdirSync} from 'node:fs';
import {join,relative} from 'node:path';
import {fileURLToPath} from 'node:url';
import {FLOW,SLOTS} from '../../src/app/ui/flow.mjs';
import {Session} from '../../src/app/core/session.mjs';
import {create} from '../../src/app/core/board.mjs';
import {spawn,stepPair} from '../../src/app/core/pair.mjs';
import {generator} from '../../src/app/core/random.mjs';
import {SE,EVENT_SE} from '../../src/app/audio/se.mjs';
import {BGM} from '../../src/app/audio/bgm.mjs';
import {DEFAULTS} from '../../src/app/input/actions.mjs';

const root=fileURLToPath(new URL('../../',import.meta.url));
const read=p=>readFileSync(join(root,p),'utf8');
const json=p=>JSON.parse(read(p));
const walk=p=>readdirSync(join(root,p),{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(join(p,e.name)):[join(p,e.name)]);
const authored=walk('src').filter(p=>/\.(?:mjs|css|html)$/.test(p)&&!p.includes('/vendor/')).sort();
const code=authored.map(path=>({path,text:read(path)}));
const scan=pattern=>code.flatMap(({path,text})=>text.split('\n').flatMap((line,i)=>pattern.test(line)?[{path,line:i+1,match:line.slice(0,180)}]:[]));
const statesAndEvents=Object.entries(FLOW).flatMap(([state,events])=>[state,...Object.keys(events),...Object.values(events)]);
const manifest=json('docs/01/assets/ASSET_MANIFEST.json');
const trace=json('docs/01/HANDOFF_TRACE_CURRENT_20261216.json');
const slots=manifest.assetSlots.map(({id,role})=>({id,role}));
const ids=slots.map(x=>x.id);
const titleKeys=['credits','help','seedFailure','settings','start'];
const settingsKeys=['audio','back','controls','display','images','storage'];
const screenSource=read('src/app/ui/screens.mjs');
const schema=read('src/app/storage/schema.mjs');
const build=read('scripts/build.mjs');
const workflow=read('.github/workflows/02-a-smoke.yml');

test('02-K: 01-F accepted/excluded feature records remain fixed',()=>{
 const excluded=trace.rows.filter(x=>x.decision==='不採用').map(x=>x.id).sort();
 assert.deepEqual(excluded,['AUDIO-029','IMG-036','IMG-037','INPUT-042','RULE-010','SET-047','UI-018']);
 assert.equal(trace.rows.find(x=>x.id==='RULE-009').decision,'採用');
 assert.equal(trace.rows.length,61);
});

test('TC-M01: single start route, existing fixed rules, deterministic start-to-result',()=>{
 assert.deepEqual(Object.keys(FLOW.TITLE).sort(),titleKeys);
 assert.equal(FLOW.TITLE.start,'READY');
 assert.deepEqual(Object.keys(FLOW.SETTINGS).sort(),settingsKeys);
 assert.deepEqual(statesAndEvents.filter(v=>/difficulty|modeSelect|practice|timed|challenge|specialMode/i.test(v)),[]);
 const board=create(),pair=spawn('AB');
 for(let i=1;i<36;i++)stepPair(board,pair,{},i);
 assert.equal(pair.y,0);stepPair(board,pair,{},36);assert.equal(pair.y,1);
 const soft=spawn('AB');
 for(let i=1;i<3;i++)stepPair(board,soft,{soft:true},i);
 assert.equal(soft.y,0);stepPair(board,soft,{soft:true},3);assert.equal(soft.y,1);
 const rng=generator(17),opening=rng.opening();
 assert.equal(opening.pool.length,3);
 assert.ok([...opening.current+opening.next].every(c=>opening.pool.includes(c)));
 const colors=new Set();for(let i=0;i<100;i++)for(const c of rng.next())colors.add(c);
 assert.equal(colors.size,5);
 function play(){const results=[];const s=new Session({onResult:n=>results.push(n)});assert.equal(s.start(17),true);
    let ticks=0;while(s.state!=='RESULT'&&ticks++<30000)s.tick();
    assert.equal(s.state,'RESULT');assert.equal(results.length,1);assert.equal(results[0],s.score);return {ticks,score:s.score,events:s.events};}
 assert.deepEqual(play(),play());
});

test('TC-M02: no local/AI/online opponent or external network runtime',()=>{
 assert.deepEqual(statesAndEvents.filter(v=>/multiplayer|competitive|matchmaking|opponent|versus|garbage|online/i.test(v)),[]);
 assert.deepEqual(scan(/\b(?:multiplayer|matchmaking|opponent|garbage|versus|WebSocket|RTCPeerConnection|XMLHttpRequest|EventSource|sendBeacon)\b|\bfetch\s*\(/i),[]);
 assert.deepEqual(scan(/(?:対戦|おじゃま|難易度|オンラインランキング)/),[]);
 const instances=scan(/\bnew\s+Session\s*\(/);
 assert.equal(instances.length,1);assert.equal(instances[0].path,'src/app/input/keyboard.mjs');
});

test('TC-U05: Japanese UI with no language selection',()=>{
 assert.match(read('src/index.html'),/<html lang="ja">/);
 assert.match(screenSource,/ゲーム開始/);assert.match(screenSource,/遊び方/);
 assert.match(screenSource,/設定/);
 assert.deepEqual(statesAndEvents.filter(v=>/locale|language|i18n/i.test(v)),[]);
 assert.deepEqual(scan(/\b(?:i18n|locale|languageSelect)\b|navigator\.language|言語切替/),[]);
});

test('TC-A12: no voice/reading or movement-only SE; retain all approved sound slots',()=>{
 assert.deepEqual(Object.keys(SE).sort(),ids.filter(x=>x.startsWith('chain.')||x.startsWith('se.')).sort());
 assert.equal(Object.keys(SE).length,30);
 assert.deepEqual(Object.keys(BGM).sort(),ids.filter(x=>x.startsWith('bgm.')).sort());
 assert.equal(Object.keys(BGM).length,3);
 assert.equal(Object.hasOwn(EVENT_SE,'MOVE'),false);
 assert.deepEqual(scan(/\b(?:speechSynthesis|SpeechSynthesisUtterance|SpeechRecognition|voiceSelect|voiceSlot)\b|読み上げ|専用ボイス/),[]);
});

test('TC-I05: 38 individual assets and all four explicit batch editors, no theme/background slot',()=>{
 assert.deepEqual(SLOTS,slots);
 assert.equal(new Set(ids).size,38);
 assert.equal(ids.filter(x=>x.startsWith('puyo.color.')).length,5);
 assert.deepEqual(ids.filter(x=>/theme|background|voice/i.test(x)),[]);
 for(const [group,batch] of [['IMAGES','BATCH_IMAGE'],['CHAIN','BATCH_CHAIN'],['NORMAL','BATCH_NORMAL'],['BGM','BATCH_BGM']]) {
   assert.equal(FLOW[group].batch,batch);
   assert.ok(FLOW[batch]);
 }
 assert.match(screenSource,/一括割当て/);
 assert.deepEqual(statesAndEvents.filter(v=>/theme|background|preset/i.test(v)),[]);
 assert.deepEqual(scan(/\b(?:themeSelect|userBackground|backgroundUpload|themePreset)\b|テーマ選択|背景差し替え/),[]);
});

test('TC-C04 (scope): PC keyboard/controller remain, no touch-only controls',()=>{
 assert.equal(Object.keys(DEFAULTS.game).length+Object.keys(DEFAULTS.menu).length,10);
 assert.ok(FLOW.PAD_SELECT&&FLOW.PAD_EDIT&&FLOW.PAD_CAPTURE);
 assert.deepEqual(scan(/\b(?:touchMode|touchAlign|touchstart|touchmove|touchend|ontouch|TouchEvent|maxTouchPoints|virtualTouchPad)\b|touch-action\s*:/i),[]);
});

test('TC-S03 (scope): local storage only, no import/export UI or persistent device index',()=>{
 assert.deepEqual(Object.keys(FLOW.STORAGE).sort(),['back','resetAssets','resetRecord','resetSettings']);
 assert.deepEqual(statesAndEvents.filter(v=>/importData|exportData|syncData|backupFile/i.test(v)),[]);
 assert.deepEqual(scan(/\b(?:importData|exportData|syncData|downloadBackup|uploadBackup)\b|自動輸出入/),[]);
 assert.match(schema,/STORE='records'/);
 assert.match(schema,/gamepad:\{version:1,profiles:\[\]\}/);
 assert.match(screenSource,/自動バックアップ・別端末同期なし/);
});

test('TC-P05 (source/dependencies): static local runtime and no deployment workflow',()=>{
 assert.match(build,/runtime: \['howler@2\.2\.4', 'idb-keyval@6\.3\.0'\]/);
 assert.deepEqual(scan(/\b(?:fetch\s*\(|WebSocket|RTCPeerConnection|XMLHttpRequest|EventSource|sendBeacon)\b|https?:\/\//i),[]);
 for(const {path,text} of code.filter(x=>x.path.endsWith('.mjs'))) {
   for(const match of text.matchAll(/(?:\bfrom\s+|\bimport\s*)['"]([^'"]+)['"]/g)){
     assert.ok(match[1].startsWith('.'),path+': nonlocal module '+match[1]);
   }
 }
 assert.doesNotMatch(workflow,/deploy-pages|upload-pages-artifact|gh-pages|pages:\s*write/);
 assert.equal(authored.length,code.length);
});
