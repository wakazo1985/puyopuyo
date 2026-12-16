/* Research harness, not game source. Import original source at pinned commit; see CODE_AND_TECH_RESEARCH. */
function run(Grid,Pair,inputs){
const fixtures=inputs.slice(0,7).concat(inputs[7].cases.map(c=>({...c,width:6,height:12,mode:'resolve',rows:Array(12-c.bottom_up.length).fill('......').concat([...c.bottom_up].reverse())})));
const colors='ABCDE'; const results=[];
for(const f of fixtures){
 const g=new Grid(f.width,f.height);
 f.rows.forEach((row,y)=>[...row].forEach((v,x)=>{if(v!=='.')g.setCell(x,y,colors.indexOf(v))}));
 const stages=[];
 const gravity=()=>{for(let x=0;x<g.cols;x++){let w=g.rows-1;for(let y=g.rows-1;y>=0;y--){let v=g.getCell(x,y);if(v>=0){g.setCell(x,y,-1);g.setCell(x,w--,v)}}}};
 for(let k=0;k<20;k++){
  const groups=[],visited=new Set();
  for(let y=0;y<g.rows;y++)for(let x=0;x<g.cols;x++){let i=x*g.rows+y;if(visited.has(i))continue;g.findNeighbors(x,y,list=>{list.forEach(v=>visited.add(v));if(list.length>=4)groups.push(list)})}
  if(!groups.length)break;
  const counts={};for(const list of groups){const c=colors[g.getCellIndex(list[0])];counts[c]=(counts[c]||0)+list.length}
  const removed=groups.reduce((n,v)=>n+v.length,0);
  stages.push({colors:counts,removed});
  groups.forEach(list=>g.clearList(list));if(f.mode!=='resolve')break;gravity();
 }
 const expected=f.expected.chain_steps.map(s=>({colors:s.colors,removed:s.removed}));
 const same=(a,b)=>JSON.stringify(a,Object.keys(a).sort())===JSON.stringify(b,Object.keys(b).sort());
 const pass=stages.length===expected.length&&stages.every((s,i)=>s.removed===expected[i].removed&&same(s.colors,expected[i].colors))&&g.data.filter(x=>x>=0).length===f.expected.remaining;
 results.push({id:f.id,actual:stages,expected,remaining:g.data.filter(x=>x>=0).length,expectedRemaining:f.expected.remaining,pass});
}
const a=new Grid(6,13);a.setCell(0,0,1);a.setCell(0,1,1);a.setCell(0,2,1);a.setCell(0,3,1);let hiddenGroup=0;a.findNeighbors(0,1,l=>hiddenGroup=l.length);
const b=new Grid(6,13);b.setCell(0,12,2);const alias=b.getCell(1,-1);
const p=new Pair(),pg=new Grid(6,13);p.a.x=2;p.a.y=5;p.b.x=2;p.b.y=4;pg.setCell(3,5,1);p.rotate(pg);
return {results,limitations:[{id:'hidden-row participation',actual:hiddenGroup,expected:3,pass:hiddenGroup===3},{id:'out-of-range alias',actual:alias,expected:undefined,pass:alias===undefined},{id:'obstacle wall kick',actual:[p.a.x,p.a.y,p.rotation],expected:[1,5,1],pass:p.a.x===1&&p.rotation===1}]};
}
export {run};
