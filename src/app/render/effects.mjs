// Jeweled Tween interpolation, adapted to immutable logical tick snapshots.
export const clamp01=t=>Math.max(0,Math.min(1,t));
export function eraseStyle(remaining,reduced=false){const t=clamp01((12-remaining)/12);return reduced?{alpha:1,scale:1}:{alpha:1-t,scale:1-.45*t};}
export function gravityY(move,remaining,total,reduced=false){return reduced?move.to:Math.min(move.to,move.y+Math.max(0,total-remaining)/6);}
export function gravityTicks(moves){return 6*Math.max(0,...moves.map(m=>m.to-m.y));}
export function allClearActive(s){let i=s.events.findLastIndex(e=>e.type==='ALL_CLEAR');if(i<0)return false;return s.events.slice(i+1).every(e=>e.type!=='LOCK'&&e.type!=='RESULT');}
