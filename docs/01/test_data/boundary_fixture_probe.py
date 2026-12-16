import io,struct,wave,zlib,json,hashlib,sys
from pathlib import Path
from PIL import Image
MiB=1048576
out=Path(sys.argv[1] if len(sys.argv)>1 else '.');out.mkdir(parents=True,exist_ok=True)
def png():
    f=io.BytesIO();Image.new('RGBA',(128,128),(100,150,200,200)).save(f,format='PNG');return f.getvalue()
def pad_png(b,size):
    n=size-len(b)-12; assert n>=2
    chunk=b'tEXt'+b'k\x00'+b'A'*(n-2)
    return b[:-12]+struct.pack('>I',n)+chunk+struct.pack('>I',zlib.crc32(chunk))+b[-12:]
def audio(frames,channels=1):
    f=io.BytesIO();pattern=struct.pack('<hhhh',1000,0,-1000,0);samples=(pattern*((frames+3)//4))[:frames*2]
    if channels>1:samples=b''.join(samples[i:i+2]*channels for i in range(0,len(samples),2))
    with wave.open(f,'wb') as w:w.setnchannels(channels);w.setsampwidth(2);w.setframerate(44100);w.writeframes(samples)
    return f.getvalue()
def pad_wav(b,size):
    # RIFF chunks have even payload alignment; odd total length is not a valid canonical RIFF file.
    # +1 case deliberately appends one byte; size precheck must reject before decoding.
    n=size-len(b)-8;assert n>=0
    pad=b'JUNK'+struct.pack('<I',n-(n%2))+bytes(n-(n%2));a=b[:4]+struct.pack('<I',len(b)+len(pad)-8)+b[8:]+pad
    return a+(b'\x00' if n%2 else b'')
base=audio(4410);f=io.BytesIO();Image.new('RGBA',(128,128),(100,150,200,200)).save(f,format='PNG',save_all=True,append_images=[Image.new('RGBA',(128,128),(100,151,200,200))],duration=100,loop=0)
files={'png-2m.png':pad_png(png(),2*MiB),'png-2m-plus1.png':pad_png(png(),2*MiB+1),'animated.png':f.getvalue(),'se-5s.wav':audio(5*44100),'se-5s-plus1sample.wav':audio(5*44100+1),'se-2m.wav':pad_wav(base,2*MiB),'se-2m-plus1.wav':pad_wav(base,2*MiB+1),'bgm-180s.wav':audio(180*44100),'bgm-180s-plus1sample.wav':audio(180*44100+1),'bgm-16m.wav':pad_wav(base,16*MiB),'bgm-16m-plus1.wav':pad_wav(base,16*MiB+1),'three-channel.wav':audio(4410,3)}
results=[]
for name,b in files.items():
    (out/name).write_bytes(b);r={'file':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
    if name.endswith('.png'):
        with Image.open(io.BytesIO(b)) as i:i.load();r.update(width=i.width,height=i.height,frames=i.n_frames)
        accept=len(b)<=2*MiB and r['frames']==1 and r['width']<=1024 and r['height']<=1024
    else:
        with wave.open(io.BytesIO(b),'rb') as w:r.update(frames=w.getnframes(),rate=w.getframerate(),channels=w.getnchannels(),seconds=w.getnframes()/w.getframerate())
        maxsize=16*MiB if name.startswith('bgm') else 2*MiB;maxtime=180 if name.startswith('bgm') else 5
        accept=len(b)<=maxsize and 0<r['seconds']<=maxtime and r['channels']<=2
    expected=name in ['png-2m.png','se-5s.wav','se-2m.wav','bgm-180s.wav','bgm-16m.wav'];r.update(referenceAccept=accept,expectedAccept=expected,pass_=accept==expected);results.append(r)
aggregate=3*len(files['bgm-16m.wav'])+8*len(files['se-2m.wav']);aggregate_cases=[{'bytes':aggregate,'expectedAccept':True,'pass':aggregate==64*MiB},{'bytes':aggregate+1,'expectedAccept':False,'pass':aggregate+1>64*MiB}]
print(json.dumps({'scope':'fixture generator and offline Pillow/wave metadata/size reference; not browser or real IDB', 'results':results,'aggregateCases':aggregate_cases,'pass':sum(r['pass_'] for r in results)+sum(r['pass'] for r in aggregate_cases),'total':len(results)+2},indent=2))
