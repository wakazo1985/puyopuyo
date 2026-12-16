import base64, hashlib, io, json, math, struct, subprocess, sys, wave, time
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

def png(w,h,alpha=255):
    f=io.BytesIO(); Image.new('RGBA',(w,h),(232,92,88,alpha)).save(f,format='PNG');return f.getvalue()
def wav(seconds=.15, hz=440, channels=1, silent=False):
    f=io.BytesIO();n=round(44100*seconds)
    with wave.open(f,'wb') as w:
        w.setnchannels(channels);w.setsampwidth(2);w.setframerate(44100)
        w.writeframes(b''.join(struct.pack('<h',0 if silent else round(8000*math.sin(2*math.pi*hz*i/44100)))*channels for i in range(n)))
    return f.getvalue()
def convert(b,fmt,codec):
    return subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-f','wav','-i','pipe:0','-map_metadata','-1','-c:a',codec,'-f',fmt,'pipe:1'],input=b,stdout=subprocess.PIPE,check=True).stdout

out=Path(sys.argv[1] if len(sys.argv)>1 else '.');out.mkdir(exist_ok=True,parents=True)
w=wav(); files={'valid.png':png(128,128),'transparent.png':png(128,128,0),'max-dimension.png':png(1024,1024),'too-wide.png':png(1025,1),'broken.png':b'\x89PNG\r\n\x1a\n','tone.wav':w,'tone.mp3':convert(w,'mp3','libmp3lame'),'tone.ogg':convert(w,'ogg','libvorbis'),'silent.wav':wav(silent=True),'six-seconds.wav':wav(6),'broken.mp3':b'ID3\x04\x00\x00\x00\x00\x00\x00'}
meta=[]
for name,b in files.items():
    (out/name).write_bytes(b);meta.append({'file':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844});page.set_content('<canvas width="128" height="128"></canvas>')
    js='''async ({name,bytes})=>{let a=Uint8Array.from(atob(bytes),x=>x.charCodeAt(0));try{if(name.endsWith('.png')){let img=await createImageBitmap(new Blob([a],{type:'image/png'}));let c=document.createElement('canvas');c.width=img.width;c.height=img.height;let g=c.getContext('2d');g.drawImage(img,0,0);let d=g.getImageData(0,0,c.width,c.height).data;let alpha=0;for(let i=3;i<d.length;i+=4)alpha=Math.max(alpha,d[i]);return {decoded:true,w:img.width,h:img.height,alpha}}let ctx=new OfflineAudioContext(1,128,44100);let buf=await ctx.decodeAudioData(a.buffer);let peak=0;for(let c=0;c<buf.numberOfChannels;c++)for(let x of buf.getChannelData(c))peak=Math.max(peak,Math.abs(x));return {decoded:true,seconds:buf.duration,channels:buf.numberOfChannels,peak}}catch(e){return {decoded:false,error:e.name}}}'''
    results=[]
    for n,v in files.items():
        r=page.evaluate(js,{'name':n,'bytes':base64.b64encode(v).decode()}); expect=n not in ['broken.png','broken.mp3'];decode_ok=r['decoded']==expect
        accept=r['decoded'] and (r.get('w',0)<=1024 and r.get('h',0)<=1024 and r.get('alpha',255)>0) and (0<r.get('seconds',1)<=5 and r.get('peak',1)>.0001)
        expected_accept=n in ['valid.png','max-dimension.png','tone.wav','tone.mp3','tone.ogg'];results.append({'name':n,'actual':r,'expectedDecode':expect,'referenceAccept':accept,'expectedAccept':expected_accept,'pass':decode_ok and accept==expected_accept})
    perf=page.evaluate('''async()=>{let c=document.querySelector('canvas');c.width=240;c.height=480;let g=c.getContext('2d');let times=[],draw=[];let last;for(let i=0;i<181;i++)await new Promise(r=>requestAnimationFrame(t=>{let start=performance.now();for(let j=0;j<72;j++){g.fillStyle=['#e85c58','#48b875','#4f9ceb','#f6cc49','#a878d8'][j%5];g.beginPath();g.arc(20+j%6*40,20+Math.floor(j/6)*40,18,0,2*Math.PI);g.fill()}draw.push(performance.now()-start);if(last!==undefined)times.push(t-last);last=t;r()}));return {frameIntervalsMs:times,drawCallsMs:draw}}''')
    def pct(v,p):return sorted(v)[math.ceil(len(v)*p)-1]
    perf={'frames':len(perf['frameIntervalsMs']),'meanFps':1000/(sum(perf['frameIntervalsMs'])/len(perf['frameIntervalsMs'])),'frameP95ms':pct(perf['frameIntervalsMs'],.95),'drawP95ms':pct(perf['drawCallsMs'],.95),'scope':'headless synthetic 72 circles, not production graphics or physical input/audio'}
    result={'environment':{'browser':b.version,'platform':'Linux headless Chromium','viewport':[390,844]},'files':meta,'results':results,'performance':perf}
    b.close()
(out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,ensure_ascii=False))
