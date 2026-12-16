// SeedGoat xorshift32 transition (MIT, ImIcterine); unsigned integer output, strict seed.
const POOLS=['ABC','ABD','ABE','ACD','ACE','ADE','BCD','BCE','BDE','CDE'];
export function secureSeed(crypto=globalThis.crypto){const a=new Uint32Array(1);for(let i=0;i<64;i++){crypto.getRandomValues(a);if(a[0])return a[0];}throw Error('seed unavailable');}
export function generator(seed){
 if(!Number.isInteger(seed)||seed<1||seed>4294967295)throw Error('invalid seed');
 let state=seed,words=0,opened=false;
 function draw(){let x=state;x^=x<<13;x^=x>>>17;x^=x<<5;state=x>>>0;words++;return state;}
 return {draw,get words(){return words;},get state(){return state;},
 opening(){if(opened)throw Error('opening already generated');opened=true;let u;for(let i=0;i<64;i++){u=draw();if(u<=4294967290)break;}const pool=POOLS[(u-1)%10];let s='';for(let i=0;i<4;i++)s+=pool[(draw()-1)%3];return {current:s.slice(0,2),next:s.slice(2),pool};},
 next(){if(!opened)throw Error('opening required');return 'ABCDE'[(draw()-1)%5]+'ABCDE'[(draw()-1)%5];}};
}
