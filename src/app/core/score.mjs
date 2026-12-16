// Modified from PuyoSim clearBonus (MIT, Nick Woronekin); classic coefficients.
export const CHAIN=[0,8,16,32,64,96,128,160,192,224,256,288,320,352,384,416,448,480,512];
export const GROUP=[0,2,3,4,5,6,7,10], COLOR=[0,3,6,12,24];
export function stageScore(chain,groups){
 if(!Number.isInteger(chain)||chain<1||chain>19)throw Error('invalid chain');
 if(!groups.length)return 0;
 let total=0,bonus=CHAIN[chain-1];const colors=new Set();
 for(const g of groups){const n=g.cells.length;if(n<4)throw Error('invalid group');total+=n;colors.add(g.color);bonus+=GROUP[Math.min(7,n-4)];}
 bonus+=COLOR[colors.size-1];return total*10*Math.min(999,Math.max(1,bonus));
}
export function addScore(score,delta){
 if(!Number.isSafeInteger(score)||score<0||!Number.isSafeInteger(delta)||delta<0)throw Error('invalid score');
 return delta>Number.MAX_SAFE_INTEGER-score?Number.MAX_SAFE_INTEGER:score+delta;
}
