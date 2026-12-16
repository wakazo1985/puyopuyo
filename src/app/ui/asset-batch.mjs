import {SLOTS} from './flow.mjs';
// Explicit per-file ID selection; no implicit filename/order assignment.
export function batchRows(container,files,ids,onChange){
 container.replaceChildren();const rows=[];
 for(const file of files){const row=document.createElement('div');row.className='asset-batch-row';
 const name=document.createElement('span');name.textContent=file.name;const select=document.createElement('select');select.setAttribute('aria-label',file.name+' の割当て');
 const placeholder=new Option('対象を選択','');select.append(placeholder);
 for(const s of SLOTS.filter(s=>ids.includes(s.id)))select.append(new Option(s.role+' ('+s.id+')',s.id));
 row.append(name,select);container.append(row);rows.push({file,select});select.addEventListener('change',onChange);}
 return ()=>rows.map(({file,select})=>[select.value,file]);
}
