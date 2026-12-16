// 02-B: pure resolution; timed animation scheduling belongs to 02-C.
import {create,snapshot,groups,gravity,erase,count,defeated} from './board.mjs';
import {stageScore,addScore} from './score.mjs';
export {create,snapshot,defeated} from './board.mjs';
export {applyPair} from './pair.mjs';
export function resolveChains(b,{connectivityOnly=false,score=0}={}){
 const stages=[],events=[],initialMoves=connectivityOnly?[]:gravity(b);let removed=0,gain=0;
 for(let chain=1;chain<=19;chain++){
  const gs=groups(b);if(!gs.length)break;
  const n=gs.reduce((s,g)=>s+g.cells.length,0),points=stageScore(chain,gs),colors={};
  for(const g of gs)colors[g.color]=(colors[g.color]||0)+g.cells.length;
  erase(b,gs);const moves=connectivityOnly?[]:gravity(b);
  stages.push({chain,colors,removed:n,score:points,groups:gs,moves,after:snapshot(b)});
  events.push({type:'ERASE',chain,removed:n,score:points});
  removed+=n;gain+=points;score=addScore(score,points);
  if(connectivityOnly)break;
 }
 const remaining=count(b),allClear=stages.length>0&&remaining===0;
 if(allClear)events.push({type:'ALL_CLEAR'});
 return {stages,events,initialMoves,remaining,removed,gain,score,rows:snapshot(b),allClear,defeated:defeated(b)};
}

// Called once at READY completion; timer ownership belongs to 02-C.
export function openingPairs(rng){return rng.opening();}
// Called after chain resolution; a defeat never consumes random words.
export function advancePair(board,next,rng){
 if(defeated(board))return {gameOver:true,current:null,next:null};
 if(typeof next!=='string'||!/^[ABCDE]{2}$/.test(next))throw Error('invalid NEXT');
 return {gameOver:false,current:next,next:rng.next()};
}
