#!/usr/bin/env python3
"""Renders a 6-second test short (colour clips + tone + captions) to check ffmpeg, libass and the font."""
import os, sys, json, subprocess, tempfile
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
t = tempfile.mkdtemp(); py = sys.executable
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
cols = ["0x8e1b2b", "0x2b2f6e", "0x1f6b4a"]
for i, c in enumerate(cols):
    ff("-f", "lavfi", "-i", f"color=c={c}:s=1080x1920:d=3:r=24", "-c:v", "libx264", "-pix_fmt", "yuv420p", os.path.join(t, f"{i+1:02d}.mp4"))
ff("-f", "lavfi", "-i", "sine=f=120:d=6", "-c:a", "aac", os.path.join(t, "nar.m4a"))
line = "They couldn't beat him with an army. So they sent a girl. Her name was... Legend Kit."
ws = line.split(); step = 5.6 / len(ws)
json.dump([{"word": w, "start": round(i * step, 3), "end": round((i + 1) * step, 3)} for i, w in enumerate(ws)], open(os.path.join(t, "words.json"), "w"))
json.dump({"shots": [{"id": 1, "line": "They couldn't beat him with an army.", "clip": os.path.join(t, "01.mp4")},
                     {"id": 2, "line": "So they sent a girl.", "clip": os.path.join(t, "02.mp4")},
                     {"id": 3, "line": "Her name was... Legend Kit.", "clip": os.path.join(t, "03.mp4")}]}, open(os.path.join(t, "project.json"), "w"))
os.chdir(t)
subprocess.run([py, os.path.join(here, "captions.py"), "words.json", "captions.ass"], check=True)
out = os.path.join(root, "selftest.mp4")
subprocess.run([py, os.path.join(here, "assemble.py"), "project.json", "words.json", "nar.m4a", "captions.ass", out,
                "--fontsdir", os.path.join(root, "fonts"), "--grain"], check=True)
print("\nSELF-TEST OK ->", out)
