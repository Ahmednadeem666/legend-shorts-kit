#!/usr/bin/env python3
"""Cut the shot clips to the narration, burn captions, mix music -> final 9:16 mp4.
project.json:  {"shots":[{"id":1,"line":"exact narration text for this shot","clip":"clips/01.mp4","in":0.0}, ...]}
Each shot starts on the first word of its "line" (lines concatenated must equal the script).
usage: assemble.py project.json words.json narration.mp3 captions.ass out.mp4
       [--music bed.mp3] [--music-db -17] [--grain] [--fontsdir DIR] [--tail 0.8]
"""
import sys, json, re, subprocess, os, tempfile
a = sys.argv[1:]
def opt(k, d): return type(d)(a[a.index(k) + 1]) if k in a else d
proj, words, narr, ass, out = [x for x in a if not x.startswith("--")][:5]
MUSIC, MDB, TAIL = opt("--music", ""), opt("--music-db", -17.0), opt("--tail", 0.8)
FONTS = opt("--fontsdir", "")
GRAIN = "--grain" in a
W, H, FPS = 1080, 1920, 24

def norm(w): return re.sub(r"[^a-z0-9']", "", w.lower())
def dur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip())

shots = json.load(open(proj))["shots"]; wd = json.load(open(words))
# locate each shot's first word in the word list (sequential cursor)
cur, starts = 0, []
for s in shots:
    first = [norm(x) for x in s["line"].split() if norm(x)][:3]
    n = len(first); found = None
    for i in range(cur, len(wd) - n + 1):
        if [norm(w["word"]) for w in wd[i:i + n]] == first: found = i; break
    if found is None: sys.exit(f"shot {s.get('id')}: line not found in narration near word {cur}: {s['line'][:40]!r}")
    starts.append(0.0 if not starts else wd[found]["start"]); cur = found + 1
total = dur(narr) + TAIL
bounds = starts + [total]
tmp = tempfile.mkdtemp(); parts = []
for k, s in enumerate(shots):
    need = bounds[k + 1] - bounds[k]; src = s["clip"]; inn = float(s.get("in", 0))
    have = dur(src) - inn
    vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}"
    if have < need:  # stretch up to 1.4x, then hold the last frame
        sp = min(need / max(have, 0.1), 1.4)
        vf = f"setpts={sp:.4f}*PTS," + vf + f",tpad=stop_mode=clone:stop_duration={need:.3f}"
    p = os.path.join(tmp, f"p{k:03d}.mp4"); parts.append(p)
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(inn),"-i",src,"-t",f"{need:.3f}" if have >= need else str(have),
                    "-vf",vf,"-t",f"{need:.3f}","-an","-c:v","libx264","-preset","veryfast","-crf","16","-pix_fmt","yuv420p",p],check=True)
    print(f"shot {s.get('id',k+1):>3}: {bounds[k]:6.2f}-{bounds[k+1]:6.2f}s ({need:.2f}s) {os.path.basename(src)}")
lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join("file '%s'\n" % p.replace("\\", "/") for p in parts))
silent = os.path.join(tmp, "video.mp4")
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy",silent],check=True)

def fesc(x): return x.replace("\\", "/").replace(":", "\\:").replace("'", "\\'")
esc = fesc(ass)
vf = (f"noise=alls=7:allf=t," if GRAIN else "") + f"subtitles='{esc}'" + (f":fontsdir='{fesc(FONTS)}'" if FONTS else "")
cmd = ["ffmpeg","-v","error","-y","-i",silent,"-i",narr]
if MUSIC:
    cmd += ["-stream_loop","-1","-i",MUSIC]
    fc = (f"[1:a]aresample=48000,apad=pad_dur={TAIL}[nar];[nar]asplit[n1][n2];"
          f"[2:a]aresample=48000,volume={MDB}dB,atrim=0:{total:.3f},afade=t=out:st={total-1.2:.3f}:d=1.2[mu];"
          f"[mu][n1]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=350[duck];"
          f"[n2][duck]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1:LRA=9[aout]")
else:
    fc = f"[1:a]aresample=48000,apad=pad_dur={TAIL},loudnorm=I=-14:TP=-1:LRA=9[aout]"
cmd += ["-filter_complex", fc + f";[0:v]{vf}[vout]", "-map","[vout]","-map","[aout]","-t",f"{total:.3f}",
        "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-r",str(FPS),
        "-c:a","aac","-b:a","192k","-movflags","+faststart",out]
subprocess.run(cmd, check=True)
print(f"done -> {out}  ({total:.1f}s, {len(shots)} shots, avg {total/len(shots):.2f}s/shot)")
