// sergiss grid/pair render: draw each cell, ellipse fallback. Jeweled DPR/transform.
// FitToBounds copied from pinned FilePond source by build.mjs.
import {fitToBounds} from './fitToBounds.mjs';
import {create,gravity} from '../core/board.mjs';
import {cells,valid,applyPair} from '../core/pair.mjs';
import {COLORS} from '../assets/resolve.mjs';
import {eraseStyle,gravityY,gravityTicks,allClearActive} from './effects.mjs';
export function ghostProjection(rows,pair){
 if(!pair)return {landing:null,settled:null,visible:[]};
 const b=create(rows),p={...pair};if(!valid(b,p))return {landing:null,settled:null,visible:[]};
 while(valid(b,{...p,y:p.y+1}))p.y++;
 const landing=cells(p);applyPair(b,p);const moves=gravity(b),settled=landing.map(([x,y])=>y===-2?null:[x,moves.find(m=>m.x===x&&m.y===y)?.to??y]);
 const present=new Set(cells(pair).map(c=>c.join(',')));
 return {landing,settled,visible:settled.flatMap((pos,i)=>pos&&pos[1]>=0&&!present.has(pos.join(','))?[{x:pos[0],y:pos[1],color:pair.colors[i]}]:[])};
}
export function contained(w,h,size){if(!(w>0&&h>0&&size>0))throw Error('invalid dimensions');const f=fitToBounds(w,h,size*.9,size*.9);return {width:Math.min(size*.9,f.width),height:Math.min(size*.9,f.height)};}
function marker(ctx,c,x,y,size){const r=size*.15;ctx.beginPath();if(c==='A')ctx.arc(x,y,r,0,Math.PI*2);else{const n=c==='B'?3:c==='E'?10:4;for(let i=0;i<n;i++){const a=-Math.PI/2+i*2*Math.PI/n+(c==='C'?Math.PI/4:0),v=c==='E'&&i%2?r*.45:r;const X=x+Math.cos(a)*v,Y=y+Math.sin(a)*v;i?ctx.lineTo(X,Y):ctx.moveTo(X,Y);}ctx.closePath();}ctx.lineWidth=Math.max(1,size*.045);ctx.strokeStyle='#fff';ctx.fillStyle='#18202e';ctx.fill();ctx.stroke();}
export function sprite(ctx,store,c,x,y,size,{alpha=1,scale=1,marks=true}={}){
 if(!COLORS[c])return;ctx.save();ctx.globalAlpha=alpha;ctx.translate(x+size/2,y+size/2);ctx.scale(scale,scale);const image=store.resolve(c);
 if(image){const {width,height}=contained(image.naturalWidth||image.width,image.naturalHeight||image.height,size);ctx.drawImage(image,-width/2,-height/2,width,height);}
 else{ctx.fillStyle=COLORS[c].rgb;ctx.beginPath();ctx.ellipse(0,0,size*.45,size*.45,0,0,Math.PI*2);ctx.fill();}
 if(marks)marker(ctx,c,0,0,size);ctx.restore();
}
function surface(canvas){const box=canvas.getBoundingClientRect();if(!box.width||!box.height)return null;const dpr=window.devicePixelRatio||1;const w=Math.round(box.width*dpr),h=Math.round(box.height*dpr);if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;const ctx=canvas.getContext('2d');if(!ctx)return null;ctx.setTransform(w/box.width,0,0,h/box.height,0,0);ctx.imageSmoothingEnabled=true;ctx.clearRect(0,0,box.width,box.height);return {ctx,w:box.width,h:box.height};}
export function drawBoard(canvas,nextCanvas,s,store,{marks=true,reduced=false}={}){
 const a=surface(canvas);if(a){const {ctx,w,h}=a,size=Math.min(w/6,h/12);ctx.fillStyle='#0b1220';ctx.fillRect(0,0,w,h);ctx.save();ctx.beginPath();ctx.rect(0,0,size*6,size*12);ctx.clip();ctx.strokeStyle='#253249';ctx.lineWidth=.5;
 for(let y=0;y<12;y++)for(let x=0;x<6;x++)ctx.strokeRect(x*size,y*size,size,size);
 const moving=new Set(s.moves.map(m=>m.x+','+m.y)),erasing=new Set(s.targets.flatMap(g=>g.cells.map(p=>p.join(','))));
 for(let y=0;y<12;y++)for(let x=0;x<6;x++){const c=s.rows[y+1][x];if(c==='.'||moving.has(x+','+y))continue;const fx=erasing.has(x+','+y)?eraseStyle(s.remaining,reduced):{};sprite(ctx,store,c,x*size,y*size,size,{...fx,marks});}
 const total=gravityTicks(s.moves);for(const m of s.moves)sprite(ctx,store,m.color,m.x*size,gravityY(m,s.remaining,total,reduced)*size,size,{marks});
 if(s.pair){for(const g of ghostProjection(s.rows,s.pair).visible)sprite(ctx,store,g.color,g.x*size,g.y*size,size,{alpha:.25,marks});cells(s.pair).forEach(([x,y],i)=>{if(y>=0)sprite(ctx,store,s.pair.colors[i],x*size,y*size,size,{marks});});}
 ctx.restore();}
 const n=surface(nextCanvas);if(n&&s.next){const size=Math.min(n.w,n.h/2);sprite(n.ctx,store,s.next[1],0,0,size,{marks});sprite(n.ctx,store,s.next[0],0,size,size,{marks});}
 return {allClear:allClearActive(s)};
}
