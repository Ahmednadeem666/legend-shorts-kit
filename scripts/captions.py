#!/usr/bin/env python3
"""words.json -> captions.ass in the story-shorts style.
Golden-yellow heavy rounded sans, thick black outline, 1-3 words per chunk,
lower-middle of frame, always on screen, tiny pop-in.
usage: captions.py words.json captions.ass [--max-words 3] [--max-chars 16] [--font "Poppins"] [--size 140] [--no-pop]
"""
import sys, json, re
a = sys.argv[1:]
def opt(k, d): return type(d)(a[a.index(k) + 1]) if k in a else d
MAXW, MAXC = opt("--max-words", 3), opt("--max-chars", 16)
FONT, SIZE = opt("--font", "Poppins"), opt("--size", 140)
POP = "--no-pop" not in a
words = json.load(open(a[0]))

# never end a chunk on a weak word ("and", "the", "her"...) unless punctuation forces it
WEAK = set("a an the and or but so of to in on at by for with from as his her their its my our your he she they we i it is was were be been had has have that this who which when than then into over".split())
chunks, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    txt = " ".join(x["word"] for x in cur)
    gap = words[i + 1]["start"] - w["end"] if i + 1 < len(words) else 9
    nxt_len = len(txt) + 1 + len(words[i + 1]["word"]) if i + 1 < len(words) else 999
    punct = re.search(r"[.!?…,;:—]$", w["word"])
    if punct or gap > 0.35 or len(cur) >= MAXW or nxt_len > MAXC:
        carry = []
        if not punct and gap <= 0.35 and len(cur) > 1:
            while len(cur) > 1 and re.sub(r"\W", "", cur[-1]["word"].lower()) in WEAK:
                carry.insert(0, cur.pop())
        chunks.append(cur); cur = carry
if cur: chunks.append(cur)

def ts(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{FONT},{SIZE},&H0004A8E3,&H0004A8E3,&H00000000,&H64000000,-1,0,0,0,100,100,-3,0,1,5,2,2,60,60,322,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
lines = []
for i, c in enumerate(chunks):
    st = c[0]["start"]
    en = chunks[i + 1][0]["start"] if i + 1 < len(chunks) else c[-1]["end"] + 0.6
    txt = " ".join(x["word"] for x in c).replace("{", "(").replace("}", ")")
    pop = r"{\fscx88\fscy88\t(0,90,\fscx100\fscy100)}" if POP else ""
    lines.append(f"Dialogue: 0,{ts(st)},{ts(en)},Cap,,0,0,0,,{pop}{txt}")
open(a[1], "w", encoding="utf-8").write(head + "\n".join(lines) + "\n")
print(f"{len(chunks)} caption chunks -> {a[1]}")
