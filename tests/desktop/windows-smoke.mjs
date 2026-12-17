// Real packaged EXE on a Windows runner; physical controller/speaker/display NOT_RUN.
import { _electron as electron } from 'playwright';
import assert from 'node:assert/strict';
import {readFile,mkdtemp,rm} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {tmpdir} from 'node:os';
import {join,resolve,dirname} from 'node:path';
const exe=resolve(process.argv[2]);
const summary=JSON.parse(await readFile(resolve(process.argv[3]),'utf8'));
const binary=await readFile(exe);
assert.equal(binary.toString('ascii',0,2),'MZ');
assert.equal(createHash('sha256').update(binary).digest('hex'),summary.exeSha256);
const profile=await mkdtemp(join(tmpdir(),'chain-puzzle-desktop-'));
let proc,lastPage;const checks=[],errors=[],external=[],consoleErrors=[],failedRequests=[];
const origin='chainpuzzle://local';
async function launch(){
 proc=await electron.launch({executablePath:exe,args:[`--user-data-dir=${profile}`],timeout:60000});
 const page=await proc.firstWindow({timeout:60000});lastPage=page;
 page.on('pageerror',e=>errors.push(String(e)));
 page.on('console',m=>{if(m.type()==='error')consoleErrors.push(m.text());});
 page.on('requestfailed',r=>failedRequests.push({url:r.url(),failure:r.failure()}));
 page.on('request',r=>{const u=r.url();if(!u.startsWith(origin+'/')&&!u.startsWith('blob:')&&!u.startsWith('data:'))external.push(u);});
 // As in existing storage_ui.py: the successful status paragraph is empty
 // and can have no visible rectangle. Wait for completion, then assert ready.
 await page.locator('#storage-notice[data-loaded=true]').waitFor({state:'attached',timeout:30000});
 assert.equal(await page.locator('#storage-notice').getAttribute('data-ready'),'true',await page.locator('#storage-notice').textContent());
 await page.locator('#screen-TITLE').waitFor({state:'visible'});
 assert.equal(page.url(),origin+'/puyopuyo/');
 assert.equal(await page.evaluate(()=>isSecureContext&&typeof require==='undefined'&&typeof process==='undefined'),true);
 const config=await proc.evaluate(({BrowserWindow,app})=>({version:process.versions.electron,packaged:app.isPackaged,platform:process.platform,arch:process.arch,userData:app.getPath('userData'),prefs:BrowserWindow.getAllWindows()[0].webContents.getLastWebPreferences()}));
 assert.equal(config.version,summary.electron);assert.equal(config.packaged,true);assert.equal(config.platform,'win32');assert.equal(config.arch,'x64');
 assert.equal(resolve(config.userData).toLowerCase(),resolve(profile).toLowerCase());
 assert.equal(config.prefs.nodeIntegration,false);assert.equal(config.prefs.contextIsolation,true);assert.equal(config.prefs.sandbox,true);assert.equal(config.prefs.webSecurity,true);
 return page;
}
const click=(page,a)=>page.locator(`.screen:visible [data-action="${a}"]`).click();
try{
 let page=await launch();
 checks.push('actual Windows packaged exe and sandboxed secure origin');
 console.log(JSON.stringify({stage:'02-L',completed:checks.at(-1)}));
 const resources=await page.evaluate(async()=>{
  const list=['app/main.mjs','assets/puyo/A.png','assets/audio/se/chain-03.wav','assets/audio/bgm/menu.ogg'];const result=[];
  for(const path of list){const r=await fetch(path);result.push({path,status:r.status,bytes:(await r.arrayBuffer()).byteLength});}
  const range=await fetch('assets/audio/se/chain-03.wav',{headers:{Range:'bytes=0-43'}});
  const missing=await fetch('not-in-build.txt');
  const wav=await (await fetch('assets/audio/se/chain-03.wav')).arrayBuffer();
  const ctx=new AudioContext();let frames;try{frames=(await ctx.decodeAudioData(wav)).length;}finally{await ctx.close();}
  return {result,range:range.status,rangeBytes:(await range.arrayBuffer()).byteLength,missing:missing.status,frames};
 });
 assert(resources.result.every(x=>x.status===200&&x.bytes>0));assert.equal(resources.range,206);assert.equal(resources.rangeBytes,44);assert.equal(resources.missing,404);assert(resources.frames>0);
 checks.push('local assets, media range, nonallowlisted path rejected, actual WAV decode');
 await click(page,'settings');await click(page,'audio');await click(page,'volume');
 await page.locator('[data-setting=master]').fill('37');await click(page,'apply');
 await page.waitForFunction(()=>!document.querySelector('#screens').dataset.saving);
 await click(page,'back');await click(page,'back');await click(page,'images');
 const payload=join(dirname(exe),'resources','app','game','assets','puyo','B.png');
 await page.locator('[data-slot="puyo.color.1"]').click();
 await page.locator('.screen:visible [data-file]').setInputFiles({name:'desktop-green.png',mimeType:'image/png',buffer:await readFile(payload)});
 await page.waitForFunction(()=>document.querySelector('#screen-EDIT_IMAGE [data-meta]').textContent.includes('desktop-green.png'));
 await page.locator('.screen:visible [data-editor=apply]').click();
 await page.waitForFunction(()=>document.querySelector('#screens').dataset.screen==='IMAGES');
 checks.push('actual settings and custom PNG Blob commit');
 await proc.close();proc=undefined;
 page=await launch();await click(page,'settings');await click(page,'audio');await click(page,'volume');
 assert.equal(await page.locator('[data-setting=master]').inputValue(),'37');
 await click(page,'back');await click(page,'back');await click(page,'images');
 assert.match(await page.locator('[data-slot-row="puyo.color.1"]').innerText(),/desktop-green\.png/);
 checks.push('actual EXE restart preserved volume and custom Blob in native IDB');
 await click(page,'back');await click(page,'back');
 await click(page,'start');
 await page.waitForFunction(()=>document.querySelector('#game-input').dataset.state==='FALLING');
 await page.waitForFunction(()=>document.querySelector('#audio-notice').dataset.state==='UNLOCKED');
 await page.keyboard.press('ArrowLeft');
 await page.waitForFunction(()=>document.querySelector('#game-input').dataset.pose.startsWith('1,'));
 await page.keyboard.press('Escape');
 await page.waitForFunction(()=>document.querySelector('#game-input').dataset.state==='PAUSE');
 checks.push('actual gameplay, keyboard, audio activation and pause in standalone app');
 assert.equal(await page.evaluate(()=>typeof navigator.getGamepads),'function');
 assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
 checks.push('Gamepad API present; no uncaught renderer error or external request observed');
 console.log(JSON.stringify({stage:'02-L',scope:'Windows runner actual packaged EXE; not physical PC',checks,resources,physical:'NOT_RUN',errors,external}));
}catch(error){
 let state;try{state=await lastPage?.evaluate(()=>({url:location.href,stage:document.body.dataset.stage,screen:document.querySelector('#screens')?.dataset.screen,notice:document.querySelector('#storage-notice')?.outerHTML,audio:document.querySelector('#audio-notice')?.outerHTML,status:document.querySelector('#status')?.textContent}));}catch(e){state={stateReadError:String(e)};}
 console.error(JSON.stringify({stage:'02-L',failure:String(error),checks,state,errors,consoleErrors,failedRequests,external}));
 throw error;
}finally{
 if(proc)await proc.close();
 await rm(profile,{recursive:true,force:true,maxRetries:5,retryDelay:300});
}
