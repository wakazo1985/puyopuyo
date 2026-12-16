// Selected upstream parsing: png-tools CRC/reader, audiojs WAV scan,
 // audiobox MPEG frame headers, ts-audio Ogg page and CRC. Browser full decode.
import crc32 from './png-crc.mjs';
import {parseFrameHeader,id3v2Size} from './mp3-frame.mjs';
import {parseOggPage,oggPageCrcMatches} from './ogg-page.mjs';
export const MiB=1048576;
const fail=m=>{throw Error(m);};
const ascii=(b,o,n)=>String.fromCharCode(...b.subarray(o,o+n));
const view=b=>new DataView(b.buffer,b.byteOffset,b.byteLength);
export function typeOf(id){return id.startsWith('puyo.color.')?'image':id.startsWith('bgm.')?'bgm':'se';}
export function pngHeader(b){
 const d=view(b),sig=[137,80,78,71,13,10,26,10];if(!sig.every((x,i)=>b[i]===x))fail('PNG形式ではありません');
 let i=8,width=0,height=0,idat=false,end=false;
 while(i<b.length){
  if(i+12>b.length)fail('PNGチャンク欠損');const n=d.getUint32(i),k=ascii(b,i+4,4),e=i+8+n;
  if(e+4>b.length||crc32(b.subarray(i+4,e))!==d.getInt32(e))fail('PNG CRC/長さ異常');
  if(i===8){if(k!=='IHDR'||n!==13)fail('PNG IHDR');width=d.getUint32(i+8);height=d.getUint32(i+12);if(width<1||height<1||width>1024||height>1024)fail('画像寸法1～1024px');}
  else if(k==='IHDR')fail('重複IHDR');
  if(['acTL','fcTL','fdAT'].includes(k))fail('APNG非対応');
  if(k==='IDAT')idat=true;
  i=e+4;if(k==='IEND'){if(n!==0||i!==b.length)fail('PNG末尾異常');end=true;break;}
 }
 if(!idat||!end)fail('PNG不完全');return {width,height,format:'png',mime:'image/png'};
}
export function wavHeader(b){
 const d=view(b);if(b.length<44||ascii(b,0,4)!=='RIFF'||ascii(b,8,4)!=='WAVE'||d.getUint32(4,true)+8!==b.length)fail('WAV RIFF不正');
 let fmt=null,size=null,p=12;
 while(p+8<=b.length){const k=ascii(b,p,4),n=d.getUint32(p+4,true),o=p+8;if(o+n>b.length)fail('WAVチャンク欠損');
  if(k==='fmt '){if(fmt||n<16)fail('WAV fmt');let tag=d.getUint16(o,true),channels=d.getUint16(o+2,true),rate=d.getUint32(o+4,true),align=d.getUint16(o+12,true),bits=d.getUint16(o+14,true);
   if(tag===65534&&n>=40&&d.getUint16(o+16,true)>=22&&d.getUint16(o+18,true)===16&&ascii(b,o+26,14)===String.fromCharCode(0,0,0,0,16,0,128,0,0,170,0,56,155,113))tag=d.getUint16(o+24,true);
   if(tag!==1||bits!==16||![1,2].includes(channels)||!rate||align!==channels*2||d.getUint32(o+8,true)!==rate*align)fail('PCM16 1～2chのみ');fmt={channels,rate,align};}
  if(k==='data'){if(!fmt||size!==null||!n||n%fmt.align)fail('WAV data');size=n;}p=o+n+(n%2);
 }
 if(p!==b.length||!fmt||size===null)fail('WAV欠損');return {...fmt,duration:size/fmt.align/fmt.rate,format:'wav',mime:'audio/wav'};
}
export function mp3Header(b){
 let p=id3v2Size(b),first=null,frames=0,samples=0;
 if(p>b.length||p<0)fail('ID3不正');
 const end=b.length>=128&&ascii(b,b.length-128,3)==='TAG'?b.length-128:b.length;
 while(p<end){const h=parseFrameHeader(b,p);if(!h||h.layer!==3||p+h.frameLength>end)fail('MP3 frame欠損/Layer III以外');
  if(!first)first=h;else if(h.sampleRate!==first.sampleRate||h.version!==first.version||h.channels!==first.channels)fail('MP3形式変化');
  p+=h.frameLength;frames++;samples+=h.samplesPerFrame;
 }
 if(!first||p!==end||frames<2)fail('MP3不完全');
 return {channels:first.channels,rate:first.sampleRate,duration:samples/first.sampleRate,format:'mp3',mime:'audio/mpeg'};
}
export function oggHeader(b){
 let p=0,serial=null,seq=0,channels=0,rate=0,granule=0n,eos=false,continued=false,packet=0,head=[];
 while(p<b.length){
  const pg=parseOggPage(b,p);if(!pg||pg.version||pg.headerType&~7||eos)fail('Oggページ異常');
  const n=27+pg.segmentCount+pg.data.length;if(!oggPageCrcMatches(b.subarray(p,p+n)))fail('Ogg CRC');
  if(serial===null){if(!(pg.headerType&2)||pg.pageSequence!==0)fail('Ogg BOS');serial=pg.serialNumber;}
  else if(pg.serialNumber!==serial||pg.headerType&2)fail('複数Oggストリーム非対応');
  if(pg.pageSequence!==seq++||Boolean(pg.headerType&1)!==continued)fail('Oggページ連続性');
  let offset=0;for(const size of pg.segmentTable){
   if(packet<3){for(const v of pg.data.subarray(offset,offset+size))if(head.length<64)head.push(v);}
   offset+=size;
   if(size<255){if(packet<3){const a=new Uint8Array(head);if(a[0]!==[1,3,5][packet]||ascii(a,1,6)!=='vorbis')fail('Ogg Vorbisのみ');
    if(packet===0){if(a.length<30||view(a).getUint32(7,true)!==0||!(a[29]&1))fail('Vorbis識別');channels=a[11];rate=view(a).getUint32(12,true);if(![1,2].includes(channels)||!rate)fail('Vorbis ch/rate');}head=[];}packet++;}
   continued=size===255;
  }
  if(pg.granulePosition>=0n){if(pg.granulePosition<granule)fail('Ogg granule');granule=pg.granulePosition;}
  eos=Boolean(pg.headerType&4);p+=n;
 }
 if(!eos||continued||packet<4||!rate||granule<=0n)fail('Ogg末尾欠損');return {channels,rate,duration:Number(granule)/rate,format:'ogg',mime:'audio/ogg'};
}
export function inspect(b,kind){
 if(!b.length||b.length>(kind==='bgm'?16:2)*MiB)fail('ファイル容量超過');
 if(kind==='image')return pngHeader(b);
 let h=ascii(b,0,4)==='RIFF'?wavHeader(b):ascii(b,0,4)==='OggS'?oggHeader(b):mp3Header(b);
 // MP3 encoder priming/padding can add a few frames; exact duration is checked by full decode.
 const limit=kind==='bgm'?180:5;if(![1,2].includes(h.channels)||!(h.duration>0)||h.duration>limit+(h.format==='mp3'?.15:0))fail('音声時間/ch上限');return h;
}
let decodeQueue=Promise.resolve();
export function validateFile(file,id,{context=()=>globalThis.Howler?.ctx}={}){
 const task=async()=>{
  const kind=typeOf(id);if(!file||file.size<=0||file.size>(kind==='bgm'?16:2)*MiB)fail('ファイル容量超過');
  const buffer=await file.arrayBuffer(),h=inspect(new Uint8Array(buffer),kind);
  const blob=new Blob([buffer],{type:h.mime});
  const result={version:1,mode:'custom',displayName:file.name||'素材',mime:h.mime,blob,bytes:blob.size,width:null,height:null,duration:null,channels:null,format:h.format,peak:null};
  if(kind==='image'){
   const image=await createImageBitmap(blob);try{if(image.width!==h.width||image.height!==h.height)fail('画像復号寸法不一致');
    const c=document.createElement('canvas');c.width=image.width;c.height=image.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(image,0,0);const pixels=x.getImageData(0,0,c.width,c.height).data;let visible=false;for(let i=3;i<pixels.length;i+=4)if(pixels[i]){visible=true;break;}if(!visible)fail('完全透明画像');result.width=h.width;result.height=h.height;
   }finally{image.close();}
  }else{
   const ctx=context();if(!ctx)fail('音声復号環境なし');const decoded=await ctx.decodeAudioData(buffer.slice(0));
   if(decoded.numberOfChannels!==h.channels||!(decoded.duration>0)||decoded.duration>(kind==='bgm'?180:5)+1/decoded.sampleRate)fail('音声復号時間/ch不正');
   let peak=0;for(let c=0;c<decoded.numberOfChannels;c++)for(const v of decoded.getChannelData(c)){if(!Number.isFinite(v))fail('音声サンプル異常');peak=Math.max(peak,Math.abs(v));}
   if(peak<=.0001)fail('無音ファイル');result.duration=decoded.duration;result.channels=decoded.numberOfChannels;result.peak=peak;
  }
  return result;
 };
 const p=decodeQueue.then(task);decodeQueue=p.catch(()=>{});return p;
}
