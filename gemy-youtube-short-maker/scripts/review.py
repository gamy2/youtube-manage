"""Decode a Gemy Short and save phone-width review frames. Requires FFmpeg."""
import argparse
import json
import math
from pathlib import Path
import re
import struct
import subprocess
import sys

def faststart(path):
    with path.open("rb") as f:
        size = path.stat().st_size
        while f.tell() + 8 <= size:
            pos = f.tell()
            length, tag = struct.unpack(">I4s", f.read(8))
            if length == 1:
                if f.tell() + 8 > size:
                    return False
                length = struct.unpack(">Q", f.read(8))[0]
            if length < f.tell() - pos or length > size - pos:
                return False
            if tag in (b"moov", b"mdat"):
                return tag == b"moov"
            f.seek(pos + length)
    return False

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video", type=Path)
    p.add_argument("seconds", type=float, help="approved voice timeline duration")
    p.add_argument("out", type=Path, help="new review directory")
    p.add_argument("--at", type=float, nargs="+", default=[])
    p.add_argument("--fps", type=float, default=30)
    p.add_argument("--size", default="1080x1920")
    p.add_argument("--ffmpeg", default="ffmpeg")
    a = p.parse_args()
    if not all(math.isfinite(v) and v > 0 for v in (a.seconds, a.fps)):
        p.error("Use positive finite duration and frame rate")
    if any(not 0 <= t < a.seconds for t in a.at):
        p.error("Review timestamps must fall within the approved timeline")
    if not a.video.is_file() or a.out.exists():
        p.error("Supply an existing input and a fresh output directory")
    a.out.mkdir(parents=True)
    last = max(0, round(a.seconds * a.fps) - 1)
    times = [0, .1, .3, .5, 1, 2, a.seconds / 2, a.seconds, *a.at]
    frames = sorted({min(last, round(t * a.fps)) for t in times})
    select = "+".join(f"eq(n,{n})" for n in frames)
    cmd = [a.ffmpeg, "-nostdin", "-hide_banner", "-nostats", "-xerror",
           "-i", str(a.video.resolve()), "-map", "0:v:0", "-vf",
           f"showinfo,select='{select}',scale=270:-1", "-fps_mode", "passthrough",
           str(a.out / "review-%03d.png"), "-map", "0:a:0", "-af",
           "ashowinfo,volumedetect", "-f", "null", "-"]
    r = subprocess.run(cmd, stderr=subprocess.PIPE, encoding="utf8", errors="replace")
    log = r.stderr
    if r.returncode:
        print(log[-1800:], file=sys.stderr)
        return 2
    header = log.split("Stream mapping:")[0]
    video = next(line for line in header.splitlines() if "Video: " in line)
    audio = next(line for line in header.splitlines() if "Audio: " in line)
    pts = [float(x) for x in re.findall(r"Parsed_showinfo[^\n]*?\bpts_time:([-\d.e+]+)", log)]
    samples = re.findall(r"Parsed_ashowinfo[^\n]*?pts_time:([-\d.e+]+).*?rate:(\d+) nb_samples:(\d+)", log)
    if not pts or not samples:
        p.error("FFmpeg did not report frame timestamps. Check the installed build.")
    start, rate, count = samples[-1]
    end = float(start) + int(count) / int(rate)
    peak = re.search(r"max_volume: ([-.\d]+) dB", log)
    checks = {
        "mp4_faststart": "mov,mp4" in header and faststart(a.video),
        "h264_yuv420p": "Video: h264 " in video and re.search(r", yuv420p\b", video) is not None,
        "aac": "Audio: aac " in audio,
        "dimensions": re.search(r"\b" + re.escape(a.size) + r"\b", video) is not None,
        "frame_clock": all(abs(t - n / a.fps) < .2 / a.fps for n, t in enumerate(pts)),
        "video_length": abs(len(pts) / a.fps - a.seconds) <= 1 / a.fps + .001,
        "audio_start": abs(float(samples[0][0])) <= .05,
        "audio_length": abs(end - a.seconds) <= .05,
        "audio_signal": bool(peak and float(peak[1]) > -90),
    }
    images = sorted(a.out.glob("review-*.png"))
    checks["review_frames"] = len(images) == len(frames)
    report = dict(checks=checks, video=video.strip(), audio=audio.strip(),
                  decoded_frames=len(pts), audio_end=end, target_seconds=a.seconds,
                  peak_db=float(peak[1]) if peak else None,
                  review_seconds={im.name: pts[n] for im, n in zip(images, frames) if n < len(pts)})
    result = json.dumps(report, indent=2)
    (a.out / "report.json").write_text(result, encoding="utf8")
    print(result)
    return 0 if all(checks.values()) else 1

if __name__ == "__main__":
    try:
        sys.exit(main())
    except OSError as exc:
        sys.exit(str(exc))

