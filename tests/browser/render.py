"""E Canvas render and 01 stock asset integration."""
import json
from playwright.sync_api import sync_playwright
from browser_backend import selected_engine
def run():
    with sync_playwright() as p:
        browser=selected_engine(p).launch()
        page=browser.new_page(viewport={"width":1280,"height":720},device_scale_factor=2)
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto("http://127.0.0.1:8000/puyopuyo/")
        data=page.evaluate("""async()=>{const {ImageStore}=await import('./app/assets/resolve.mjs');const s=new ImageStore();await s.load();return [...s.stock].map(([c,i])=>[c,i.naturalWidth,i.naturalHeight]).sort();}""")
        assert data==[[c,128,128] for c in "ABCDE"],data
        page.locator("#screen-TITLE [data-action=start]").click()
        page.wait_for_function("document.querySelector('#game-input').dataset.state==='FALLING'")
        dimensions=page.locator("#board").evaluate("(c)=>({w:c.width,h:c.height,css:c.getBoundingClientRect().width})")
        assert dimensions["w"]==round(dimensions["css"]*2),dimensions
        assert dimensions["h"]==dimensions["w"]*2,dimensions
        assert page.locator("#next").text_content()!="—"
        result=page.evaluate("""async()=>{const {ImageStore}=await import('./app/assets/resolve.mjs');const {sprite,drawBoard}=await import('./app/render/board.mjs');const store=new ImageStore();await store.load();const c=document.createElement('canvas');c.width=c.height=40;const ctx=c.getContext('2d');sprite(ctx,store,'A',0,0,40,{marks:false});const first=[...ctx.getImageData(20,20,1,1).data];store.stock.delete('A');ctx.clearRect(0,0,40,40);sprite(ctx,store,'A',0,0,40,{marks:false});const fallback=[...ctx.getImageData(20,20,1,1).data];return {first,fallback,edge:[...ctx.getImageData(0,0,1,1).data]};}""")
        assert result["first"][3]>0 and result["fallback"][3]==255 and result["edge"][3]==0,result
        # Test real Canvas output with explicit reference snapshots. The candidate
        # image is a decoded in-memory canvas; no persistence or upload is claimed.
        detail=page.evaluate("""async()=>{
          const {ImageStore,COLORS}=await import('./app/assets/resolve.mjs');
          const {drawBoard,contained,ghostProjection}=await import('./app/render/board.mjs');
          const {Session}=await import('./app/core/session.mjs');
          const store=new ImageStore();await store.load();
          const b=document.createElement('canvas'),n=document.createElement('canvas');
          b.style.cssText='width:240px;height:480px';n.style.cssText='width:40px;height:80px';
          document.body.append(b,n);
          const check=(condition,label)=>{if(!condition)throw Error(label);checks.push(label);};
          const checks=[];
          const make=(over={})=>({rows:Array(13).fill('......'),state:'FALLING',pair:null,next:null,remaining:0,events:[],moves:[],targets:[],...over});
          const pixel=(canvas,x,y)=>[...canvas.getContext('2d').getImageData(x*2,y*2,1,1).data];
          const center=(x,y)=>pixel(b,x*40+20,y*40+20);
          const rgb=c=>COLORS[c].rgb.slice(1).match(/../g).map(v=>parseInt(v,16));
          const same=(a,c)=>a.slice(0,3).every((v,i)=>Math.abs(v-c[i])<=2);
          const shot=(s,opts={})=>{const before=JSON.stringify(s);const e=drawBoard(b,n,s,store,{marks:false,...opts});if(before!==JSON.stringify(s))throw Error('renderer mutated snapshot');return e;};
          const empty=make({state:'READY'});shot(empty);
          check(pixel(n,20,20)[3]===0&&pixel(n,20,60)[3]===0,'READY next empty');
          for(const color of 'ABCDE'){
            const rows=Array(13).fill('......');rows[12]=color+'.....';
            const s=make({rows,pair:{x:2,y:1,r:0,colors:color+color},next:color+color});
            shot(s);
            check(same(center(0,11),rgb(color))&&same(center(2,1),rgb(color))&&same(center(2,0),rgb(color)),'stock fixed and falling '+color);
            check(same(pixel(n,20,20),rgb(color))&&same(pixel(n,20,60),rgb(color)),'stock NEXT '+color);
            const ghost=center(2,11);const expected=rgb(color).map((v,i)=>Math.round(v*.25+[11,18,32][i]*.75));
            check(ghost.slice(0,3).every((v,i)=>Math.abs(v-expected[i])<=2),'ghost alpha 0.25 '+color);
            const custom=document.createElement('canvas');custom.width=32;custom.height=16;
            const cx=custom.getContext('2d');cx.fillStyle='#ff00ff';cx.fillRect(0,0,32,16);
            store.set(color,custom);shot(s);
            check(same(center(0,11),[255,0,255])&&same(center(2,1),[255,0,255])&&same(pixel(n,20,20),[255,0,255]),'candidate shared '+color);
            check(!same(pixel(b,20,11*40+5),[255,0,255]),'candidate contained '+color);
            store.reset(color);shot(s);
            check(same(center(0,11),rgb(color)),'reset stock '+color);
          }
          const rows=Array(13).fill('......');rows[12]='AAAA..';
          const erase=make({state:'ERASE',rows,targets:[{color:'A',cells:[[0,11],[1,11],[2,11],[3,11]]}],remaining:12});
          shot(erase);check(same(center(0,11),rgb('A')),'erase initial');
          shot({...erase,remaining:6});const faded=center(0,11);check(faded[0]<232&&faded[0]>11,'erase midpoint');
          shot({...erase,remaining:0});check(same(center(0,11),[11,18,32]),'erase end');
          shot({...erase,remaining:6},{reduced:true});check(same(center(0,11),rgb('A')),'reduced erase');
          const gRows=Array(13).fill('......');gRows[3]='B.....';
          const g=make({state:'GRAVITY',rows:gRows,moves:[{x:0,y:2,to:10,color:'B'}],remaining:48});
          shot(g);check(same(center(0,2),rgb('B')),'gravity initial');
          shot({...g,remaining:24});check(same(center(0,6),rgb('B'))&&same(center(0,2),[11,18,32]),'gravity midpoint no duplicate');
          shot({...g,remaining:0});check(same(center(0,10),rgb('B')),'gravity end');
          shot({...g,remaining:24},{reduced:true});check(same(center(0,10),rgb('B')),'reduced gravity');
          check(shot(make({events:[{type:'ALL_CLEAR'}]})).allClear,'all clear indication');
          check(!shot(make({events:[{type:'ALL_CLEAR'},{type:'LOCK'}]})).allClear,'all clear cleared on next lock');
          const a=new Session(),control=new Session();a.start(1);control.start(1);
          for(let i=0;i<960;i++){const f={soft:i%8<4,left:i%29===0,cw:i%43===0};a.tick(f);control.tick(f);shot(a.snapshot(),{reduced:i%2===0});if(JSON.stringify(a.snapshot())!==JSON.stringify(control.snapshot()))throw Error('logical divergence '+i);}
          check(true,'960 rendered ticks vs unrendered control');
          b.remove();n.remove();return {checks,count:checks.length};
        }""")
        assert detail["count"]==42,detail
        print(json.dumps({"stage":"02-E","extended":detail},ensure_ascii=False))
        assert not errors,errors
        browser.close()
    print(json.dumps({"stage":"02-E","render":"PASS","stock":data,"dimensions":dimensions,"pixels":result,"errors":errors}))
if __name__=="__main__":run()
