// Adapted from puyoai KumipuyoMovingState rotation/freefall (MIT).
// RULE_SPEC overrides coordinate system, quick-turn timing and contact limits.
import {at,DIRECTIONS,COLORS} from './board.mjs';
export function cells(p){const [dx,dy]=DIRECTIONS[p.r];return [[p.x,p.y],[p.x+dx,p.y+dy]];}
export function valid(b,p){return Number.isInteger(p.r)&&p.r>=0&&p.r<4&&p.y>=-1&&cells(p).every(([x,y])=>Number.isInteger(x)&&Number.isInteger(y)&&x>=0&&x<6&&y>=-2&&y<=11&&at(b,x,y)==='.');}
export function spawn(colors){if(typeof colors!=='string'||colors.length!==2||[...colors].some(c=>!COLORS.includes(c)))throw Error('invalid pair');return {x:2,y:0,r:0,colors,phase:0,deepest:0,contact:0,recontacts:0,grounded:false,ever:false,quick:null,locked:false};}
function turn(b,p,d){const r=(p.r+d+4)%4,[dx,dy]=DIRECTIONS[r];const q={...p,r};if(valid(b,q))return q;const kick=dx?{...q,x:p.x-dx}:dy===1?{...q,y:p.y-1}:null;return kick&&valid(b,kick)?kick:null;}
export function rotate(b,p,d,tick){
 const q=turn(b,p,d);if(q){Object.assign(p,q,{quick:null,deepest:Math.max(p.deepest,q.y)});return true;}
 if(p.r%2===0&&!turn(b,p,-d)){
  if(p.quick?.d===d&&tick-p.quick.tick>=1&&tick-p.quick.tick<=15){const [,child]=cells(p),q={...p,x:child[0],y:child[1],r:(p.r+2)%4};if(valid(b,q)){Object.assign(p,q,{quick:null,deepest:Math.max(p.deepest,q.y)});return true;}p.quick=null;return false;}
  p.quick={d,tick};
 }else p.quick=null;
 return false;
}
export function stepPair(b,p,{left=false,right=false,cw=false,ccw=false,soft=false}={},tick=0){
 if(p.locked||p.lockPending||!valid(b,p))throw Error('inactive/invalid pair');
 let delta=0;
 if(left!==right){const q={...p,x:p.x+(right?1:-1)};if(valid(b,q))Object.assign(p,q,{quick:null});}
 if(p.quick&&tick-p.quick.tick>15)p.quick=null;
 if(cw&&ccw)p.quick=null;else if(cw||ccw)rotate(b,p,cw?1:-1,tick);
 p.phase+=soft?12:1;
 if(p.phase>=36){const q={...p,y:p.y+1};if(valid(b,q)){p.y=q.y;p.phase-=36;p.quick=null;if(soft&&p.y>p.deepest)delta=1;p.deepest=Math.max(p.deepest,p.y);}else p.phase=0;}
 const ground=!valid(b,{...p,y:p.y+1});
 if(ground){p.contact++;if(!p.grounded){if(p.ever)p.recontacts++;p.ever=true;}}
 p.grounded=ground;
 const lock=ground&&(p.contact>=30||p.recontacts>=8);
 if(lock)p.lockPending=true;
 return {delta,lock};
}
export function applyPair(b,p){
 if(p.locked||!valid(b,p))throw Error('duplicate/invalid LOCK');
 const positions=cells(p);let discard=0;
 positions.forEach(([x,y],i)=>{if(y===-2)discard++;else b[y+1][x]=p.colors[i];});
 p.locked=true;p.quick=null;return {discard};
}
