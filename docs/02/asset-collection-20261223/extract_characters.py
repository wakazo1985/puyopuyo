#!/usr/bin/env python3
"""Export independent PNG candidates from the preserved source sheets.
Requires Python 3 + ImageMagick 7 (magick).  No scaling or image synthesis.
"""
import json, subprocess, pathlib, hashlib
ROOT=pathlib.Path(__file__).resolve().parent
EVENTS="base portrait idle select start chain hit danger win lose ability fusion".split()
def run(*args):
    return subprocess.check_output(["magick",*map(str,args)])
BOUNDS={"pom":([0,433,893,1448],[[0,263,540,801,1086],[0,257,544,817,1086],[0,267,522,800,1086]]),"val":([0,347,713,1076,1448],[[0,301,680,1086],[0,318,706,1086],[0,324,679,1086],[0,301,688,1086]]),"neu":([0,350,714,1072,1448],[[0,301,704,1086],[0,334,717,1086],[0,326,698,1086],[0,340,714,1086]])}
def split(source,cols,rows,labels,dest):
    w,h=map(int,run("identify","-format","%w %h",source).split())
    assert len(labels)==cols*rows
    out=[]
    for i,label in enumerate(labels):
        x,x2=(i%cols)*w//cols,(i%cols+1)*w//cols
        y,y2=(i//cols)*h//rows,(i//cols+1)*h//rows
        if source.stem in BOUNDS:
            ys,xs=BOUNDS[source.stem]; r,c=divmod(i,cols)
            x,x2=xs[r][c:c+2]; y,y2=ys[r:r+2]
        path=dest/(label+".png"); path.parent.mkdir(parents=True,exist_ok=True)
        run(source,"-crop",f"{x2-x}x{y2-y}+{x}+{y}","+repage",path)
        out.append({"id":label,"file":str(path.relative_to(ROOT)),"source":str(source.relative_to(ROOT)),"crop":[x,y,x2-x,y2-y],"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"status":"candidate; visual/boundary/resolution acceptance pending"})
    return out
def main():
    result=[]
    for c in ["rino","sera","pom","miha","val","neu"]:
        cols,rows=(4,3) if c=="pom" else (3,4)
        result.extend(split(ROOT/"characters"/"sheets"/(c+".png"),cols,rows,EVENTS,ROOT/"characters"/"parts"/c))
    for item in result: 
        item["id"]="char."+pathlib.Path(item["file"]).parent.name+"."+item["id"]
    (ROOT/"characters"/"parts-manifest.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(len(result),"candidate PNGs generated")
if __name__=="__main__": main()

