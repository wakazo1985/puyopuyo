// Package only the verified dist payload and small desktop host.
import {cp,readFile,writeFile,mkdir,rm,readdir} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {dirname,join,resolve,relative} from 'node:path';
import {fileURLToPath} from 'node:url';
import {packager} from '@electron/packager';
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const dist=join(root,'dist'),stage=join(root,'desktop-stage'),out=join(root,'desktop-out');
const digest=bytes=>createHash('sha256').update(bytes).digest('hex');
const keys=async(dir,base=dir)=>{const all=[];for(const x of await readdir(dir,{withFileTypes:true})){const p=join(dir,x.name);if(x.isDirectory())all.push(...await keys(p,base));else if(x.isFile())all.push(relative(base,p).replaceAll('\\','/'));else throw Error('Unexpected nonregular file '+p);}return all.sort();};
const provenance=JSON.parse(await readFile(join(dist,'build-provenance.json'),'utf8'));
const expected=Object.keys(provenance.outputs).sort();
const allowed=[...expected,'build-provenance.json'].sort();
if(JSON.stringify(await keys(dist))!==JSON.stringify(allowed))throw Error('Game payload allowlist mismatch');
let bytes=0;
for(const p of expected){const raw=await readFile(join(dist,p));bytes+=raw.length;if(digest(raw)!==provenance.outputs[p])throw Error('Game payload SHA mismatch '+p);}
bytes+=(await readFile(join(dist,'build-provenance.json'))).length;
if(bytes>32*1024*1024)throw Error('Game payload exceeds the existing 32 MiB limit');
await rm(stage,{recursive:true,force:true});await rm(out,{recursive:true,force:true});await mkdir(stage,{recursive:true});
for(const p of ['main.mjs','content.mjs','package.json'])await cp(join(root,'desktop',p),join(stage,p));
await cp(dist,join(stage,'game'),{recursive:true});
const bundles=await packager({dir:stage,name:'ChainPuzzle',platform:'win32',arch:'x64',electronVersion:'45.8.0',out,overwrite:true,asar:false,prune:true});
if(bundles.length!==1)throw Error('Expected one Windows x64 bundle');
const bundle=bundles[0],exe=join(bundle,'ChainPuzzle.exe'),payload=join(bundle,'resources','app','game');
const bin=await readFile(exe);if(bin.toString('ascii',0,2)!=='MZ')throw Error('Not a Windows PE executable');
if(JSON.stringify(await keys(payload))!==JSON.stringify(allowed))throw Error('Packaged game allowlist mismatch');
for(const p of allowed){if(digest(await readFile(join(payload,p)))!==digest(await readFile(join(dist,p))))throw Error('Packaged SHA mismatch '+p);}
const license=await readFile(join(bundle,'LICENSE'));const notices=await readFile(join(bundle,'LICENSES.chromium.html'));
const summary={target:'Windows x64 desktop',electron:'45.8.0',packager:'20.3.1',exe:'ChainPuzzle.exe',exeSha256:digest(bin),gameFiles:allowed.length,gameBytes:bytes,licenses:{electron:digest(license),chromium:digest(notices)},sourceGame:'identical to verified dist',runtimeBytesSeparate:true,publication:'NOT_PUBLISHED'};
await writeFile(join(out,'desktop-build.json'),JSON.stringify(summary,null,2)+'\n');
console.log(JSON.stringify(summary));
