"""Local, deterministic accent synthesis, alignment and voice-keyed mixing for film.py."""
from array import array
import math
import random
import re
import sys
import wave
from pathlib import Path

SR = 48000
DURATION = {"click":.065, "reveal":.43, "swish":.39, "tap":.14}

def require(ok,msg):
    if not ok:
        raise ValueError(msg)

def validate(cues,length,folder):
    result=[]
    require(isinstance(cues,list),"sfx must be a list")
    for i,orig in enumerate(cues,1):
        cue=dict(orig)
        require(not set(cue)-{"at","type","peak_db","src","credit","attack","in","duration","purpose"},f"Unknown sfx field at cue {i}")
        for key in ("at","peak_db","attack","in","duration"):
            if key in cue:
                n=cue[key]
                require(type(n) in (int,float) and math.isfinite(n),f"Invalid {key} at cue {i}")
        require(0<=cue["at"]<length and -60<=cue.get("peak_db",-20)<=-3, f"Check cue time and peak_db at cue {i}")
        if cue["type"]=="file":
            src=(folder/cue["src"]).resolve()
            require(src.is_file() and cue.get("credit","").strip(),f"Supply an existing cleared file and credit at cue {i}")
            require(cue.get("in",0)>=0 and .01<=cue["duration"]<=12, "Use a short, bounded sound excerpt (0.01–12s)")
            cue["src"]=str(src)
        else:
            require(cue["type"] in DURATION and not {"src","in","duration"} & set(cue),f"Invalid synth at cue {i}")
        require(0<=cue.get("attack",0)<cue.get("duration",DURATION.get(cue["type"],0)),f"Invalid attack at cue {i}")
        result.append(cue)
    return sorted(result,key=lambda row:row["at"])

def synth(name):
    rng=random.Random(1843)
    samples=array("f")
    low=wide=0.
    duration=DURATION[name]
    for n in range(round(duration*SR)):
        t=n/SR
        noise=rng.uniform(-1,1)
        low+=.045*(noise-low)
        wide+=.31*(noise-wide)
        def tone(freq):
            return math.sin(math.tau*freq*t)
        if name=="swish":
            v=(wide-low)*math.sin(math.pi*t/duration)**3
        elif name=="click":
            v=(.5*noise+.65*tone(1370)+.22*tone(2410))*math.exp(-102*t)
        elif name=="tap":
            v=(tone(430-320*t)+.31*tone(843)+.15*wide)*math.exp(-39*t)
        else:
            v=(tone(587.33)+.49*tone(880)+.13*tone(1174.66))*math.exp(-10*t)*(1-math.exp(-125*t))
        samples.append(v)
    return samples

def cue_audio(cue,out,index,ff):
    if cue["type"]!="file":
        return synth(cue["type"])
    path=out/f"source-{index:04d}.f32"
    ff("-ss",cue.get("in",0),"-i",cue["src"],"-map","0:a:0","-t",cue["duration"],
        "-ac",1,"-ar",SR,"-f","f32le",path)
    data=array("f",path.read_bytes())
    if sys.byteorder!="little":
        data.byteswap()
    require(len(data)>=round(cue["duration"]*SR)-2,"External SFX is shorter than its selected range")
    return data

