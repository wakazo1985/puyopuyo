// Single Howler 2.2.4 owner for SE. Loaded sounds only; no stale deferred queue.
import {SE,priority,chainId,EVENT_SE} from './se.mjs';
import {BGMController} from './bgm.mjs';
export class AudioManager{
 constructor({Howl=globalThis.Howl,Howler=globalThis.Howler,now=()=>performance.now(),onWarning=()=>{},onState=()=>{},onBGM=()=>{},enableBGM=false,html5=false}={}){
  this.Howl=Howl;this.Howler=Howler;this.now=now;this.onWarning=onWarning;this.onState=onState;this.html5=html5;
  this.stock=new Map();this.custom=new Map();this.modes=new Map();this.active=new Map();this.epoch=0;this.serial=0;this.lastEvent=-1;this.session=null;this.state='LOCKED';this.master=.8;this.se=.8;this.muted=false;this.trace=[];this.preview=null;
  this.bgm=.7;this.onBGM=onBGM;this.activation=0;this.music=enableBGM?new BGMController(this):null;
  this.setVolume();
 }
 note(data){this.trace.push(data);if(this.trace.length>2048)this.trace.shift();}
 warn(message){this.note({type:'warning',message});this.onWarning(message);}
 setState(s){if(this.state!==s){this.state=s;this.onState(s);}}
 setVolume({master=this.master,se=this.se,bgm=this.bgm,muted=this.muted}={}){this.master=Math.max(0,Math.min(1,master));this.se=Math.max(0,Math.min(1,se));this.bgm=Math.max(0,Math.min(1,bgm));this.muted=Boolean(muted);this.Howler.volume(this.master);this.Howler.mute(this.muted);for(const v of [...this.stock.values(),...this.custom.values()])v.volume(.15*this.se*(v.assetGain??1));this.music?.volume();}
 async load(){
  await Promise.all(Object.entries(SE).map(([id,path])=>new Promise(resolve=>{
   let h;try{h=new this.Howl({src:[new URL('../../'+path,import.meta.url).href],format:['wav'],html5:this.html5,preload:true,volume:.15*this.se,
    onload:()=>{resolve();},onloaderror:(_,err)=>{this.warn(id+' 読込失敗: '+err);resolve();}});
    this.stock.set(id,h);
   }catch(e){this.warn(id+' '+e);resolve();}
  })));return this;
 }
 async unlock(){
  const token=++this.activation;this.setState('REQUEST');
  let timer;try{const ctx=this.Howler.ctx;if(!this.html5&&ctx&&ctx.state!=='running')await Promise.race([ctx.resume(),new Promise((_,reject)=>{timer=setTimeout(()=>reject(Error('audio activation timeout')),10000);})]);if(!this.html5&&ctx&&ctx.state!=='running')throw Error('context not running');if(token!==this.activation)return false;this.setState('UNLOCKED');if(this.music){this.music.hold=this.music.scene==='PAUSE'||!!this.music.previewSlot;this.music.reconcile();}return true;}
  catch(e){if(token!==this.activation)return false;this.setState('LOCKED');this.warn('音声を有効にできません。再試行してください。');return false;}finally{clearTimeout(timer);}
 }
 stopVoice(v){this.active.delete(v.key);try{v.h.off('play',v.onplay,v.id);v.h.off('end',v.end,v.id);v.h.off('playerror',v.error,v.id);v.h.stop(v.id);}catch{}}
 stopAll(){this.epoch++;for(const v of [...this.active.values()])this.stopVoice(v);this.preview=null;}
 suspend(){this.activation++;this.stopAll();this.music?.pause();this.setState('SUSPENDED');}
 sceneChanged(state,options){this.music?.sceneChanged(state,options);}
 setMode(id,mode,howl){if(!Object.hasOwn(SE,id)||!['standard','custom','common','silent'].includes(mode)||mode==='common'&&!id.startsWith('chain.'))throw Error('invalid SE mode');if(mode==='custom'&&howl)this.custom.set(id,howl);this.modes.set(id,mode);}
 candidates(id){const mode=this.modes.get(id)||'standard';if(mode==='silent')return [];if(mode==='common')return [this.stock.get('se.clear')];const list=[];if(mode==='custom')list.push(this.custom.get(id));list.push(this.stock.get(id));if(id.startsWith('chain.'))list.push(this.stock.get('se.clear'));return list;}
 playSE(id,{at=this.now(),chain=id.startsWith('chain.'),preview=false}={}){
  if(!Object.hasOwn(SE,id))return false;
  if(preview){this.stopAll();}
  if(chain||id==='se.rotate'||id.startsWith('se.menu.'))for(const v of [...this.active.values()])if(chain?v.chain:v.slot===id)this.stopVoice(v);
  const list=this.candidates(id);if(!list.length)return false;
  this.note({type:'request',id,at});if(this.state!=='UNLOCKED'||this.muted||!this.se||!this.master)return false;
  const token=this.epoch,key=++this.serial,p=chain?3:priority(id);
  const tryNext=(index)=>{
   if(token!==this.epoch)return false;
   const h=list[index];if(!h||h.state()!=='loaded'){if(index+1<list.length){this.warn(id+' 代替音を使用');return tryNext(index+1);}this.warn(id+' 再生可能な音源なし');return false;}
   if(this.active.size>=4){const old=[...this.active.values()].sort((a,b)=>a.priority-b.priority||a.key-b.key)[0];if(old.priority>p)return false;this.stopVoice(old);}
   try{
    const ctx=this.Howler.ctx;const stamp=ctx?.getOutputTimestamp?.();const contextTime=ctx?.currentTime;const estimate=stamp&&stamp.performanceTime>0&&Number.isFinite(contextTime)?stamp.performanceTime+(contextTime-stamp.contextTime)*1000:null;
    const sound=h.play();if(typeof sound!=='number')throw Error('no sound ID');
    const v={key,h,id:sound,slot:id,chain,priority:p};
    v.onplay=()=>{if(this.active.get(key)!==v||token!==this.epoch){h.stop(sound);return;}this.note({type:'play',id,at:this.now(),latency:this.now()-at,voices:this.active.size,outputEstimate:estimate,outputClock:stamp?{contextTime:stamp.contextTime,performanceTime:stamp.performanceTime,currentTime:contextTime}:null,source:[...this.stock.entries()].find(([,value])=>value===h)?.[0]??'custom'});};
    v.end=()=>{if(this.active.get(key)===v){this.active.delete(key);h.off('play',v.onplay,sound);h.off('playerror',v.error,sound);h.off('end',v.end,sound);}};
    v.error=()=>{if(this.active.get(key)!==v)return;this.stopVoice(v);this.warn(id+' 再生失敗');if(index+1<list.length)tryNext(index+1);};
    this.active.set(key,v);h.on('play',v.onplay,sound);h.on('end',v.end,sound);h.on('playerror',v.error,sound);return true;
   }catch(e){this.warn(id+' '+e);return index+1<list.length?tryNext(index+1):false;}
  };
  return tryNext(0);
 }
 event(e){
  if(e.type==='START'){if(this.session!==null&&e.session<=this.session)return;this.stopAll();this.session=e.session;this.lastEvent=-1;this.sceneChanged('READY',{fresh:true});}
  if(e.session!==this.session||e.id<=this.lastEvent)return;
  this.lastEvent=e.id;
  if(e.type==='TITLE'){this.stopAll();this.sceneChanged('TITLE');this.playSE('se.menu.select');return;}
  if(e.type==='PAUSE'){this.stopAll();this.sceneChanged('PAUSE');if(e.silent)return;}
  if(e.type==='OVER'){this.stopAll();this.sceneChanged('OVER');}if(e.type==='RESULT')this.sceneChanged('RESULT');
  const id=e.type==='ERASE'?chainId(e.chain):EVENT_SE[e.type];
  if(e.type==='ERASE'&&(!id||e.chain>19))this.warn('不正連鎖段階: '+e.chain);
  if(id)this.playSE(id,{chain:e.type==='ERASE'});
 }
 dispose(){this.activation++;this.music?.dispose();this.stopAll();for(const h of new Set([...this.stock.values(),...this.custom.values()]))h.unload();this.stock.clear();this.custom.clear();}
}
