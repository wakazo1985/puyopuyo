// Serve the existing verified game payload on one stable, secure local origin.
// No network server, arbitrary filesystem browsing, IPC or product duplication.
import {readFile} from 'node:fs/promises';
import {join,extname} from 'node:path';
export const URL_ROOT='chainpuzzle://local/puyopuyo/';
const PREFIX='/puyopuyo/';
const TYPES={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.mjs':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json; charset=utf-8','.png':'image/png','.wav':'audio/wav','.ogg':'audio/ogg','.mp3':'audio/mpeg','.svg':'image/svg+xml','.md':'text/plain; charset=utf-8','.txt':'text/plain; charset=utf-8'};
const CSP="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' blob: data:; media-src 'self' blob: data:; connect-src 'self' blob:; object-src 'none'; frame-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'";
export function resolveAsset(input,allowed){
 let url;try{url=new URL(input);}catch{return null;}
 if(url.protocol!=='chainpuzzle:'||url.hostname!=='local'||url.port||url.username||url.password||!url.pathname.startsWith(PREFIX))return null;
 let rel;try{rel=decodeURIComponent(url.pathname.slice(PREFIX.length));}catch{return null;}
 if(!rel)rel='index.html';
 if(!/^[A-Za-z0-9._/-]+$/.test(rel)||rel.split('/').some(x=>!x||x==='.'||x==='..')||!allowed.has(rel))return null;
 return rel;
}
export function byteRange(header,length){
 if(!header)return null;
 const m=/^bytes=(\d*)-(\d*)$/.exec(header);
 if(!m||(!m[1]&&!m[2])||length===0)return false;
 const first=m[1]?Number(m[1]):null,last=m[2]?Number(m[2]):null;
 if((first!==null&&!Number.isSafeInteger(first))||(last!==null&&!Number.isSafeInteger(last)))return false;
 const start=first===null?Math.max(0,length-last):first;
 const end=first===null?length-1:Math.min(length-1,last===null?length-1:last);
 if(start<0||start>=length||end<start)return false;
 return {start,end};
}
export function createContentHandler(root,allowed){
 return async request=>{
  if(!['GET','HEAD'].includes(request.method))return new Response(null,{status:405,headers:{Allow:'GET, HEAD'}});
  const rel=resolveAsset(request.url,allowed);
  if(!rel)return new Response(null,{status:404});
  let bytes;try{bytes=await readFile(join(root,...rel.split('/')));}catch{return new Response(null,{status:404});}
  const headers={'Content-Type':TYPES[extname(rel).toLowerCase()]||'application/octet-stream','Content-Security-Policy':CSP,'X-Content-Type-Options':'nosniff','Accept-Ranges':'bytes','Cache-Control':'no-cache'};
  const range=byteRange(request.headers.get('range'),bytes.length);
  if(range===false)return new Response(null,{status:416,headers:{...headers,'Content-Range':'bytes */'+bytes.length}});
  const body=range?bytes.subarray(range.start,range.end+1):bytes;
  headers['Content-Length']=String(body.length);
  if(range)headers['Content-Range']=`bytes ${range.start}-${range.end}/${bytes.length}`;
  return new Response(request.method==='HEAD'?null:body,{status:range?206:200,headers});
 };
}