def align(data,cue,total):
    # A rolling 5 ms energy maximum is a starting point for listening.
    require(data and all(map(math.isfinite,data)),"Empty or nonfinite SFX")
    for k in range(min(len(data)//2,480)):
        data[k]*=min(1,k/48)
        data[-1-k]*=k/480
    peak=max(map(abs,data))
    require(peak>1e-7,"Silent SFX excerpt")
    energy=best=0.
    attack=0
    for j,v in enumerate(data):
        energy+=v*v
        if j>=240:
            energy-=data[j-240]**2
        if energy>best:
            best=energy
            attack=max(0,j-120)
    if "attack" in cue:
        attack=round(cue["attack"]*SR)
    require(attack<len(data),"Attack beyond excerpt")
    target=min(total-1,round(cue["at"]*SR))
    start=target-attack
    head=max(0,-start)
    tail=max(0,start+len(data)-total)
    stop=len(data)-tail
    require(stop-head>=48,"Effect too short at boundary. Move it or omit it")
    gain=10**(cue.get("peak_db",-20)/20)/peak
    trimmed=data[head:stop]
    for j,v in enumerate(trimmed):
        fade=min(1,j/36 if head else 1,(len(trimmed)-1-j)/160 if tail else 1)
        trimmed[j]=v*gain*fade
    delivered=round(max(map(abs,trimmed))*32767)
    require(delivered>0,"SFX fell silent at the boundary. Verify attack and trim.")
    return max(0,start),trimmed,dict(type=cue["type"],at=cue["at"],attack_samples=attack,actual_peak_dbfs=round(20*math.log10(delivered/32767),3),
        clip_head=head,clip_tail=tail,start_sample=max(0,start),end_sample=max(0,start)+len(trimmed),
        credit=cue.get("credit","Gemy local synthesis"),peak_db=cue.get("peak_db",-20))

def stem(cues,total,out,ff):
    path=out/"sfx.wav"
    notes=[]
    pending=[]
    pos=0
    # Only buffer effects within a short lookahead, even on long episodes.
    with wave.open(str(path),"wb") as wav:
        wav.setparams((1,2,SR,total,"NONE","not compressed"))
        for start in range(0,total,SR):
            stop=min(start+SR,total)
            while pos<len(cues) and cues[pos]["at"]<=stop/SR+12:
                cue=cues[pos]
                origin,values,note=align(cue_audio(cue,out,pos,ff),cue,total)
                notes.append(note)
                pending.append((origin,values))
                pos+=1
            if not pending:
                wav.writeframesraw(bytes(2*(stop-start)))
                continue
            chunk=[0.]*(stop-start)
            for origin,values in pending:
                for n in range(max(start,origin),min(stop,origin+len(values))):
                    chunk[n-start]+=values[n-origin]
            require(max(map(abs,chunk))<1,f"Overlapping accents clip near {start/SR}s. Lower peak_db")
            pcm=array("h",(round(v*32767) for v in chunk))
            if sys.byteorder!="little":
                pcm.byteswap()
            wav.writeframesraw(pcm.tobytes())
            pending=[(a,v) for a,v in pending if a+len(v)>stop]
    return path,notes

def true_peak(log):
    hits=re.findall(r"True peak:\s*Peak:\s*([+\-\d.]+)\s*dB(?:FS|TP)",log)
    return float(hits[-1]) if hits else None

def mix(voice,mono,cues,length,out,ff,save):
    total=round(length*SR)
    stem_path,notes=stem(cues,total,out,ff)
    stereo="pan=stereo|c0=c0|c1=c0" if mono else "aformat=channel_layouts=stereo"
    blocks=f"apad=whole_len={total+4096},atrim=end_sample={total+4096},asetnsamples=n=1024:p=1,asetpts=N/SR/TB"
    graph=(f"[0:a:0]aresample=48000,{stereo},{blocks},asplit=2[dry][key];"
           f"[1:a:0]pan=stereo|c0=c0|c1=c0,{blocks}[fx];"
           "[fx][key]sidechaincompress=threshold=0.04:ratio=3:attack=5:release=180:makeup=1[quiet];"
           "[dry][quiet]amix=inputs=2:duration=first:normalize=0,atrim=end_sample="+str(total))
    args=("-i",voice,"-i",stem_path,"-filter_complex")
    meter=",apad=pad_len=64,ebur128=peak=true:framelog=verbose"
    _,log=ff(*args,graph+meter+"[mix]","-map","[mix]","-f","null","-")
    peak=true_peak(log)
    require(peak is not None,"No true peak reading. Inspect ebur128 support")
    gain=min(0,-2-peak)
    path=out/"mix.wav"
    ff(*args,graph+f",volume={gain:.3f}dB[mix]","-map","[mix]","-c:a","pcm_s24le","-ar",SR,path)
    save(out/"sound.json",dict(samples=total,rate=SR,pre_trim_peak_dbtp=peak,
        master_gain_db=gain,events=notes))
    return path
