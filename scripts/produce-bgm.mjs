import {readFile,writeFile,mkdir,copyFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';import {execFileSync} from 'node:child_process';import {join,dirname} from 'node:path';
const sha=b=>createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
const digest=b=>createHash('sha256').update(b).digest('hex');
const run=(cmd,args,options={})=>execFileSync(cmd,args,{stdio:['ignore','pipe','pipe'],maxBuffer:128*1024*1024,...options});
export async function produceBGM(root,dist){
 const manifest=JSON.parse(await readFile(join(root,'docs/01/assets/ASSET_MANIFEST.json'),'utf8'));
 const seen=new Set(),report=[];
 for(const x of manifest.assetSlots.filter(s=>s.id.startsWith('bgm.'))){
  if(seen.has(x.sourceBlob))continue;seen.add(x.sourceBlob);
  const source=join(root,'docs/01/assets',x.sourceFile),ogg=join(dist,x.production.path),wav=join(dist,x.production.fallbackPath);
  const original=await readFile(source);if(sha(original)!==x.sourceBlob)throw Error('BGM source SHA');
  await mkdir(dirname(ogg),{recursive:true});await copyFile(source,ogg);
  const raw=run('ffmpeg',['-nostdin','-v','error','-xerror','-i',source,'-map','0:a:0','-vn','-af','aresample=44100','-ac','2','-c:a','pcm_f32le','-f','f32le','pipe:1']);
  let peak=0;for(let i=0;i<raw.length;i+=4){const v=raw.readFloatLE(i);if(!Number.isFinite(v))throw Error('BGM float');peak=Math.max(peak,Math.abs(v));}
  if(!peak||peak>1)throw Error('BGM source peak exceeds unity '+x.id+' '+peak);
  run('ffmpeg',['-nostdin','-v','error','-xerror','-y','-i',source,'-map','0:a:0','-vn','-map_metadata','-1','-c:a','pcm_s16le','-ar','44100','-ac','2',wav]);
  run('ffmpeg',['-v','error','-xerror','-i',wav,'-f','null','-']);
  const meta=JSON.parse(run('ffprobe',['-v','error','-select_streams','a:0','-show_entries','stream=codec_name,sample_rate,channels,duration','-of','json',wav],{encoding:'utf8'})).streams[0];
  const bytes=await readFile(wav);if(meta.codec_name!=='pcm_s16le'||meta.sample_rate!=='44100'||meta.channels!==2||Math.abs(Number(meta.duration)-x.durationSeconds)>.02)throw Error('BGM output format');
  const frames=raw.length/8;let boundary=0;for(let c=0;c<2;c++)boundary=Math.max(boundary,Math.abs(raw.readFloatLE(c*4)-raw.readFloatLE((frames-1)*8+c*4)));
  report.push({id:x.id,source:x.sourceBlob,oggSha:digest(original),wavSha:digest(bytes),duration:Number(meta.duration),sourcePeak:peak,loopBoundaryDelta:boundary,frames,oggBytes:original.length,wavBytes:bytes.length});
 }
 if(report.length!==2)throw Error('BGM source count');
 await writeFile(join(dist,'bgm-production.json'),JSON.stringify({files:report},null,2)+'\n');
}
