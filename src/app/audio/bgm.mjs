// Howler 2.2.4 pause/seek/loop/unload; fixed 01-C assets. One current Howl.
export const BGM=Object.freeze({
  "bgm.title": [
    "assets/audio/bgm/menu.ogg",
    "assets/audio/bgm/menu.wav"
  ],
  "bgm.play": [
    "assets/audio/bgm/play.ogg",
    "assets/audio/bgm/play.wav"
  ],
  "bgm.result": [
    "assets/audio/bgm/menu.ogg",
    "assets/audio/bgm/menu.wav"
  ]
});
export const slotFor=state=>state==='PAUSE'||state==='OVER'?null:state==='RESULT'?'bgm.result':['READY','FALLING','ERASE','GRAVITY','PLAY'].includes(state)?'bgm.play':'bgm.title';
export class BGMController{
 constructor(owner){this.owner=owner;this.scene='TITLE';this.slot=null;this.voice=null;this.token=0;this.settings=new Map();this.hold=false;this.previewSlot=null;}
 note(type,extra={}){this.owner.note({type:'bgm.'+type,slot:this.slot,...extra});this.owner.onBGM?.(this.info());}
 info(){const v=this.voice;return {slot:this.slot,playing:!!(v?.id!=null&&v.h.playing(v.id)),position:v?.id!=null?Number(v.h.seek(v.id))||0:0,state:this.owner.state,paused:this.hold};}
 volume(){if(this.voice)this.voice.h.volume(.35*this.owner.bgm*(this.voice.gain??1));}
 stop(){this.token++;const v=this.voice;this.voice=null;this.slot=null;if(v){clearTimeout(v.timer);v.pending=false;v.h.stop();v.h.unload();}this.note('stop');}
 pause(){this.hold=true;const v=this.voice;if(v?.id!=null){v.pending=false;v.h.pause(v.id);}this.note('pause');}
 sceneChanged(scene,{fresh=false}={}){
  this.scene=scene;
  if(scene==='PAUSE'){this.pause();return;}
  if(scene==='OVER'){this.stop();return;}
  const slot=slotFor(scene);this.hold=false;
  if(fresh||this.slot!==slot)this.stop();
  this.reconcile();
 }
 reconcile(){
  if(this.owner.state!=='UNLOCKED'||this.hold||this.scene==='OVER'||this.previewSlot)return;
  const slot=slotFor(this.scene);if(!slot)return;
  if(this.slot!==slot){this.stop();this.slot=slot;}
  if(this.voice){const v=this.voice;if(v.loaded&&v.id==null)this.play(v);else if(v.loaded&&v.id!=null&&!v.h.playing(v.id)&&!v.pending)this.play(v);return;}
  const cfg=this.settings.get(slot);if(cfg?.mode==='silent')return;
  const defaults=BGM[slot].map((path,i)=>({url:new URL('../../'+path,import.meta.url).href,format:i?'wav':'ogg'}));
  const choices=cfg?.mode==='custom'?[cfg.source,...defaults]:defaults;
  this.loadChoice(choices,0);
 }
 loadChoice(choices,index){
  const choice=choices[index];if(!choice){this.owner.warn('BGMを再生できません：'+this.slot);return;}
  const token=++this.token;const v={h:null,id:null,loaded:false,pending:false,token,choices,index,gain:choice.gain??1};
  const current=()=>this.voice===v&&this.token===token;
  const fail=(message)=>{if(!current())return;clearTimeout(v.timer);this.voice=null;v.h?.stop();v.h?.unload();this.owner.warn(message);this.loadChoice(choices,index+1);};
  v.h=new this.owner.Howl({src:[choice.url],format:[choice.format],html5:this.owner.html5,preload:false,loop:true,volume:.35*this.owner.bgm*v.gain,
   onload:()=>{if(current()){clearTimeout(v.timer);v.loaded=true;this.note('load',{format:choice.format});if(!this.hold&&this.owner.state==='UNLOCKED')this.play(v);}},
   onloaderror:()=>fail('BGM読込失敗：'+this.slot),
   onplayerror:()=>{if(!current())return;v.pending=false;this.owner.setState('LOCKED');this.pause();this.owner.warn('音声を有効にするには再試行してください。');},
   onplay:id=>{if(!current())return;v.id=id;v.pending=false;if(this.hold||this.owner.state!=='UNLOCKED'){v.h.pause(id);return;}this.note('play',{format:choice.format});},
   onend:()=>{if(current())this.note('loop');}});
  this.voice=v;v.timer=setTimeout(()=>fail('BGM読込タイムアウト：'+this.slot),10000);v.h.load();
 }
 play(v){if(v.pending||this.hold||this.owner.state!=='UNLOCKED')return;v.pending=true;try{v.id=v.id==null?v.h.play():v.h.play(v.id);if(typeof v.id!=='number')throw Error('BGM play');}catch(e){v.pending=false;this.owner.setState('LOCKED');this.owner.warn(String(e));}}
 setMode(slot,mode,source){if(!Object.hasOwn(BGM,slot)||!['standard','custom','silent'].includes(mode)||mode==='custom'&&(!source?.url||!source?.format))throw Error('BGM mode');this.settings.set(slot,{mode,source});if(slot===this.slot){this.stop();this.reconcile();}}
 // H will connect preview UI; normal BGM retains its position during preview.
 beginPreview(){if(this.previewSlot)return false;this.previewSlot=this.slot||'none';this.pause();return true;}
 endPreview(){if(!this.previewSlot)return;this.previewSlot=null;this.hold=this.scene==='PAUSE';this.reconcile();}
 dispose(){this.stop();}
}
