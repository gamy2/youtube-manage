"""Plan timed emphasis in delivered-frame coordinates. Reuse verified silent picture parts."""
import hashlib
import json
import math
from pathlib import Path
import re
import shutil

def require(ok,msg):
    if not ok:
        raise ValueError(msg)

def camera(s,definitions,local,first,rate):
    name=s.get("camera")
    if name is None:
        return local(s["src"]),s.get("in",0)
    require(s["kind"]=="video" and name in definitions,"Unknown camera or invalid camera kind")
    definition=definitions[name]
    path=local(definition["src"])
    if "src" in s:
        require(local(s["src"])==path, "Shot and camera refer to different sources")
    offset=definition["offset"]
    require(type(offset) in (float,int) and math.isfinite(offset),"Invalid camera offset")
    pos=float(first/rate)+offset
    require(pos>=0,f"Camera {name} has no picture yet. Cover with an insert.")
    if "in" in s:
        require(abs(s["in"]-pos)<=1/float(rate), f"Conflicting in point for camera {name}")
    return path,pos

def focus_list(effects,first,stop,rate,w,h):
    result=[]
    for e in effects:
        require(set(e)<={"start","end","rect","style","color"},"Unknown focus field")
        require(all(type(t) in (int,float) and math.isfinite(t) and t>=0 for t in (e["start"],e["end"])),"Invalid focus times")
        a,b=[round(e[k]*rate) for k in ("start","end")]
        require(first<=a<b<=stop,"Focus times must be absolute and within this shot")
        x,y,dx,dy=e["rect"]
        require(all(type(t) in (int,float) and 0<=t<=1 for t in (x,y,dx,dy)) and
                x+dx<=1.00000001 and y+dy<=1.00000001,"Focus rectangle outside normalized canvas")
        x0,y0,x1,y1=round(x*w),round(y*h),round((x+dx)*w),round((y+dy)*h)
        require(min(x1-x0,y1-y0)>=4,"Focus region too small")
        style=e.get("style","box")
        color=e.get("color","#FFC85A")
        require(style in ("box","spot","underline") and re.fullmatch("#[0-9A-Fa-f]{6}",color),"Invalid focus style or color")
        result.append((a-first,b-first,x0,y0,x1,y1,style,"0x"+color[1:]))
    return result

def focus_filters(effects,w,h):
    output=[]
    for a,b,x,y,r,d,style,ink in effects:
        def box(left,top,width,height,color,thickness):
            if width>0 and height>0:
                output.append(f",drawbox=x={left}:y={top}:w={width}:h={height}:c={color}:t={thickness}:enable='gte(n,{a})*lt(n,{b})'")
        if style=="spot":
            for geo in ((0,0,w,y),(0,d,w,h-d),(0,y,x,d-y),(r,y,w-r,d-y)):
                box(*geo,"black@0.56","fill")
        thick=max(1,min(round(h*.005),(r-x)//3,(d-y)//3))
        if style=="underline":
            box(x,d-thick,r-x,thick,ink,"fill")
        else:
            box(x,y,r-x,d-y,ink,thick)
    return "".join(output)

def presenter(spec,cameras,local,first,rate,w,h,effects):
    if spec is None:
        return None
    require(set(spec)=={"camera","rect"} and spec["camera"] in cameras,"Use a named camera and normalized rect in pip")
    src,pos=camera({"kind":"video","camera":spec["camera"]},cameras,local,first,rate)
    x,y,dx,dy=spec["rect"]
    require(all(type(v) in (float,int) and 0<=v<=1 for v in (x,y,dx,dy)) and
            x+dx<=1.00000001 and y+dy<=1.00000001,"PiP must fit on canvas")
    l,t,r,b=(2*round(value/2) for value in (x*w,y*h,(x+dx)*w,(y+dy)*h))
    require(min(r-l,b-t)>=32,"PiP too small")
    for _,_,fx,fy,fr,fb,*_ in effects:
        require(r<=fx or b<=fy or l>=fr or t>=fb,"Presenter overlaps a focus cue. Move it or split the shot.")
    return (src,pos,l,t,r-l,b-t,spec["camera"])

def digest(path):
    sig=hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""):
            sig.update(block)
    return sig.hexdigest()

class Parts:
    def __init__(self,previous,version):
        self.known={}
        self.records=[]
        self.input_hash={}
        self.recipe=[version,digest(Path(__file__)),digest(Path(__file__).with_name("film.py"))]
        if previous:
            for row in json.loads((previous/"picture.json").read_text(encoding="utf-8-sig"))["shots"]:
                require(re.fullmatch(r"p\d{5,}\.mp4",row["part"]),"Invalid previous part name")
                self.known[row["key"]]=(previous/"parts"/row["part"],row["sha256"])
    def fingerprint(self,path):
        if path is None:
            return None
        if path not in self.input_hash:
            self.input_hash[path]=digest(path)
        return self.input_hash[path]
    def build(self,render,row,rate,w,h,path):
        a,b,src,kind,pos,fit,motion,layer,effects,cam,anchor,pip=row
        recipe=[self.recipe,str(rate),w,h,b-a,self.fingerprint(src),kind,f"{pos:.9f}",fit,motion,
                self.fingerprint(layer),effects,anchor, [self.fingerprint(pip[0]),*pip[1:]] if pip else None]
        key=hashlib.sha256(json.dumps(recipe,separators=(",",":")).encode()).hexdigest()
        match=self.known.get(key)
        reused=False
        if match and match[0].is_file() and digest(match[0])==match[1]:
            shutil.copyfile(match[0],path)
            reused=True
        else:
            render(row,rate,w,h,path)
        sig=digest(path)
        self.known[key]=(path,sig)
        self.records.append(dict(key=key,sha256=sig,part=path.name,start_frame=a,end_exclusive=b,
            source_in=pos,source=src.name,camera=cam,reused=reused,
            pip=dict(camera=pip[-1],source_in=pip[1],rect_px=pip[2:6]) if pip else None))
