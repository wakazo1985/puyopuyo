// 02-C: integrate 02-B board/pair/score primitives; no second rules engine.
import {create,snapshot,gravity,groups,erase,count} from './board.mjs';
import {spawn,stepPair,applyPair,valid} from './pair.mjs';
import {stageScore,addScore} from './score.mjs';
import {generator,secureSeed} from './random.mjs';
import {openingPairs,advancePair} from './rules.mjs';
export const ACTIVE=new Set(['READY','FALLING','ERASE','GRAVITY']);
export class Session {
 constructor({onFence=()=>{},onResult=()=>{},onSE=()=>{},seedSource=secureSeed}={}){this.onFence=onFence;this.onResult=onResult;this.onSE=onSE;this.audioSession=0;this.audioId=0;this.seedSource=seedSource;this.state='TITLE';this.reset();}
 emitSE(type,detail={}){try{this.onSE({type,session:this.audioSession,id:++this.audioId,...detail});}catch{/* Audio never changes logical game progression. */}}
 reset(){this.board=create();this.pair=null;this.current=null;this.next=null;this.rng=null;this.score=0;this.chain=0;this.remaining=0;this.tickCount=0;this.turn=0;this.events=[];this.lockCount=0;this.moves=[];this.targets=[];this.gravityTarget=null;this.suspended=null;this.resultSent=false;this.error=null;}
 start(seed){if(!['TITLE','RESULT','PAUSE'].includes(this.state))return false;let rng;try{rng=generator(seed===undefined?this.seedSource():seed);}catch(e){this.error=String(e);return false;}this.reset();this.rng=rng;this.state='READY';this.remaining=60;this.audioSession++;this.audioId=0;this.emitSE('START');this.onFence();return true;}
 pause(silent=false){if(!ACTIVE.has(this.state))return false;this.suspended=this.state;this.state='PAUSE';if(this.pair)this.pair.quick=null;this.emitSE('PAUSE',{silent});this.onFence();return true;}
 resume(){if(this.state!=='PAUSE')return false;this.state=this.suspended;this.suspended=null;this.onFence();return true;}
 title(){if(!['PAUSE','RESULT'].includes(this.state))return false;this.reset();this.state='TITLE';this.emitSE('TITLE');this.onFence();return true;}
 snapshot(){return {state:this.state,rows:snapshot(this.board),pair:this.pair?{...this.pair}:null,current:this.current,next:this.next,score:this.score,chain:this.chain,remaining:this.remaining,tick:this.tickCount,turn:this.turn,words:this.rng?.words??0,lockCount:this.lockCount,events:this.events.map(e=>({...e})),moves:this.moves.map(m=>({...m})),targets:this.targets.map(g=>({color:g.color,cells:g.cells.map(c=>[...c])}))};}
 spawn(){this.pair=spawn(this.current);if(!valid(this.board,this.pair))throw Error('blocked spawn');this.turn++;this.chain=0;this.state='FALLING';this.remaining=0;this.onFence();}
 tick(input={}){
  if(!ACTIVE.has(this.state))return false;
  if(input.pause){this.pause();return false;}
  this.tickCount++;
  if(this.state==='READY'){if(--this.remaining===0){const o=openingPairs(this.rng);this.current=o.current;this.next=o.next;this.spawn();}return true;}
  if(this.state==='FALLING'){
   const before=this.pair.r;const r=stepPair(this.board,this.pair,input,this.tickCount);if(this.pair.r!==before)this.emitSE('ROTATE');this.score=addScore(this.score,r.delta);
   if(r.lock){const p=this.pair;const result=applyPair(this.board,p);this.lockCount++;this.events.push({type:'LOCK',turn:this.turn,contact:p.contact,recontacts:p.recontacts,discard:result.discard});this.emitSE('LOCK');this.pair=null;this.beginGravity();}
   return ACTIVE.has(this.state);
  }
  if(this.state==='ERASE'){if(--this.remaining===0){erase(this.board,this.targets);this.targets=[];this.beginGravity();}return ACTIVE.has(this.state);}
  if(this.state==='GRAVITY'){if(--this.remaining===0){this.board=this.gravityTarget;this.gravityTarget=null;this.moves=[];this.find();}return ACTIVE.has(this.state);}
  return true;
 }
 beginGravity(){const b=create(snapshot(this.board));this.moves=gravity(b);const max=Math.max(0,...this.moves.map(m=>m.to-m.y));if(max){this.gravityTarget=b;this.remaining=max*6;this.state='GRAVITY';}else this.find();}
 find(){this.targets=groups(this.board);if(!this.targets.length){this.finish();return;}this.chain++;const gain=stageScore(this.chain,this.targets),removed=this.targets.reduce((n,g)=>n+g.cells.length,0);this.score=addScore(this.score,gain);this.events.push({type:'ERASE',chain:this.chain,removed,score:gain});this.state='ERASE';this.remaining=12;this.emitSE('ERASE',{chain:this.chain});}
 finish(){if(this.chain&&count(this.board)===0){this.events.push({type:'ALL_CLEAR'});this.emitSE('ALL_CLEAR');}const n=advancePair(this.board,this.next,this.rng);if(n.gameOver){this.state='RESULT';this.current=this.next=this.pair=null;this.remaining=0;if(!this.resultSent){this.resultSent=true;this.events.push({type:'RESULT',score:this.score});this.emitSE('OVER');this.emitSE('RESULT');this.onResult(this.score);}this.onFence();}else{this.current=n.current;this.next=n.next;this.spawn();}}
}
