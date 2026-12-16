import {test} from 'node:test';import assert from 'node:assert/strict';import {BGM,slotFor} from '../../src/app/audio/bgm.mjs';
test('01 three independent BGM IDs with two stock sources',()=>{assert.deepEqual(Object.keys(BGM),['bgm.title','bgm.play','bgm.result']);assert.deepEqual(BGM['bgm.title'],BGM['bgm.result']);assert.notDeepEqual(BGM['bgm.title'],BGM['bgm.play']);for(const s of ['TITLE','HELP','SETTINGS','AUDIO','IMAGES'])assert.equal(slotFor(s),'bgm.title');for(const s of ['READY','FALLING','ERASE','GRAVITY','PLAY'])assert.equal(slotFor(s),'bgm.play');assert.equal(slotFor('PAUSE'),null);assert.equal(slotFor('OVER'),null);assert.equal(slotFor('RESULT'),'bgm.result');});

import {BGMController} from '../../src/app/audio/bgm.mjs';
import {AudioManager} from '../../src/app/audio/manager.mjs';
// Deterministic asynchronous Howl double: production browser checks remain mandatory.
class MockHowl{
 constructor(opts){this.opts=opts;this.running=false;this.loaded=false;this.pos=0;this.calls=[];}
 load(){this.calls.push('load');}
 complete(){this.loaded=true;this.opts.onload();}
 play(id){this.calls.push('play');this.running=true;return id??123;}
 emitPlay(){this.opts.onplay(123);}
 pause(){this.calls.push('pause');this.running=false;}
 stop(){this.calls.push('stop');this.running=false;}
 unload(){this.calls.push('unload');}
 playing(){return this.running;}
 seek(){return this.pos;}
 volume(x){this.gain=x;}
}
function owner(){return {state:'UNLOCKED',bgm:.7,Howl:MockHowl,note(){},warn(){}};}
test('late play callback during pause must clear pending and permit same-voice resume',()=>{
 const m=new BGMController(owner());try{m.reconcile();const v=m.voice;v.h.complete();assert.equal(v.pending,true);m.sceneChanged('PAUSE');v.h.emitPlay();assert.equal(v.pending,false);assert.equal(v.h.playing(),false);m.sceneChanged('READY');assert.notEqual(m.voice,v);m.voice.h.complete();const v2=m.voice;v2.h.emitPlay();m.sceneChanged('PAUSE');v2.h.emitPlay();m.sceneChanged('FALLING');assert.equal(m.voice,v2);assert.equal(v2.h.playing(),true);}finally{m.dispose();}
});
test('stale load callbacks never start old track after scene switch',()=>{
 const m=new BGMController(owner());try{m.reconcile();const old=m.voice;m.sceneChanged('READY');old.h.complete();assert.ok(!old.h.calls.includes('play'));assert.ok(old.h.calls.includes('unload'));assert.equal(m.slot,'bgm.play');}finally{m.dispose();}
});
test('OGG failure while paused prepares WAV, without playing until resumed',()=>{
 const m=new BGMController(owner());try{m.sceneChanged('READY');const old=m.voice;m.sceneChanged('PAUSE');old.h.opts.onloaderror();const wav=m.voice;assert.equal(wav.h.opts.format[0],'wav');wav.h.complete();assert.ok(!wav.h.calls.includes('play'));m.sceneChanged('FALLING');assert.ok(wav.h.calls.includes('play'));}finally{m.dispose();}
});
test('stale unlock Promise cannot restore audio after suspend',async()=>{
 let resume;const ctx={state:'suspended',resume:()=>new Promise(r=>{resume=r;})};const a=new AudioManager({Howl:MockHowl,Howler:{ctx,volume(){},mute(){}},enableBGM:true});try{const p=a.unlock();a.suspend();ctx.state='running';resume();assert.equal(await p,false);assert.equal(a.state,'SUSPENDED');assert.equal(a.music.voice,null);}finally{a.dispose();}
});
test('denied audio permission does not start BGM and retry can succeed',async()=>{
 const ctx={state:'suspended',resume:async()=>{throw Error('denied');}};const a=new AudioManager({Howl:MockHowl,Howler:{ctx,volume(){},mute(){}},enableBGM:true});try{assert.equal(await a.unlock(),false);assert.equal(a.state,'LOCKED');assert.equal(a.music.voice,null);ctx.resume=async()=>{ctx.state='running';};assert.equal(await a.unlock(),true);assert.equal(a.music.slot,'bgm.title');}finally{a.dispose();}
});
