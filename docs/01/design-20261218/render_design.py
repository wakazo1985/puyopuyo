"""Offline document renderer only. Not game code; no runtime integration.
Generate layout drawings from the approved B-direction coordinate specification.
"""
from PIL import Image, ImageDraw, ImageFont, ImageColor
from pathlib import Path
import json, math
ROOT=Path(__file__).parent
D=json.loads((ROOT/'layouts.json').read_text())
COL=D['art']['palette']
F='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
F_B='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
F_S='/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
def font(n,bold=False,serif=False): return ImageFont.truetype(F_S if serif else F_B if bold else F,n,index=0)
def wrap(d,t,f,maxw):
    out=[];cur=''
    for ch in t:
        if ch=='\n':
            if cur:out.append(cur);cur=''
            continue
        if cur and d.textlength(cur+ch,font=f)>maxw:
            out.append(cur);cur=ch
        else:cur+=ch
    if cur:out.append(cur)
    return out
def fit(d,t,box,initial=24,minsize=16,bold=False,serif=False,color=None,align='center'):
    x,y,w,h=box
    for size in range(initial,minsize-1,-1):
        f=font(size,bold,serif); lines=wrap(d,t,f,w-20); lh=size+6
        if len(lines)*lh<=h-12:
            for i,line in enumerate(lines):
                X=x+10 if align=='left' else x+w/2
                d.text((X,y+(h-len(lines)*lh)/2+i*lh),line,font=f,fill=color or COL['ink'],anchor='lt' if align=='left' else 'mt')
            return True
    return False
def leaf(d,x,y,w,h,col):
    d.polygon([(x,y+h//2),(x+w//4,y),(x+w,y+h//2),(x+w//4,y+h)],fill=col)
    d.line((x,y+h//2,x+w,y+h//2),fill=COL['line'],width=1)
def background(d,kind):
    d.rectangle((0,0,1280,720),fill=COL['paper'])
    # original cut-paper hill layers; visual decorative research only, not final scenery.
    d.polygon([(0,540),(168,420),(370,535),(625,395),(920,535),(1280,400),(1280,720),(0,720)],fill='#DFD9BD')
    d.polygon([(0,605),(182,545),(402,610),(650,492),(940,606),(1280,535),(1280,720),(0,720)],fill='#C8D3B4')
    d.polygon([(0,650),(280,602),(558,656),(861,584),(1280,635),(1280,720),(0,720)],fill='#B6C4A4')
    for i in range(8):
        x=3+i*177
        leaf(d,x,28+(i%3)*12,48,24,'#D4C9AD')
        leaf(d,1260-i*174,610-(i%2)*15,42,22,'#91A77F')
def board(d,x,y,w,h,label):
    d.rounded_rectangle((x-2,y-2,x+w+2,y+h+2),radius=5,fill=COL['board'],outline=COL['boardEdge'],width=2)
    rows=13 if '6×13' in label else 12
    cell=w/6; ch=h/rows
    for j in range(1,6):
        xx=round(x+j*cell);d.line((xx,y,xx,y+h),fill=COL['grid'])
    for j in range(1,rows):
        yy=round(y+j*ch);d.line((x,yy,x+w,yy),fill=COL['grid'])
    colors=['#B75452','#78925A','#416F82','#C39D4C','#8F77A2']
    for j in range(6):
        for i in range(0 if '空盤面' in label else 2+(j%3)):
            cc=(j*2+i)%5; bx=x+j*cell+cell*.12;by=y+(rows-1-i)*ch+ch*.12
            d.rounded_rectangle((round(bx),round(by),round(bx+cell*.76),round(by+ch*.76)), radius=max(2,round(cell*.23)),fill=colors[cc],outline='#FFF9EA',width=1)
            d.text((bx+cell*.38,by+ch*.36),str(cc+1),font=font(max(14,round(cell*.35)),True),anchor='mm',fill=('#171417' if cc in (1,3,4) else '#FFFBF3'))
    if 'CPU' in label or 'P1' in label:
        d.text((x+w/2,y+8),label,font=font(16,True),fill='#FFFBF3',anchor='mt')
def portrait(d,x,y,w,h,label):
    # abstract cut-paper shape and caption, deliberately not final character artwork.
    d.rounded_rectangle((x,y,x+w,y+h),radius=12,fill='#E3DDCA',outline=COL['line'],width=2)
    cx=x+w/2;cy=y+h*.42;rr=min(w,h)*.16
    d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill='#B38A74',outline=COL['inkMuted'],width=2)
    d.polygon([(cx-rr,cy+rr*.75),(cx+rr,cy+rr*.75),(cx+rr*1.7,cy+rr*2.4),(cx-rr*1.7,cy+rr*2.4)],fill='#6B835A',outline=COL['inkMuted'])
    leaf(d,int(cx-rr*1.2),int(cy-rr*1.2),int(rr*1.5),int(rr*.55),'#A9B68C')
    return fit(d,label,(x+6,y+h*.76,w-12,h*.24),22,16,True)
def render(s):
    im=Image.new('RGB',(1280,720));d=ImageDraw.Draw(im)
    background(d,s['id']); fails=[]
    for r in s['reference']['regions']:
        x,y,w,h=(r[k] for k in ('x','y','w','h'));k=r['kind'];label=r['label'];box=(x,y,w,h)
        if r['id']=='frozen':
            d.rounded_rectangle((x,y,x+w,y+h),radius=12,fill='#ABA891',outline=COL['line'],width=2)
            d.text((x+16,y+14),'元画面（静止・遮光）',font=font(24,True),fill=COL['ink']);continue
        if k=='board':
            board(d,x,y,w,h,label);continue
        if k=='art':
            ok=portrait(d,x,y,w,h,label)
        else:
            bg=COL['sheet'] if k not in ('footer','button') else ('#E8EFDF' if k=='button' else '#E9E1D0')
            d.rounded_rectangle((x,y,x+w,y+h),radius=8 if k!='logo' else 18,fill=bg,outline=COL['line'],width=2)
            if k=='button':
                d.rounded_rectangle((x+3,y+3,x+w-3,y+h-3),radius=5,outline=COL['focus'],width=2)
            ok=fit(d,label,box,46 if k=='logo' else 30 if k=='heading' else 20 if k in ('button','footer') else 24,16,k in ('heading','button','logo'),k=='logo',align='left' if k=='panel' else 'center')
        if not ok:fails.append(r['id'])
    im.save(ROOT/'frames'/f"{s['id']}.png",optimize=True)
    return fails
fails={s['id']:render(s) for s in D['screens']}
assert not any(fails.values()),fails
for pidx in range(5):
    sheet=Image.new('RGB',(2560,2160),COL['paper'])
    for i,s in enumerate(D['screens'][pidx*6:pidx*6+6]):
        sheet.paste(Image.open(ROOT/'frames'/f"{s['id']}.png"),((i%2)*1280,(i//2)*720))
    sheet.save(ROOT/f'B-wireframes-{pidx+1}.png',optimize=True)
print('30 frames, 5 sheets, label fit:',fails)
