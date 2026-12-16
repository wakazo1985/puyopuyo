// 01-C exact Ogg pins, PCM16/44100 output, full decode and peak check.
import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {createHash} from 'node:crypto';import {execFileSync} from 'node:child_process';import {join,dirname} from 'node:path';
const sha=b=>createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
const call=(cmd,args)=>execFileSync(cmd,args,{encoding:'utf8',stdio:['ignore','pipe','pipe']});
export async function produceSE(root,dist){
 const ffmpeg=call('ffmpeg',['-version']).split('\n')[0],ffprobe=call('ffprobe',['-version']).split('\n')[0];
 const configuration=call('ffmpeg',['-buildconf']);
 const tools={};for(const bin of ['ffmpeg','ffprobe']){const path=call('which',[bin]).trim();tools[bin]={path,sha256:createHash('sha256').update(await readFile(path)).digest('hex')};}
 const manifest=JSON.parse(await readFile(join(root,'docs/01/assets/ASSET_MANIFEST.json'),'utf8'));
 const report=[];
 for(const x of manifest.assetSlots.filter(s=>s.id.startsWith('chain.')||s.id.startsWith('se.'))){
  const from=join(root,'docs/01/assets',x.sourceFile),to=join(dist,x.production.path);
  const bytes=await readFile(from);if(sha(bytes)!==x.sourceBlob)throw Error('SE original SHA '+x.id);
  await mkdir(dirname(to),{recursive:true});
  // Measure the resampled floating-point source BEFORE PCM16 quantization.
  // A saturated PCM16 sample alone cannot reveal a source peak above unity.
  const raw=execFileSync('ffmpeg',['-nostdin','-v','error','-xerror','-i',from,'-map','0:a:0','-vn','-af','aresample=44100','-c:a','pcm_f32le','-f','f32le','pipe:1'],{maxBuffer:8*1024*1024,stdio:['ignore','pipe','pipe']});
  if(!raw.length||raw.length%4)throw Error('invalid float PCM '+x.id);
  let sourcePeak=0,overUnity=0;
  for(let i=0;i<raw.length;i+=4){const v=raw.readFloatLE(i);if(!Number.isFinite(v))throw Error('nonfinite PCM '+x.id);sourcePeak=Math.max(sourcePeak,Math.abs(v));if(Math.abs(v)>1)overUnity++;}
  if(sourcePeak<=.0001)throw Error('silent original '+x.id);
  const gain=Math.min(1,(32767/32768)/sourcePeak);
  call('ffmpeg',['-nostdin','-v','error','-xerror','-y','-i',from,'-map','0:a:0','-vn','-map_metadata','-1','-af','aresample=44100,volume='+gain+':precision=double','-c:a','pcm_s16le','-ar','44100',to]);
  call('ffmpeg',['-v','error','-xerror','-i',to,'-f','null','-']);
  const meta=JSON.parse(call('ffprobe',['-v','error','-select_streams','a:0','-show_entries','stream=codec_name,sample_rate,channels,duration','-of','json',to])).streams[0];
  const wav=await readFile(to);let pos=12,peak=0,energy=0,count=0;while(pos+8<=wav.length){const size=wav.readUInt32LE(pos+4);if(wav.toString('ascii',pos,pos+4)==='data'){for(let i=pos+8;i+1<pos+8+size;i+=2){const sample=wav.readInt16LE(i)/32768;peak=Math.max(peak,Math.abs(sample));energy+=sample*sample;count++;}break;}pos+=8+size+(size%2);}
  if(meta.codec_name!=='pcm_s16le'||meta.sample_rate!=='44100'||![1,2].includes(meta.channels)||!(Number(meta.duration)>0&&Number(meta.duration)<=5)||wav.length>2097152||peak<=.0001||peak>1||!count||count!==raw.length/4||Math.abs(peak-sourcePeak*gain)>2/32768)throw Error('SE quality '+x.id);
  report.push({id:x.id,path:x.production.path,original:x.sourceBlob,format:meta.codec_name,rate:Number(meta.sample_rate),channels:meta.channels,duration:Number(meta.duration),bytes:wav.length,peak,sourcePeak,overUnity,gain,rms:Math.sqrt(energy/count),sha256:createHash('sha256').update(wav).digest('hex')});
 }
 if(report.length!==30)throw Error('SE count');
 await writeFile(join(dist,'se-production.json'),JSON.stringify({ffmpeg,ffprobe,configuration,tools,reference:'n7.1.4',distribution:'Ubuntu package; actual version recorded separately',files:report},null,2)+'\n');
 return report;
}
