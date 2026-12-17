import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdtemp,writeFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {resolveAsset,byteRange,createContentHandler,URL_ROOT} from '../../desktop/content.mjs';
const allow=new Set(['index.html','app/main.mjs','sound.wav']);
test('desktop custom origin accepts only verified paths',()=>{
 assert.equal(resolveAsset(URL_ROOT,allow),'index.html');
 assert.equal(resolveAsset(URL_ROOT+'app/main.mjs?version=1',allow),'app/main.mjs');
 for(const x of ['https://local/puyopuyo/','chainpuzzle://other/puyopuyo/','chainpuzzle://user@local/puyopuyo/','chainpuzzle://local:99/puyopuyo/','chainpuzzle://local/puyopuyo/%2e%2e/private','chainpuzzle://local/puyopuyo/%5cprivate','chainpuzzle://local/puyopuyo/secret.txt','chainpuzzle://local/puyopuyo/%00','chainpuzzle://local/puyopuyo/%'])assert.equal(resolveAsset(x,allow),null,x);
});
test('media range keeps correct boundaries and rejects malformed/unsatisfiable input',()=>{
 assert.deepEqual(byteRange('bytes=1-3',8),{start:1,end:3});
 assert.deepEqual(byteRange('bytes=4-',8),{start:4,end:7});
 assert.deepEqual(byteRange('bytes=-2',8),{start:6,end:7});
 assert.deepEqual(byteRange('bytes=4-999',8),{start:4,end:7});
 for(const x of ['bytes=8-','bytes=4-1','bytes=-0','bytes=0-1,4-5','junk','bytes=-','bytes=999999999999999999-'])assert.equal(byteRange(x,8),false,x);
});
test('local protocol responses are byte exact, restricted and retain CSP',async()=>{
 const dir=await mkdtemp(join(tmpdir(),'chain-desktop-'));
 try{
  await writeFile(join(dir,'index.html'),'<h1>Game</h1>');
  await writeFile(join(dir,'sound.wav'),Buffer.from([0,1,2,3,4,5,6,7]));
  await writeFile(join(dir,'secret.txt'),'private');
  const handle=createContentHandler(dir,allow);
  const doc=await handle(new Request(URL_ROOT));assert.equal(doc.status,200);assert.match(doc.headers.get('content-type'),/^text\/html/);assert.match(doc.headers.get('content-security-policy'),/object-src 'none'/);assert.equal(await doc.text(),'<h1>Game</h1>');
  const partial=await handle(new Request(URL_ROOT+'sound.wav',{headers:{Range:'bytes=2-5'}}));assert.equal(partial.status,206);assert.equal(partial.headers.get('content-range'),'bytes 2-5/8');assert.deepEqual([...new Uint8Array(await partial.arrayBuffer())],[2,3,4,5]);
  const head=await handle(new Request(URL_ROOT+'sound.wav',{method:'HEAD'}));assert.equal(head.headers.get('content-length'),'8');assert.equal(await head.text(),'');
  assert.equal((await handle(new Request(URL_ROOT+'sound.wav',{headers:{Range:'bytes=10-'}}))).status,416);
  assert.equal((await handle(new Request(URL_ROOT+'secret.txt'))).status,404);
  assert.equal((await handle(new Request(URL_ROOT,{method:'POST'}))).status,405);
 }finally{await rm(dir,{recursive:true,force:true});}
});
