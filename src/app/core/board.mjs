// Modified from PuyoW findExplosionGroupsOnBoard (Apache-2.0, HJOW)
// and PuyoSim dropPuyo (MIT, Nick Woronekin). Coordinates adapted to RULE_SPEC.
export const COLORS='ABCDE', WIDTH=6, HEIGHT=12;
export const DIRECTIONS=[[0,-1],[1,0],[0,1],[-1,0]];
export function create(rows=Array(13).fill('......')){
 if(rows.length!==13||rows.some(r=>r.length!==6||[...r].some(c=>!'.ABCDE'.includes(c))))throw Error('invalid board');
 return rows.map(r=>[...r]);
}
export const snapshot=b=>b.map(r=>r.join(''));
export const at=(b,x,y)=>y===-2?'.':b[y+1]?.[x];
export const count=b=>b.flat().filter(c=>c!=='.').length;
export const defeated=b=>at(b,2,0)!=='.'||at(b,2,-1)!=='.';
export function groups(b){
 const visited=new Set(),out=[];
 for(let y=0;y<HEIGHT;y++)for(let x=0;x<WIDTH;x++){
  const color=at(b,x,y),key=x+','+y;
  if(!COLORS.includes(color)||visited.has(key))continue;
  const cells=[],queue=[[x,y]];visited.add(key);
  while(queue.length){const [u,v]=queue.pop();cells.push([u,v]);
   for(const [dx,dy] of DIRECTIONS){const nx=u+dx,ny=v+dy,k=nx+','+ny;
    if(nx>=0&&nx<WIDTH&&ny>=0&&ny<HEIGHT&&at(b,nx,ny)===color&&!visited.has(k)){visited.add(k);queue.push([nx,ny]);}
   }
  }
  if(cells.length>=4)out.push({color,cells});
 }
 return out;
}
export function gravity(b){
 const moves=[];
 for(let x=0;x<WIDTH;x++)for(let y=HEIGHT-2;y>=-1;y--){
  const color=at(b,x,y);if(color==='.'||at(b,x,y+1)!=='.')continue;
  let to=y;while(to<HEIGHT-1&&at(b,x,to+1)==='.')to++;
  b[to+1][x]=color;b[y+1][x]='.';moves.push({x,y,to,color});
 }
 return moves;
}
export function erase(b,gs){for(const g of gs)for(const [x,y] of g.cells)b[y+1][x]='.';}
