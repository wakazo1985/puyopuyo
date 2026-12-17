import {test} from 'node:test';import assert from 'node:assert/strict';import {modal} from '../../src/app/ui/dialog.mjs';
// Simulate delivery of the native close event one task after close().
// Actual browser modal/keyboard behavior is covered in navigation.py.
const nextTask=()=>new Promise(r=>setTimeout(r,10));
function harness(){
 const make=id=>({id,isConnected:true,disabled:false,hidden:false,textContent:'',closest:()=>null,focus(){document.activeElement=this;}});
 const start=make('start'),help=make('help'),yes=make('yes'),no=make('no'),h2=make('h2'),p=make('p');
 const elements={'[data-yes]':yes,'[data-no]':no,h2,p};
 const dialog={open:false,querySelector:key=>elements[key],showModal(){this.open=true;},close(){this.open=false;setTimeout(()=>this.onclose?.(),0);}};
 return {start,help,yes,no,h2,dialog};
}
test('close restores focus before next input; delayed close does not steal focus',async()=>{
 const previous=globalThis.document;globalThis.document={activeElement:null};
 try{const {start,help,no,dialog}=harness();start.focus();let cancels=0;
 modal(dialog,{title:'error',message:'x',onlyClose:true,onCancel:()=>cancels++});
 no.onclick();assert.equal(document.activeElement,start);help.focus();await nextTask();
 assert.equal(document.activeElement,help);assert.equal(cancels,1);
 }finally{globalThis.document=previous;}
});
test('delayed close event does not dismiss a new dialog on the same element',async()=>{
 const previous=globalThis.document;globalThis.document={activeElement:null};
 try{const {start,yes,no,h2,dialog}=harness();start.focus();let cancels=0;
 modal(dialog,{title:'confirm',message:'x',onConfirm:()=>modal(dialog,{title:'nested',message:'y',onlyClose:true,onCancel:()=>cancels++})});
 yes.onclick();await nextTask();assert.equal(dialog.open,true);assert.equal(h2.textContent,'nested');assert.equal(cancels,0);
 no.onclick();await nextTask();assert.equal(cancels,1);assert.equal(document.activeElement,start);
 }finally{globalThis.document=previous;}
});
