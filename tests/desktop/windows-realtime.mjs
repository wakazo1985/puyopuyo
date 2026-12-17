// Run the same 02-F/G/J probes on the packaged executable, not a browser.
// Existing Python browser suites remain unchanged; exact JS literals are exported.
import {_electron as electron} from 'playwright';
import assert from 'node:assert/strict';
import {readFile,mkdtemp,rm} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {tmpdir} from 'node:os';
import {join,resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import vm from 'node:vm';
const here=dirname(fileURLToPath(import.meta.url)),root=resolve(here,'../..');
const exe=resolve(process.argv[2]);
const build=JSON.parse(await readFile(resolve(process.argv[3]),'utf8'));
assert.equal(createHash('sha256').update(await readFile(exe)).digest('hex'),build.exeSha256);
const exported=JSON.parse(execFileSync('python',[join(here,'export-probes.py')],{encoding:'utf8'}));
// Playwright's JS API distinguishes function objects from string expressions.
// Compile the fixed repo literals in Node, outside the renderer/CSP boundary.
// Pass actual functions so setup executes and evaluate receives its argument.
const probes=Object.fromEntries(Object.entries(exported).map(([name,body])=>{
 if(name==='padInit')return [name,body];
 const fn=vm.runInThisContext('('+body+')',{filename:'original-probe-'+name+'.js'});
 assert.equal(typeof fn,'function',name);
 return [name,fn];
}));
const cases=JSON.parse(await readFile(join(root,'docs/01/test_data/high-chain-reference-20261216.json'),'utf8')).results.slice(0,5);
assert.equal(cases.length,5);
const base='chainpuzzle://local/puyopuyo/';
const results={},failures=[];
const report=(probe,data)=>console.log(JSON.stringify({stage:'02-L',probe,...data,physical:'NOT_RUN'}));
async function withApp(fn,{monitor=false,injectPad=false}={}){
 const profile=await mkdtemp(join(tmpdir(),'chain-desktop-realtime-'));
 const errors=[],external=[],writes=[],sockets=[];
 let proc,page,cdp;
 try{
  proc=await electron.launch({executablePath:exe,args:[`--user-data-dir=${profile}`],timeout:60000});
  page=await proc.firstWindow({timeout:60000});
  page.on('pageerror',e=>errors.push(String(e)));
  page.on('request',r=>{if(!r.url().startsWith(base)&&!r.url().startsWith('blob:')&&!r.url().startsWith('data:'))external.push(r.url());if(!['GET','HEAD'].includes(r.method()))writes.push(r.method()+' '+r.url());});
  page.on('websocket',ws=>sockets.push(ws.url()));
  const ready=async()=>{
   await page.locator('#storage-notice[data-loaded=true]').waitFor({state:'attached'});
   assert.equal(await page.locator('#storage-notice').getAttribute('data-ready'),'true');
   await page.locator('#screen-TITLE').waitFor({state:'visible'});
   assert.equal(page.url(),base);
  };
  await ready();
  if(injectPad){await page.addInitScript(probes.padInit);await page.reload();await ready();}
  if(monitor){
   // Test-only instrumentation: the existing AudioWorklet monitor uses a blob
   // script; release CSP deliberately disallows it. Only this disposable test
   // document bypasses CSP. Product transitions run separately with CSP intact.
   cdp=await page.context().newCDPSession(page);
   await cdp.send('Page.setBypassCSP',{enabled:true});
   await page.reload();await ready();
  }
  await page.bringToFront();
  const value=await fn(page);
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);assert.deepEqual(writes,[]);assert.deepEqual(sockets,[]);
  return value;
 }catch(e){
  let state;try{state=await page?.evaluate(()=>({screen:document.querySelector('#screens')?.dataset.screen,game:document.querySelector('#game-input')?.dataset.state,audio:document.querySelector('#audio-notice')?.outerHTML,context:window.Howler?.ctx?.state}));}catch{}
  console.error(JSON.stringify({stage:'02-L',diagnostic:String(e),state,errors,external,writes,sockets}));
  throw e;
 }finally{
  if(cdp){await cdp.send('Page.setBypassCSP',{enabled:false}).catch(()=>{});await cdp.detach().catch(()=>{});}
  if(proc)await proc.close();
  await rm(profile,{recursive:true,force:true,maxRetries:5,retryDelay:300});
 }
}
const screen=(page,s)=>page.waitForFunction(s=>document.querySelector('#screens').dataset.screen===s,s);
const click=(page,a)=>page.locator(`.screen:visible [data-action="${a}"]`).click();
const waitAudio=(page,s)=>page.waitForFunction(s=>document.querySelector('#audio-notice').dataset.bgmPlaying===s,s);
function metric(s,n,p95,max){
 assert.equal(s.n,n);assert(Number.isFinite(s.p95)&&Number.isFinite(s.max));assert(s.p95<=p95,JSON.stringify(s));if(max!==undefined)assert(s.max<=max,JSON.stringify(s));
}
async function run(name,fn){
 try{const data=await fn();results[name]='PASS';report(name,{status:'PASS',data});}
 catch(e){results[name]='FAIL';failures.push(name);report(name,{status:'FAIL',error:String(e),stack:e.stack});}
}
await run('chain-realtime',()=>withApp(async page=>{
 await page.evaluate(probes.chainSetup);await page.locator('#realtime-unlock').click();
 await page.waitForFunction(()=>realSE.state==='UNLOCKED');
 const r=await page.evaluate(probes.chain,cases);
 report('chain-raw',{data:r});
 for(const key of ['event','draw','outputEstimate'])metric(r[key],95,80,150);
 assert.equal(r.boards.length,5);assert(r.boards.every(b=>b.stages===19&&b.score===175080));
 return {boards:r.boards,event:r.event,draw:r.draw,outputEstimate:r.outputEstimate,scope:'software and output timestamp estimation, no physical audio/display'};
}));
await run('chain-signal',()=>withApp(async page=>{
 await page.evaluate(probes.signalSetup);await page.locator('#signal-unlock').click();
 await page.waitForFunction(()=>signalAudio.state==='UNLOCKED');
 const digital=await page.evaluate(probes.signal);
 assert.equal(digital.samples.length,19);assert.equal(digital.adjacent.length,18);
 await page.evaluate(probes.htmlSetup);await page.locator('#html-unlock').click();
 await page.waitForFunction(()=>htmlAudio.state==='UNLOCKED');
 const html=[];
 for(let i=1;i<=19;i++){
  const slot='chain.'+i;
  await page.locator('#html-play').evaluate((e,s)=>e.dataset.slot=s,slot);
  await page.locator('#html-play').click();
  await page.waitForFunction(id=>htmlAudio.trace.some(e=>e.type==='play'&&e.id===id),slot,{timeout:5000});
  html.push(slot);
 }
 await page.evaluate(()=>htmlAudio.dispose());
 return {digital,html};
}));
await run('input-latency',()=>withApp(async page=>{
 await click(page,'settings');await click(page,'controls');await click(page,'pad');await screen(page,'PAD_SELECT');
 await page.locator(".screen:visible [data-pad-index='0']").click();await screen(page,'PAD_EDIT');
 for(const s of ['PAD_SELECT','CONTROLS','SETTINGS','TITLE']){await click(page,'back');await screen(page,s);}
 const result={};
 for(const source of ['keyboard','gamepad']){
  const samples=[];
  for(let i=0;i<4;i++){
   await click(page,'start');await screen(page,'PLAY');
   await page.waitForFunction(()=>document.querySelector('#game-input').dataset.state==='FALLING');
   samples.push(...await page.evaluate(probes.input,source));
   await page.keyboard.press('Escape');await screen(page,'PAUSE');
   await click(page,'title');await page.locator('#modal [data-yes]').click();await screen(page,'TITLE');
  }
  assert.equal(samples.length,100);assert(samples.every(x=>x.draws>0));
  const groups={};
  for(const name of ['nonsoft','soft']){
   const v=samples.filter(x=>(x.action==='soft')===(name==='soft')).map(x=>x.ms).sort((a,b)=>a-b);
   groups[name]={n:v.length,p95:v[Math.ceil(v.length*.95)-1],max:v.at(-1)};
  }
  report('input-raw',{source,groups,samples});
  metric(groups.nonsoft,80,50,100);metric(groups.soft,20,100);
  result[source]=groups;
 }
 return {groups:result,scope:'synthetic keyboard events and injected Gamepad API snapshots to actual render, not physical'};
},{injectPad:true}));
await run('bgm-transitions',()=>withApp(async page=>{
 const notice=page.locator('#audio-notice');
 assert.notEqual(await notice.getAttribute('data-bgm-playing'),'true');
 await page.locator('#screen-TITLE [data-action=help]').click();
 await page.waitForFunction(()=>document.querySelector('#audio-notice').dataset.bgm==='bgm.title'&&document.querySelector('#audio-notice').dataset.bgmPlaying==='true');
 await page.locator('#screen-HELP [data-action=back]').click();
 await page.locator('#screen-TITLE [data-action=start]').click();
 await page.waitForFunction(()=>document.querySelector('#audio-notice').dataset.bgm==='bgm.play'&&document.querySelector('#audio-notice').dataset.bgmPlaying==='true');
 await page.locator('#pause-button').click();await waitAudio(page,'false');
 await page.locator('#screen-PAUSE [data-action=resume]').click();await waitAudio(page,'true');
 return {title:true,play:true,pause:true,resume:true,releaseCspIntact:true};
}));
await run('bgm-two-real-loops',()=>withApp(async page=>{
 await page.evaluate(probes.bgmSetup);await page.locator('#music-test').click();
 const r=await page.evaluate(probes.bgm);
 assert.equal(r.loops.length,2);assert(r.loops.every(x=>x.count===2));
 return {...r,monitorOnlyCspBypass:true};
},{monitor:true}));
report('summary',{results,failures,exeSha256:build.exeSha256});
assert.deepEqual(failures,[]);
