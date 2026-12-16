// Adapted from Canvas Arcade FixedStepper (MIT, Fabiano Arthur).
// RULE_SPEC §5/13: integer microseconds, no catch-up after pause.
export class Clock {
 constructor(){this.reset();}
 reset(now=0){this.last=now;this.phase=0;this.running=false;this.processed=0;}
 resume(now){this.last=now;this.running=true;}
 pause(){this.running=false;}
 advance(now,step,fence=()=>{}){
  if(!Number.isSafeInteger(now))throw Error('clock expects integer microseconds');
  const old=this.last,gap=now-old;this.last=now;
  if(!this.running)return 0;
  if(gap<0){fence('reverse');return 0;}
  if(gap>250000){this.pause();fence('gap');return 0;}
  let units=this.phase+gap*60,boundary=old*60+1000000-this.phase,n=0;
  while(units>=1000000){
   units-=1000000;n++;this.processed++;
   if(step(boundary)===false||!this.running){this.phase=0;this.pause();return n;}
   boundary+=1000000;
  }
  this.phase=units;return n;
 }
}
