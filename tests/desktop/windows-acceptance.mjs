// Packaged EXE integration: reuse storage_acceptance.py and gamepad.py's
// existing UI routes, fixture IDs, native DB assertions and snapshot tests.
// Physical gamepad/display/speaker/performance are explicitly NOT_RUN.
import {_electron as electron} from 'playwright';
import assert from 'node:assert/strict';
import {readFile,mkdtemp,rm} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {tmpdir} from 'node:os';
import {join,resolve,dirname,extname} from 'node:path';
const exe=resolve(process.argv[2]);
const summary=JSON.parse(await readFile(resolve(process.argv[3]),'utf8'));
const digest=b=>createHash('sha256').update(b).digest('hex');
assert.equal(digest(await readFile(exe)),summary.exeSha256);
const gameRoot=join(dirname(exe),'resources','app','game');
const profile=await mkdtemp(join(tmpdir(),'chain-desktop-acceptance-'));
const base='chainpuzzle://local/puyopuyo/';
let proc,page;
const errors=[],external=[],writes=[],sockets=[],completed=[];
const groups=[['IMAGES','puyo.color.'],['CHAIN','chain.'],['NORMAL','se.'],['BGM','bgm.']];
const report=(name,detail)=>{completed.push(name);console.log(JSON.stringify({stage:'02-L',desktopAcceptance:name,detail}));};
const click=a=>page.locator(`.screen:visible button[data-action="${a}"]`).click();
const screen=s=>page.waitForFunction(s=>document.querySelector('#screens')?.dataset.screen===s,s);
async function ready(){
 await page.locator('#storage-notice[data-loaded=true]').waitFor({state:'attached'});
 assert.equal(await page.locator('#storage-notice').getAttribute('data-ready'),'true',await page.locator('#storage-notice').textContent());
 await screen('TITLE');
}
async function launch(){
 proc=await electron.launch({executablePath:exe,args:[`--user-data-dir=${profile}`],timeout:60000});
 page=await proc.firstWindow({timeout:60000});
 page.on('pageerror',e=>errors.push(String(e)));
 page.on('request',r=>{if(!r.url().startsWith(base)&&!r.url().startsWith('blob:')&&!r.url().startsWith('data:'))external.push(r.url());if(!['GET','HEAD'].includes(r.method()))writes.push(r.method()+' '+r.url());});
 page.on('websocket',ws=>sockets.push(ws.url()));
 await ready();assert.equal(page.url(),base);
 await page.bringToFront();
}
const snapshot=()=>page.evaluate(async()=>{
 const {Storage}=await import('./app/storage/store.mjs');const db=new Storage(),rows=await db.rows(),out={};
 for(const [key,r] of rows){if(!String(key).startsWith('asset:')||r.mode!=='custom')continue;
  const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',await r.blob.arrayBuffer())),n=>n.toString(16).padStart(2,'0')).join('');
  out[key]={hash,bytes:r.blob.size,name:r.displayName,mode:r.mode};
  if(Object.values(r).some(v=>typeof v==='string'&&v.startsWith('blob:')))throw Error('persisted URL');
 }
 db.close();return {assets:out,meta:rows.get('meta')};
});
const omit=(obj,key)=>Object.fromEntries(Object.entries(obj).filter(([k])=>k!==key));
const total=assets=>Object.values(assets).reduce((n,x)=>n+x.bytes,0);
async function openGroup(group){if(group==='CHAIN')await click('audio');await click(group.toLowerCase());await screen(group);}
async function assetsTest(){
 await launch();
 const slots=await page.evaluate(async()=>{
   const {COLORS}=await import('./app/assets/resolve.mjs');
   const {SE}=await import('./app/audio/se.mjs');
   const {BGM}=await import('./app/audio/bgm.mjs');
   return {...Object.fromEntries(Object.values(COLORS).map(x=>[x.id,x.path])),...SE,...Object.fromEntries(Object.entries(BGM).map(([k,v])=>[k,v[0]]))};
 });
 assert.equal(Object.keys(slots).length,38);
 const fixtures={};
 for(const [id,path] of Object.entries(slots)){
  const buffer=await readFile(join(gameRoot,...path.split('/')));
  fixtures[id]={name:id+extname(path),mimeType:'application/octet-stream',buffer};
 }
 const reads=await page.evaluate(async slots=>{
   const rows={};for(const [id,path] of Object.entries(slots)){
    const response=await fetch(path);
    if(response.status!==200)throw Error(id+' '+response.status);
    const raw=await response.arrayBuffer();
    rows[id]={bytes:raw.byteLength,hash:Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',raw)),n=>n.toString(16).padStart(2,'0')).join('')};
   }return rows;
 },slots);
 for(const [id,item] of Object.entries(fixtures))assert.deepEqual(reads[id],{bytes:item.buffer.length,hash:digest(item.buffer)},id);
 report('all 38 same-origin payload reads',Object.keys(reads).length);
 await click('settings');
 for(const [group,prefix] of groups){
  await openGroup(group);await click('batch');
  const ids=Object.keys(slots).filter(id=>id.startsWith(prefix));
  await page.locator('.screen:visible [data-file]').setInputFiles(ids.map(id=>fixtures[id]));
  const rows=page.locator('.screen:visible [data-rows] select');assert.equal(await rows.count(),ids.length);
  for(let i=0;i<ids.length;i++)await rows.nth(i).selectOption(ids[i]);
  await page.locator('.screen:visible [data-editor=validate]').click();
  await page.waitForFunction(()=>document.querySelector('.screen:not([hidden]) [data-message]')?.textContent.includes('全候補'));
  await page.locator('.screen:visible [data-editor=apply]').click();await screen(group);
  for(const id of ids)assert((await page.locator(`[data-slot-row="${id}"]`).innerText()).includes(fixtures[id].name),id);
  report('batch '+group,ids.length);await click('back');
 }
 const before=await snapshot();
 assert.equal(Object.keys(before.assets).length,38);assert.equal(before.meta.totalBytes,total(before.assets));
 for(const [id,item] of Object.entries(fixtures))assert.deepEqual(before.assets['asset:'+id],{hash:digest(item.buffer),bytes:item.buffer.length,name:item.name,mode:'custom'},id);
 await proc.close();proc=undefined;await launch();
 const after=await snapshot();assert.deepEqual(after,before);
 for(const [key,r] of Object.entries(after.assets))assert((await page.locator(`[data-slot-row="${key.slice(6)}"]`).textContent()).includes(r.name),key);
 report('all 38 native Blob hashes preserved across actual EXE process restart',{count:38,bytes:before.meta.totalBytes});
 await click('settings');await click('images');await screen('IMAGES');
 async function reject(slot,group,payload,pattern){
  await page.locator(`[data-slot="${slot}"]`).click();
  await page.locator('.screen:visible [data-file]').setInputFiles(payload);
  await page.waitForFunction(pattern=>new RegExp(pattern).test(document.querySelector('.screen:not([hidden]) [data-message]')?.textContent||''),pattern);
  assert(await page.locator('.screen:visible [data-editor=apply]').isDisabled());
  assert.deepEqual(await snapshot(),before);
  await page.locator('#modal [data-no]').click();
  await page.waitForFunction(()=>document.activeElement===document.querySelector('.screen:not([hidden]) [data-file]'));
  await page.locator('.screen:visible [data-editor=cancel]').click();await screen(group);
 }
 await reject('puyo.color.1','IMAGES',{name:'broken.png',mimeType:'image/png',buffer:Buffer.from('broken png')},'PNG形式');
 await reject('puyo.color.1','IMAGES',{name:'oversized.png',mimeType:'image/png',buffer:Buffer.alloc(2*1024*1024+1)},'容量超過');
 await click('back');await click('audio');await click('chain');await screen('CHAIN');
 await reject('chain.2','CHAIN',{name:'broken.mp3',mimeType:'audio/mpeg',buffer:Buffer.from('broken mp3')},'MP3');
 await reject('chain.2','CHAIN',{name:'oversized.wav',mimeType:'audio/wav',buffer:Buffer.alloc(2*1024*1024+1)},'容量超過');
 report('invalid and oversized files rejected without changing DB',4);
 await click('back');await click('back');
 let current=await snapshot(),individual={cancel:0,replace:0,reset:0};
 for(const [group,prefix] of groups){
  await openGroup(group);
  for(const [id,path] of Object.entries(slots)){
   if(!id.startsWith(prefix))continue;
   const name='individual-'+id+extname(path),payload={...fixtures[id],name};
   async function select(){
    await page.locator(`[data-slot="${id}"]`).click();
    await page.locator('.screen:visible [data-file]').setInputFiles(payload);
    await page.waitForFunction(name=>document.querySelector('.screen:not([hidden]) [data-meta]')?.textContent.includes(name),name);
   }
   await select();await page.locator('.screen:visible [data-editor=cancel]').click();await screen(group);
   assert.deepEqual(await snapshot(),current,id+' cancel');individual.cancel++;
   await select();await page.locator('.screen:visible [data-editor=apply]').click();await screen(group);
   const changed=await snapshot(),key='asset:'+id;
   assert.equal(changed.assets[key].name,name);assert.equal(changed.assets[key].hash,before.assets[key].hash);
   assert.equal(changed.meta.revision,current.meta.revision+1);
   assert.deepEqual(omit(changed.assets,key),omit(current.assets,key),id+' replacement isolates slot');
   individual.replace++;
   await page.locator(`[data-slot="${id}"]`).click();
   await page.locator('.screen:visible [data-editor=reset]').click();await page.locator('#modal [data-yes]').click();await screen(group);
   current=await snapshot();assert(!(key in current.assets));assert.deepEqual(current.assets,omit(changed.assets,key));
   assert.equal(current.meta.totalBytes,total(current.assets));individual.reset++;
  }
  report('individual '+group,{...individual});await click('back');
 }
 assert.deepEqual(individual,{cancel:38,replace:38,reset:38});assert.equal(Object.keys(current.assets).length,0);
 return {all38:38,restartHashesMatch:true,individual,rejected:4};
}
const padInit=()=>{
 const pad=index=>({index,id:'Test standard controller',mapping:'standard',connected:true,buttons:Array.from({length:16},()=>({value:0,pressed:false})),axes:[0,0,0,0]});
 window.testPads=[pad(0),null,pad(2)];
 window.setPadButton=(index,button,value)=>{window.testPads[index].buttons[button]={value,pressed:value>=.5};};
 window.testPad=pad;
 Object.defineProperty(Navigator.prototype,'getGamepads',{configurable:true,value(){return window.testPads;}});
};
async function padTest(){
 await page.addInitScript(padInit);await page.reload();await ready();await page.bringToFront();
 const press=(i,b,v=1)=>page.evaluate(([i,b,v])=>setPadButton(i,b,v),[i,b,v]);
 const tap=async(i,b)=>{await press(i,b);await page.waitForTimeout(80);await press(i,b,0);await page.waitForTimeout(80);};
 const choose=i=>page.locator(`.screen:visible [data-pad-index="${i}"]`).click();
 const controls=async()=>{await click('settings');await click('controls');await click('pad');await screen('PAD_SELECT');};
 const profiles=()=>page.evaluate(async()=>{const {Storage}=await import('./app/storage/store.mjs');const s=new Storage();const p=(await s.rows()).get('settings').gamepad.profiles;s.close();return p;});
 await controls();assert.equal(await page.locator('.screen:visible [data-pad-index]').count(),2);
 await choose(0);await screen('PAD_EDIT');
 await page.locator('.screen:visible [data-action=padCapture][data-ctx=game][data-key=cw][data-slot="0"]').click();await screen('PAD_CAPTURE');
 await page.waitForFunction(()=>document.querySelector('[data-pad-capture]').textContent.includes('1つ入力'));
 await press(0,14);await page.waitForFunction(()=>document.querySelector('[data-pad-capture]').textContent.includes('重複'));
 await press(0,14,0);await page.waitForFunction(()=>{const s=document.querySelector('[data-pad-capture]').textContent;return s.includes('重複')&&s.includes('1つ入力');});
 await press(0,3);await screen('PAD_EDIT');await press(0,3,0);
 await click('padApply');await page.waitForFunction(()=>document.querySelector('[data-pad-detail]').textContent==='保存しました。');
 const saved=await profiles();assert.equal(saved.length,1);assert.deepEqual(saved[0].game.cw,[{kind:'button',index:3}]);assert(!('index' in saved[0].signature));
 await page.reload();await ready();assert.deepEqual(await profiles(),saved);
 await controls();await choose(2);await screen('PAD_EDIT');
 assert.match(await page.locator('.screen:visible [data-action=padCapture][data-ctx=game][data-key=cw][data-slot="0"]').innerText(),/ボタン 3/);
 await click('back');await screen('PAD_SELECT');await click('back');await screen('CONTROLS');await click('back');await screen('SETTINGS');await click('back');await screen('TITLE');
 report('simulated pad profile, duplicate rejection and reload reuse',true);
 await page.waitForTimeout(100);
 await tap(2,13);await page.waitForFunction(()=>document.activeElement.dataset.action==='help');
 await tap(2,12);await page.waitForFunction(()=>document.activeElement.dataset.action==='start');
 await tap(2,13);await page.waitForFunction(()=>document.activeElement.dataset.action==='help');
 await tap(2,0);await screen('HELP');assert.match(await page.locator('#screen-HELP [data-pad-keys]').innerText(),/右回転 ボタン 3/);
 await tap(2,1);await screen('TITLE');
 await tap(2,0);await screen('PLAY');
 await page.waitForFunction(()=>document.querySelector('#game-input').dataset.state==='FALLING');
 const pose=async()=>(await page.locator('#game-input').getAttribute('data-pose')).split(',');
 const initial=await pose();
 await press(0,14);await page.waitForTimeout(120);await press(0,14,0);assert.equal((await pose())[0],initial[0]);
 await press(2,14);await page.waitForFunction(x=>document.querySelector('#game-input').dataset.pose.split(',')[0]!==x,initial[0]);await press(2,14,0);
 let v=(await pose())[0];await tap(2,15);await page.waitForFunction(x=>document.querySelector('#game-input').dataset.pose.split(',')[0]!==x,v);
 v=(await pose())[2];await tap(2,3);await page.waitForFunction(x=>document.querySelector('#game-input').dataset.pose.split(',')[2]!==x,v);
 v=(await pose())[2];await tap(2,2);await page.waitForFunction(x=>document.querySelector('#game-input').dataset.pose.split(',')[2]!==x,v);
 const y=Number((await pose())[1]);await press(2,13);await page.waitForFunction(y=>Number(document.querySelector('#game-input').dataset.pose.split(',')[1])>y,y);await press(2,13,0);await tap(2,9);await screen('PAUSE');
 report('simulated all four menu and all six game actions, unselected pad ignored',10);
 await click('resume');await screen('PLAY');await page.waitForTimeout(100);
 await press(2,13);await page.evaluate(()=>window.testPads[2]=null);await screen('PAUSE');
 await page.evaluate(()=>{window.testPads[2]=testPad(2);setPadButton(2,13,1);});
 await page.waitForTimeout(150);await screen('PAUSE');
 await click('pad');await screen('PAD_PAUSE_SELECT');await choose(2);await screen('PAD_PAUSE_NEUTRAL');
 await page.waitForTimeout(150);await screen('PAD_PAUSE_NEUTRAL');
 await press(2,13,0);await screen('PAUSE');await page.waitForTimeout(150);await screen('PAUSE');
 await click('resume');await screen('PLAY');
 report('simulated disconnect pause, held reconnect neutral, explicit resume',true);
 return {snapshotInjection:true,physical:'NOT_RUN',menuActions:4,gameActions:6,profileReload:true,disconnectNeutralResume:true};
}
try{
 const assets=await assetsTest(),pad=await padTest();
 assert.deepEqual(errors,[]);assert.deepEqual(external,[]);assert.deepEqual(writes,[]);assert.deepEqual(sockets,[]);
 console.log(JSON.stringify({stage:'02-L',scope:'actual packaged Windows exe; gamepad snapshots simulated',assets,pad,errors,external,writes,sockets,physical:'NOT_RUN'}));
}catch(error){
 let state;try{state=await page?.evaluate(()=>({url:location.href,screen:document.querySelector('#screens')?.dataset.screen,notice:document.querySelector('#storage-notice')?.outerHTML,modal:document.querySelector('#dialog-title')?.textContent,focused:document.activeElement?.outerHTML?.slice(0,300)}));}catch(e){state={readError:String(e)};}
 console.error(JSON.stringify({stage:'02-L',failure:String(error),completed,state,errors,external,writes,sockets}));throw error;
}finally{
 if(proc)await proc.close();
 await rm(profile,{recursive:true,force:true,maxRetries:5,retryDelay:300});
}
