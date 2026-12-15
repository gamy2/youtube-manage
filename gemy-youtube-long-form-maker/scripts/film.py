"""Build Gemy's local long-form edit from one audio master and a JSON shot list. Python 3.10+."""
import argparse
import json
import math
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
from fractions import Fraction
sys.dont_write_bytecode = True
import sound
import picture
import screening

def need(ok, message):
    if not ok:
        raise ValueError(message)

def find_ffmpeg():
    name = os.environ.get("GEMY_FFMPEG") or shutil.which("ffmpeg")
    if not name:
        known = Path.home() / "Documents/Codex/2026-12-03/new-chat/work/ffmpeg.exe"
        if known.is_file():
            name = str(known)
    need(name, "Set GEMY_FFMPEG to a local ffmpeg executable")
    return name

def ff(*args):
    cmd = [find_ffmpeg(), "-nostdin", "-n", "-hide_banner", "-nostats", "-xerror", *map(str,args)]
    r = subprocess.run(cmd, capture_output=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise ValueError(r.stderr[-2000:])
    return r.stdout, r.stderr

def save(path, obj):
    with path.open("x", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2, allow_nan=False)

def measure(path):
    out, log = ff("-i", path, "-map", "0:a:0", "-af", "asetpts=N/SR/TB", "-ar", 48000,
                "-progress", "pipe:1", "-f", "null", "-")
    times = re.findall(r"out_time_us=(\d+)",out)
    need(times and int(times[-1]) > 0, "No decodable master audio")
    return int(times[-1])/1000000, log.split("Stream mapping:")[0]

def source_rate(path,header):
    if not any("Video: " in l and "attached pic" not in l for l in header.splitlines()):
        return 30
    try:
        _,log = ff("-i",path,"-map","0:V:0","-vf","showinfo","-frames:v",1,"-f","null","-")
        m = re.search(r"config in time_base: .*?frame_rate: (\d+/\d+)",log)
        if m and 1 <= (rate:=Fraction(m[1])) <= 120:
            return str(rate) if rate.denominator!=1 else int(rate)
    except (ValueError,ZeroDivisionError):
        pass
    print("Check camera fps manually. Using provisional 30 fps.", file=sys.stderr)
    return 30

def number(n):
    need(type(n) in (int,float) and math.isfinite(n) and n >= 0, f"Invalid time {n}")
    return n

def subtitle_time(ms):
    sec, milli = divmod(ms,1000)
    return f"{sec//3600:02}:{sec//60%60:02}:{sec%60:02},{milli:03}"

def sidecars(p, length):
    cues, end = [], 0
    for i, (a,b,line) in enumerate(p.get("captions",[]),1):
        start, stop = round(number(a)*1000),round(number(b)*1000)
        line = line.strip()
        need(end <= start < stop <= round(length*1000) and line and not re.search(r"\n\s*\n|\r|-->",line),
             f"Check caption {i} order, bounds or text")
        cues.append(f"{i}\n{subtitle_time(start)} --> {subtitle_time(stop)}\n{line}\n\n")
        end = stop
    ch = p.get("chapters",[])
    need(not ch or (len(ch)>=3 and ch[0][0]==0), "Use 3+ chapters from 00:00 or omit chapters")
    lines, last = [], -10
    for t,title in ch:
        need(type(t) is int and t-last>=10 and length-t>=10 and title.strip() and len(title.splitlines())==1,
             f"Check whole seconds, title and 10s minimum including final chapter at {t}")
        stamp = f"{t//60%60:02}:{t%60:02}"
        lines.append((f"{t//3600}:" if t>=3600 else "") + stamp+" "+title.strip()+"\n")
        last = t
    return {"captions.srt":"".join(cues),"chapters.txt":"".join(lines)}

def load_edit(plan):
    p = json.loads(plan.read_text(encoding="utf-8-sig"))
    def local(key):
        need(isinstance(key,str) and key.strip(), "Supply a local filename")
        path = (plan.parent / key).resolve()
        need(path.is_file(),f"Missing {path}")
        return path
    voice = local(p["master"])
    length = number(p["seconds"])
    measured,header = measure(voice)
    mono = ", mono," in next((l for l in header.splitlines() if "Audio: " in l),"")
    need(length>0 and abs(measured-length)<=.002, "Master length differs from plan. Recheck master and recut.")
    rate = Fraction(str(p.get("fps",30)))
    need(1 <= rate <= 120, "Invalid fps")
    need(rate.numerator<=2147483647 and rate.denominator<=2147483647, "Supply the exact camera fps fraction, e.g. 30000/1001")
    w,h = p.get("size",[1920,1080])
    need(all(type(v) is int and v>=16 and v%2==0 for v in (w,h)), "Use even pixel dimensions")
    texts = sidecars(p,length)
    shots = p["shots"]
    need(shots and shots[0]["start"]==0, "Picture must start at zero")
    marks = [round(number(s["start"])*rate) for s in shots]+[round(length*rate)]
    rows = []
    for i,s in enumerate(shots):
        first, stop = marks[i:i+2]
        kind = s["kind"]
        need(first<stop and kind in ("image","video"), f"Bad shot {i+1} start or kind")
        need(s.get("fit","contain") in ("contain","cover"),f"Bad fit {i+1}")
        motion = s.get("motion","hold")
        need(motion=="hold" or (kind=="image" and motion in ("push","pull")),f"Bad motion {i+1}")
        src,offset = picture.camera(s,p.get("cameras",{}),local,first,rate)
        number(offset)
        need(kind=="video" or offset==0, "Only clips accept source in points")
        layer = local(s["overlay"]) if s.get("overlay") else None
        effects=picture.focus_list(s.get("focus",[]),first,stop,rate,w,h)
        anchor=s.get("anchor",[.5,.5])
        need(len(anchor)==2 and all(number(x)<=1 for x in anchor) and
             ("anchor" not in s or motion!="hold"), "Use a normalized anchor on push or pull")
        pip=picture.presenter(s.get("pip"),p.get("cameras",{}),local,first,rate,w,h,effects)
        rows.append((first,stop,src,kind,offset,s.get("fit","contain"),motion,layer,effects,s.get("camera"),anchor,pip))
    cues=sound.validate(p.get("sfx",[]),length,plan.parent)
    return voice,length,rate,w,h,rows,texts,mono,cues,[ch[0] for ch in p.get("chapters",[])]

def part(row, rate, w, h, path):
    start,stop,src,kind,offset,fit,motion,layer,effects,_,anchor,pip = row
    count = stop-start
    inputs = ["-ss", f"{offset:.9f}"] if kind=="video" else ["-framerate",rate]
    if kind=="image" and motion=="hold":
        inputs += ["-loop",1]
    inputs += ["-i",src]
    if layer:
        inputs += ["-i",layer]
    if pip:
        cam,campos,x,y,pw,ph,_=pip
        inputs+=["-ss",f"{campos:.9f}","-i",cam]
    scale = 2 if motion!="hold" else 1
    W,H = w*scale,h*scale
    fitfilter = (f"scale={W}:{H}:force_original_aspect_ratio=decrease:force_divisible_by=2:reset_sar=1,"
                 f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=0x22241E" if fit=="contain" else
                 f"scale={W}:{H}:force_original_aspect_ratio=increase:force_divisible_by=2:reset_sar=1,crop={W}:{H}")
    chain = "[0:v:0]setpts=PTS-STARTPTS,"
    if kind=="video":
        chain += f"fps={rate},"
    chain += fitfilter + ",setsar=1"
    if motion!="hold":
        z = ("1+0.08" if motion=="push" else "1.08-0.08")+f"*on/{max(1,count-1)}"
        chain += f",zoompan=z='{z}':x='(iw-iw/zoom)*{anchor[0]:.8f}':y='(ih-ih/zoom)*{anchor[1]:.8f}':d={count}:s={w}x{h}:fps={rate}"
    chain += picture.focus_filters(effects,w,h)
    if pip:
        chain += (f"[canvas];[{2 if layer else 1}:v:0]setpts=PTS-STARTPTS,fps={rate},"
                  f"scale={pw}:{ph}:force_original_aspect_ratio=decrease:force_divisible_by=2:reset_sar=1,"
                  f"pad={pw}:{ph}:(ow-iw)/2:(oh-ih)/2:color=0x22241E,setsar=1,"
                  f"drawbox=x=0:y=0:w=iw:h=ih:c=0xFFC85A:t={max(1,round(h/480))}[host];"
                  f"[canvas][host]overlay=x={x}:y={y}:shortest=1:repeatlast=0:eof_action=endall")
    if layer:
        chain += f"[base];[1:v:0]scale={w}:{h},format=rgba[art];[base][art]overlay=0:0:repeatlast=1"
    chain += ",format=yuv420p[v]"
    progress,_ = ff(*inputs,"-filter_complex",chain,"-map","[v]","-an","-frames:v",count,
                    "-fps_mode","passthrough","-c:v","libx264","-preset","veryfast","-crf",17,
                    "-bf",0,"-video_track_timescale",rate.numerator*min(1000,2147483647//rate.numerator),
                    "-progress","pipe:1",path)
    frames = re.findall(r"frame=\s*(\d+)",progress)
    need(frames and int(frames[-1])==count, f"Short input at frame {start}. Need {count} frames. Check {src}" + (f" and presenter {pip[0]}" if pip else ""))

def dry_check(voice,mono,ff):
    filters="aresample=48000,asetpts=N/SR/TB,"+("pan=stereo|c0=c0|c1=c0" if mono else "aformat=channel_layouts=stereo")
    _,log=ff("-i",voice,"-map","0:a:0","-af",filters+",apad=pad_len=64,ebur128=peak=true:framelog=verbose","-f","null","-")
    peak=sound.true_peak(log)
    need(peak is not None and peak>-90,"Silent or unmeasurable voice master. Inspect the selected track before adding effects.")
    return filters,peak

def render(edit,out,reuse):
    voice,length,rate,w,h,rows,_,mono,cues,_ = edit
    mix,peak=dry_check(voice,mono,ff)
    gain=0
    if cues:
        voice=sound.mix(voice,mono,cues,length,out,ff,save)
        mix="asetpts=N/SR/TB"
    elif peak>-1:
        gain=-2-peak
        mix+=f",volume={gain:.3f}dB"
    save(out/"master.json",dict(dry_peak_dbtp=peak,dry_gain_db=gain,with_effects=bool(cues)))
    cache=picture.Parts(reuse,ff("-version")[0])
    parts = out/"parts"
    parts.mkdir()
    files = []
    for i,row in enumerate(rows,1):
        name = f"p{i:05d}.mp4"
        print(f"Shot {i}/{len(rows)}",flush=True)
        cache.build(part,row,rate,w,h,parts/name)
        us = round(row[1]*1000000/rate)-round(row[0]*1000000/rate)
        files.append(f"file '{name}'\nduration {us/1e6:.6f}\n")
    save(out/"picture.json",dict(fps=str(rate),shots=cache.records,reused=sum(x["reused"] for x in cache.records)))
    manifest = parts/"shots.ffconcat"
    manifest.write_text("ffconcat version 1.0\n"+"".join(files),encoding="ascii")
    ff("-f","concat","-safe",1,"-i",manifest,"-i",voice,"-map","0:v:0","-map","1:a:0",
       "-c:v","copy","-af",mix,"-ar",48000,"-ac",2,"-c:a","aac","-b:a","384k",
       "-movflags","+faststart",out/"film.mp4")

def faststart(path):
    size = path.stat().st_size
    with path.open("rb") as f:
        while f.tell()+8<=size:
            pos = f.tell()
            n,tag = struct.unpack(">I4s",f.read(8))
            if n==1:
                n, = struct.unpack(">Q",f.read(8))
            if n<f.tell()-pos or pos+n>size:
                return False
            if tag in (b"moov",b"mdat"):
                return tag==b"moov"
            f.seek(pos+n)
    return False

def review(edit,video,out,extra):
    _,length,rate,w,h,rows,_,_,cues,chapters = edit
    need(all(0<=t<length for t in extra),"Review time out of range")
    progress,log = ff("-i",video,"-map","0:v:0","-map","0:a:0","-vf","blackdetect=d=0.5:pix_th=0.07",
                      "-af","silencedetect=n=-50dB:d=2,apad=pad_len=64,ebur128=peak=true:framelog=verbose,volumedetect",
                      "-fps_mode","passthrough","-progress","pipe:1","-f","null","-")
    hdr = log.split("Stream mapping:")[0]
    vs = [line.strip() for line in hdr.splitlines() if "Video: " in line]
    audio = [line.strip() for line in hdr.splitlines() if "Audio: " in line]
    frames = int(re.findall(r"frame=\s*(\d+)",progress)[-1])
    actual,_ = measure(video)
    peaks = re.findall(r"max_volume:\s*([-\d.]+) dB",log)
    fps = re.search(r"([\d.]+) fps",vs[0])
    # Inspect picture packet timing independently of the audio tail.
    clock,_ = ff("-i",video,"-map","0:v:0","-c:v","copy","-progress","pipe:1","-f","null","-")
    last = int(re.findall(r"out_time_us=(-?\d+)",clock)[-1])/1e6
    checks = dict(faststart=faststart(video), video=len(vs)==1 and "Video: h264" in vs[0] and
                  "yuv420p" in vs[0] and f"{w}x{h}" in vs[0],
                  audio=len(audio)==1 and "Audio: aac" in audio[0] and "48000 Hz" in audio[0],
                  fps=bool(fps and abs(float(fps[1])-float(rate))<.011),
                  frame_count=abs(frames-round(length*rate))<=1,
                  video_end=abs(last-length)<4.1/float(rate),
                  audio_duration=abs(actual-length)<.05, signal=bool(peaks and float(peaks[-1])>-90))
    truepeak=sound.true_peak(log)
    checks["true_peak"]=truepeak is not None and truepeak<0
    times = {0,min(30,length/4 if length<30 else 30),length/2,max(0,length-1),*extra,*chapters}
    stride = max(1,math.ceil(len(rows)/10))
    times.update(float(row[0]/rate) for row in rows[::stride])
    indices={min(frames-1,round(t*rate)) for t in times}|{frames-1}
    for row in rows:
        if row[9] or row[11]:
            indices.update((row[0]-1,row[0],row[1]-1,row[1]))
        if row[11]:
            indices.add((row[0]+row[1])//2)
        for a,b,*_ in row[8]:
            indices.update(row[0]+n for n in (a-1,a,(a+b)//2,b-1,b))
    samples = {}
    for i,n in enumerate(sorted(k for k in indices if 0<=k<frames)):
        t = float(n/rate)
        path = out/f"at-{i:03d}.jpg"
        ff("-ss",f"{max(0,t-.1/float(rate)):.6f}","-i",video,"-frames:v",1,"-vf","scale=640:-2","-q:v",2,"-update",1,path)
        samples[path.name]=round(t,6)
    checks["samples"]=all((out/n).is_file() for n in samples)
    notes = [l.strip() for l in log.splitlines() if re.search(r"black_start:|silence_(start|end):|\bI:\s+.*LUFS|Peak:\s|(?:max|mean)_volume:",l)]
    if truepeak is not None and truepeak>-1:
        notes.append("Inspect true peak above -1 dBTP. Leave more headroom and verify the encoded mix.")
    save(out/"review.json",dict(checks=checks,streams=vs+audio,frames=frames,master_seconds=length,true_peak_dbtp=truepeak,
         decoded_audio_seconds=actual,video_last_packet_seconds=last,inspect=notes,seek_seconds=samples))
    print(json.dumps(checks))
    need(all(checks.values()),"Review failed. See review.json")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action",required=True)
    init = sub.add_parser("init")
    init.add_argument("master",type=Path)
    init.add_argument("plan",type=Path)
    for name in ("check","sidecars","render","review","mix"):
        mode = sub.add_parser(name)
        mode.add_argument("plan",type=Path)
        if name=="review":
            mode.add_argument("video",type=Path)
        if name=="render":
            mode.add_argument("--reuse",type=Path,help="Previous verified render directory with picture.json and parts")
        if name!="check":
            mode.add_argument("out",type=Path)
        if name in ("review","render"):
            mode.add_argument("--at",type=float,nargs="+",default=[])
    a = parser.parse_args()
    if a.action=="init":
        src = a.master.resolve(strict=True)
        duration,header = measure(src)
        fps = source_rate(src,header)
        a.plan.parent.mkdir(exist_ok=True,parents=True)
        save(a.plan,dict(master=str(src),seconds=duration,fps=fps,size=[1920,1080],shots=[],captions=[],chapters=[]))
        print(f"{duration} seconds, {fps} fps")
        return
    edit = load_edit(a.plan)
    if a.action=="check":
        print(f"{edit[1]} seconds, {len(edit[5])} shots, {edit[2]} fps")
        return
    need(all(0<=t<edit[1] for t in getattr(a,"at",[])),"Review time out of range")
    a.out.mkdir(parents=True)
    if a.action=="mix":
        need(edit[8],"No sfx requested in the plan")
        dry_check(edit[0],edit[7],ff)
        sound.mix(edit[0],edit[7],edit[8],edit[1],a.out,ff,save)
        return
    if a.action!="review":
        for name,body in edit[6].items():
            if body:
                (a.out/name).write_text(body,encoding="utf-8")
        screening.make(json.loads(a.plan.read_text(encoding="utf-8-sig")),a.out,save,a.action=="render")
        if a.action=="sidecars":
            return
        render(edit,a.out,a.reuse)
    review(edit,a.video if a.action=="review" else a.out/"film.mp4",a.out,a.at)

if __name__=="__main__":
    try:
        main()
    except (ValueError,KeyError,OSError,TypeError,IndexError,AttributeError,ZeroDivisionError,struct.error) as e:
        sys.exit(f"Film error: {e}")
