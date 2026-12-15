"""Produce an unverified local timing draft. Use a multilingual whisper.cpp model for Arabic."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
from film import ff, need, save

def parse_srt(text):
    pattern = r"(\d+):(\d\d):(\d\d)[,.](\d{3})"
    def time(h,m,s,ms):
        need(int(m)<60 and int(s)<60,"SRT minutes and seconds must be below 60")
        return (int(h)*3600000+int(m)*60000+int(s)*1000+int(ms))/1000
    rows = []
    for block in re.split(r"\n\s*\n",text.strip()):
        lines = block.splitlines()
        if lines and lines[0].strip().isdigit():
            lines = lines[1:]
        if not lines:
            continue
        match = re.fullmatch(pattern+r"\s*-->\s*"+pattern,lines[0].strip())
        need(match,"Unrecognized SRT timestamp: "+lines[0])
        groups = match.groups()
        rows.append([time(*groups[:4]),time(*groups[4:]),"\n".join(lines[1:]).strip()])
    need(rows,"No cues detected. Check speech, language and model.")
    return rows

def main():
    base = Path.home()/"Documents/Codex/2026-12-01/h-h/work"
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("--language",default="ar")
    p.add_argument("--cli",default=os.getenv("WHISPER_CLI") or shutil.which("whisper-cli") or base/"whisper/Release/whisper-cli.exe")
    installed = Path.home()/"Documents/Codex/2026-12-13/lp/work/ggml-base-q5_1.bin"
    p.add_argument("--model",type=Path,default=os.getenv("WHISPER_MODEL") or installed)
    a = p.parse_args()
    source = a.source.resolve(strict=True)
    if source.suffix.lower()==".srt":
        srt = source
        a.out.mkdir(parents=True)
    else:
        need(a.model.is_file() and (Path(a.cli).is_file() or shutil.which(str(a.cli))),"Set --cli and --model to local whisper.cpp paths")
        a.out.mkdir(parents=True)
        fn = a.out/"speech.wav"
        ff("-i",source,"-map","0:a:0","-vn","-ac",1,"-ar",16000,"-c:a","pcm_s16le",fn)
        subprocess.run([str(a.cli),"-m",str(a.model.resolve()),"-l",a.language,"-osrt",
                        "-of","draft","-f","speech.wav"],cwd=a.out,check=True)
        srt = a.out/"draft.srt"
    rows = parse_srt(srt.read_text(encoding="utf-8-sig"))
    save(a.out/"cues.json",rows)
    print(f"{len(rows)} draft cues. Verify against the master before use.")

if __name__=="__main__":
    try:
        main()
    except (ValueError,OSError,subprocess.CalledProcessError) as e:
        sys.exit(str(e))
