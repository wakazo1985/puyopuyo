#!/usr/bin/env python3
# Extract the original sheet pixels without artistic edits; pack masks by compositing the
# source connector behind the central stone.  ImageMagick 7 required.
import pathlib, subprocess, hashlib, json
P=pathlib.Path(__file__).resolve().parent
def cmd(*args):
    return subprocess.check_output(["magick",*map(str,args)])
def cut(source,out,box):
    out.parent.mkdir(parents=True,exist_ok=True)
    x,y,w,h=box; cmd(source,"-crop",f"{w}x{h}+{x}+{y}","+repage",out)
def info(id,path,source,box=None):
    return {"id":id,"file":str(path.relative_to(P)),"source":str(source.relative_to(P)),"crop":box,"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"status":"candidate; game integration not tested"}
def alpha_box(source):
    return cmd(source,"-alpha","extract","-threshold","50%","-format","%@","info:").decode().strip()
def main():
    entries=[]
    for sheet,ids in [("a","common rino sera pom"),("b","miha val neu title")]:
        src=P/"backgrounds"/"sheets"/(sheet+".png")
        w,h=map(int,cmd("identify","-format","%w %h",src).split())
        for i,id in enumerate(ids.split()):
            x,x2=i%2*w//2,(i%2+1)*w//2; y,y2=i//2*h//2,(i//2+1)*h//2
            out=P/"backgrounds"/"parts"/(id+".png"); box=[x,y,x2-x,y2-y]; cut(src,out,box)
            entries.append(info("bg.screen.title" if id=="title" else "bg.stage."+id,out,src,box))
    src=P/"pieces"/"sheet.png"
    ys=[0,364,659,970,1254]
    xs=[[0,256,501,748,995,1254],[0,251,498,744,992,1254],[0,253,499,747,994,1254],[0,255,502,751,997,1254]]
    for row,suffix in enumerate(["",".core.2",".core.3",".connector"]):
        for i in range(5):
            id="puyo.color."+str(i+1)+suffix; out=P/"pieces"/"parts"/(id+".png")
            x,x2=xs[row][i:i+2]; y,y2=ys[row:row+2]; box=[x,y,x2-x,y2-y]; cut(src,out,box)
            entries.append(info(id,out,src,box))
    # 128px tile atlas; 1 up / 2 right / 4 down / 8 left. All mask pixels are
    # generated from real collected stone + connector images, no new artwork.
    for color in range(1,6):
        id="puyo.color."+str(color); parts=P/"pieces"/"parts"
        base=parts/(id+".png"); connector=parts/(id+".connector.png")
        for mask in range(16):
            out=P/"pieces"/"masks"/(id+".mask."+str(mask)+".png"); out.parent.mkdir(parents=True,exist_ok=True)
            args=["-size","128x128","xc:none"]
            # Center connector on each active edge. Each half is composited before stone.
            for bit,rot,g in [(1,90,"+35-64"),(2,0,"+64+35"),(4,90,"+35+64"),(8,0,"-64+35")]:
                if mask & bit:
                    args += ["(",connector,"-crop",alpha_box(connector),"+repage","-resize","128x58!","-rotate",str(rot),"+repage",")","-gravity","NorthWest","-geometry",g,"-composite"]
            args += ["(",base,"-crop",alpha_box(base),"+repage","-resize","112x112",")","-gravity","center","-geometry","+0+0","-composite",out]
            cmd(*args)
            entries.append(info(id+".mask."+str(mask),out,src))
    ui=P/"ui"/"sheet.png"
    names=["button.selected","button.green","button.purple","button.pink","board.player","board.cpu","next.panel","score.panel","attack.panel","ability.icon","character.card","settings.icon"]
    ys=[0,260,728,1086]; xs=[[0,384,726,1080,1448],[0,365,728,1045,1448],[0,369,725,1082,1448]]
    for i,name in enumerate(names):
        r,c=divmod(i,4); x,x2=xs[r][c:c+2]; y,y2=ys[r:r+2]; box=[x,y,x2-x,y2-y]; out=P/"ui"/"parts"/(name+".png")
        if c==2 and r==1: box[3]=705-y
        if c==2 and r==2: box[1]=705; box[3]=1086-705
        cut(ui,out,box); entries.append(info("ui."+name,out,ui,box))
    entries.append(info("ui.title.logo",P/"ui"/"logo.png",P/"ui"/"logo.png"))
    (P/"visual-parts-manifest.json").write_text(json.dumps(entries,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(len(entries),"candidate PNGs extracted/composited")
if __name__=="__main__": main()

