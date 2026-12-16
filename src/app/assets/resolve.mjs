// 01-C fixed Kenney CC0 palette. One image per logical color, no rules dependency.
export const COLORS=Object.freeze({"A":{"id":"puyo.color.1","rgb":"#E85C58","path":"assets/puyo/A.png"},"B":{"id":"puyo.color.2","rgb":"#48B875","path":"assets/puyo/B.png"},"C":{"id":"puyo.color.3","rgb":"#4F9CEB","path":"assets/puyo/C.png"},"D":{"id":"puyo.color.4","rgb":"#F6CC49","path":"assets/puyo/D.png"},"E":{"id":"puyo.color.5","rgb":"#A878D8","path":"assets/puyo/E.png"}}); 
export class ImageStore {
 constructor({onWarning=()=>{}}={}){this.stock=new Map();this.custom=new Map();this.onWarning=onWarning;}
 async load(){await Promise.all(Object.entries(COLORS).map(async ([c,v])=>{try{const image=new Image();image.src=new URL('../../'+v.path,import.meta.url).href;await image.decode();if(image.naturalWidth!==128||image.naturalHeight!==128)throw Error('stock dimensions');this.stock.set(c,image);}catch{this.onWarning(c+'：標準画像を読み込めないため丸で表示します。');}}));return this;}
 resolve(c){return this.custom.get(c)??this.stock.get(c)??null;}
 // Only a successfully decoded candidate supplied by the later asset service.
 set(c,image){if(!Object.hasOwn(COLORS,c)||!(image?.naturalWidth||image?.width)||!(image?.naturalHeight||image?.height))throw Error('invalid decoded image');this.custom.set(c,image);}
 reset(c){this.custom.delete(c);}
}
