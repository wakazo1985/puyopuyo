export const LABELS={left:'左移動',right:'右移動',cw:'右回転',ccw:'左回転',soft:'ソフト落下',pause:'ポーズ',previous:'前の項目',next:'次の項目',confirm:'決定',back:'戻る'};
export function keyLabel(code){return ({ArrowLeft:'←',ArrowRight:'→',ArrowDown:'↓',ArrowUp:'↑',Escape:'Esc',Enter:'Enter',Space:'Space'})[code]||code.replace(/^Key/,'').replace(/^Digit/,'');}
export function keyText(mapping){return Object.entries(mapping.game).map(([k,v])=>LABELS[k]+' '+keyLabel(v)).join(' ／ ');}
export function keyRows(mapping){return ['game','menu'].flatMap(ctx=>Object.entries(mapping[ctx]).map(([k,v])=>({ctx,k,label:LABELS[k],code:v}))); }
