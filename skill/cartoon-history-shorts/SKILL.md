---
name: cartoon-history-shorts
description: Make 60–110s vertical animated story shorts (bold cartoon style, deep narrator, word-synced yellow captions) about history, legends, spies, betrayals — "How a X Destroyed an Empire" format.
---

# Cartoon History Shorts

Turns a story into a finished 9:16 animated short in the exact format of viral clips like *"How a Chinese Spy Destroyed An Empire"*: punchy fragment narration by a deep male voice, ~45 hard-cut AI-animated shots in a bold flat-cartoon style, and 1–3-word golden-yellow captions on screen the whole time.

## Reference format (what "exactly like this" means)

| Spec | Value |
|---|---|
| Canvas | 1080×1920, 24 fps, H.264 + AAC, −14 LUFS |
| Length | 60–110 s (sweet spot 90–105 s), 200–250 spoken words |
| Pacing | a new shot every 2–3 s (≈40–50 shots), hard cuts only, no transitions |
| Voice | deep male baritone (~120 Hz), calm, intimate, slightly ominous storyteller; ~140 wpm with real pauses at full stops |
| Music | low dark cinematic bed, never drops out, ducked under the voice (~−17 dB), setting-flavoured (guzheng/taiko for China, duduk for Persia, etc.), no lyrics |
| Captions | 1–3 words per chunk, Poppins Bold, fill #E3A804, black 5px outline, centered at ~79% of frame height, always visible, tiny pop-in |
| Visuals | AI image→video clips, same character designs every shot, saturated palette, grain texture, god-rays |
| Ending | ambiguous "Some say… Others say…" fate + name reveal as the final words, on a push-in to the lead's face |

## Workflow — review gates between stages

The user likes reviewing section by section. Stop at every **GATE**, show the work, and wait for a go-ahead before spending generation credits.

1. **Story** → research + pick angle
2. **Script** → **GATE**
3. **Bible** (style lock + characters) → generate character sheets → **GATE**
4. **Shot list** (`project.json`) → **GATE** (show cost estimate here)
5. **Keyframes** (images) → **GATE** (reject anything off-model before animating)
6. **Animate** (image→video), **voice**, **music**
7. **Assemble** with the bundled scripts → QA → deliver `final.mp4` + post copy

Set up a task list with these stages. Work dir: `./short-<slug>/` with `clips/`, `frames/`, `audio/`, `scripts/`.

---

## 1. Story

Good stories have: an underdog or unlikely weapon (a girl, a cook, a slave, a child), a powerful target (empire, king, army), one grotesque or shocking detail, a setup that pays off later, and a contested ending. Sources: Shiji, Herodotus, Plutarch, chronicles, folk legends. Spies, assassins, con artists, revenge, and impossible sieges work best.

- Research with web search (Wikipedia + 1–2 better sources). List the facts you'll use and mark each as **record** or **legend**.
- Legend material is allowed. Signal it on screen in the narration with "Legend says…", "Some say…", "Others say…". Never state invented details as fact, and never invent quotes for real modern people.
- Pick the **withheld name**: the protagonist is never named until the last line. Everyone else is a role (*her king*, *the Conqueror*, *the old general*, *her trainer*).

## 2. Script formula

Write it as plain text, one sentence per line. Target 200–250 words.

| Beat | Time | Job | Pattern from the reference |
|---|---|---|---|
| **Hook** | 0–8 s | paradox + method + stakes | "They couldn't beat X with an army, so they [unlikely method]. One mistake and she's dead." |
| **Setup** | 8–25 s | who has power, who is humiliated, a warning ignored | role names only; a mentor/general warns "Kill him now!" — "He didn't." |
| **Shock beat** | ~20–30 s | one gross or brutal true-ish detail + direct address | "…tasted his poop to diagnose him." → "Grossed out yet?" |
| **Rage/oath** | 30–40 s | the motive made physical | slept on sticks, licked bitter gallbladder "so he'd never forget his rage" |
| **The weapon** | 40–55 s | introduce the protagonist (still unnamed) + a hyperbolic legend | "Legend says fish forgot to swim when they saw her." |
| **Twist of the heart** | 50–60 s | a cost to the mission | "Her trainer fell in love with her. She loved him back. Mission first." |
| **Execution** | 55–70 s | the plan works; a vivid concrete detail | palace over hollow jars so her steps rang like music → "He stopped ruling." |
| **Last warning + setup** | 65–82 s | the warner is punished; a dying wish that plants a payoff | "Cut out my eyes. Hang them on the city gates so I can watch our enemies march in." |
| **Payoff** | 82–92 s | the setup pays off; the villain falls | "Years later, they marched right through that gate." |
| **Fate + reveal** | 92–end | two endings, then the name | "Some say… Others say… Her name was… [NAME]." |

**Line rules**
- Average 5–7 words per sentence. Fragments are good ("Three years of training. Dance, music, walking like she floated.").
- Speech is quoted as a short command with no "he said" ("Kill him now!").
- One direct question to the viewer, at the shock beat.
- Name concrete objects (gallbladder, hollow jars, sword, gate). Every one becomes a shot.
- Repeat the role nouns ("the Conqueror") instead of pronouns when a pronoun would be unclear. Captions are read 3 words at a time.
- Plant one detail early or mid-story that pays off in the climax.
- No intro, no "in this video", no CTA. The last spoken words are the name.
- Title: **"How a [unlikely person] [destroyed / fooled / conquered] [huge thing]"**.

**Original example (Sun Bin)**, to show the rhythm:

```
His best friend cut out his kneecaps. So he pretended to go insane, and waited. One slip and he's dead.
Two students. Same teacher. One was a genius. The other was jealous.
The jealous one became a general. He invited his old friend to visit. Then framed him for treason.
The punishment? Both kneecaps removed. His face tattooed like a criminal.
But the general still wanted his friend's war secrets.
Legend says a servant whispered: Finish writing, and he kills you.
So the genius burned everything. And lost his mind. Laughing. Screaming. Eating filth off the pigsty floor.
Gross? It worked. The guards stopped watching.
A foreign envoy smuggled him out, hidden in a cart.
Years later, the two friends met again. On a battlefield.
The cripple retreated. And every night, he ordered fewer cooking fires.
The general counted them. Their soldiers are deserting! He charged ahead with only his fastest men.
Into a narrow pass. At night.
On a stripped tree, he saw writing. He lit a torch to read it.
You die under this tree.
Ten thousand crossbows fired at the light.
Cornered, the general took his own life. His last words? I made that cripple famous.
The cripple never walked again. But his book on war vanished for two thousand years, until it was dug out of a tomb in 1972.
His name was... Sun Bin.
```

Leave quote marks out of the narration file (TTS reads them oddly) and keep `...` before the name reveal for the pause.

## 3. Bible: style lock + characters

### Style lock (append to every image prompt, unchanged)

```
2D hand-drawn adult-animation cartoon, bold confident black ink outlines, flat cel shading with subtle risograph grain and halftone texture, angular exaggerated character design, saturated palette of crimson red, hot pink, golden yellow and jade green against deep indigo-violet shadows, dramatic cinematic lighting, warm god-rays and colored rim light, richly detailed painterly background with soft depth-of-field blur, vertical 9:16 frame, main subject in the upper two-thirds of the frame, lower quarter kept visually simple, no text, no letters, no watermark, no speech bubbles
```

Swap only the palette words when the setting needs it (e.g. desert ochre + turquoise for Persia). Keep everything else.

### Character design rules
- **Men**: angular caricatures with exaggerated silhouettes. One is tall and lanky with a long neck and narrow face (the schemer), one is huge and round (the ruler), one is a hulking older man with craggy wrinkles and a white beard (the warner). Small pupils, rosy cheek blush, thin mustaches, sharp chins.
- **Female lead**: glamorous modern-illustration look in contrast to the cartoony men. Long glossy black hair with blunt bangs, red lips, half-lidded eyes, a beauty mark, an elaborate saturated robe with gold patterns.
- **One signature color + one signature prop per character** so viewers recognise them in 2 seconds (e.g. sage-green robe + gold hairpin; pink/yellow dragon robe + bead-curtain crown; blue lamellar armour + white topknot).
- Extras (soldiers, servants) are simplified and darker, and never pull focus.

For each character, write a `design` paragraph of about 40 words (age, build, face, hair, outfit colors, prop). Generate a **character sheet**: `"character turnaround sheet, front view, three-quarter view, side view, plus 3 facial expressions (neutral, rage, shock), plain light background" + design + style lock`. Pick the best one at the GATE and use it as the reference for every keyframe with that character. On Higgsfield, save each as an Element (`elements_create`, category `character`) and embed `<<<element_id>>>` in prompts. Elsewhere, pass the sheet as an image reference.

## 4. Shot list → `project.json`

Split the script into shots of **1–2 caption phrases (2–3 s each)**. A 100 s script should give about 40–50 shots. Concatenating every shot's `line` must reproduce the script word for word, because the assembler times each cut to the first word of its line.

```json
{
  "title": "How a Crippled Genius Destroyed His Best Friend",
  "characters": [{"id": "genius", "design": "..."}, {"id": "general", "design": "..."}],
  "shots": [
    {"id": 1, "line": "His best friend cut out his kneecaps.", "chars": ["genius","general"],
     "frame": "low-angle medium shot, the general looms holding a short blade, the genius kneels in shadow, torchlit stone hall",
     "motion": "slow push-in, torch flicker, the general's eyes narrow",
     "clip": "clips/01.mp4"}
  ]
}
```

**Shot grammar used in the reference**
- **Open** with the lead walking toward camera down a symmetric corridor (soldiers, pillars, torches). It's a power image that hooks in under 1 s.
- Alternate **wide → medium → extreme close-up**. Big emotions get an ECU (eyes, clenched teeth, a tear, a mouth chewing).
- **Literalize every metaphor and legend line** ("fish forgot to swim" = an underwater shot of goggle-eyed fish staring).
- **Insert shots** for every named object (the bowl, the gallbladder on a string, the sword handed over).
- **Reaction shots** after every shock line.
- **Time jumps** ("Years later") get a near-empty texture frame or a slow pan on a wall or gate.
- **Payoff shots** echo the setup's framing (same gate, same angle).
- **Final shot**: a slow push-in on the lead's face, looking almost at camera, golden backlight, held through the name reveal.
- Keep faces out of the bottom 25% of the frame, where the captions sit.

**Motion prompts** (image→video): keep movement small so the art stays on-model. Use slow push-ins and dollies, subtle parallax, blinking, breathing, a head turn, hair and cloth sway, embers, dust or mist drifting, light flicker. Avoid fast action, morphing, and new characters entering the frame. Add `"no camera shake, no text, keep character design consistent"`. Generate 5 s; the assembler uses the best 2–3 s (set `"in": 1.2` to skip a bad start).

## 5–6. Generation

**Always estimate cost first and confirm with the user before batch-generating** (about 6 sheets + 45 keyframes + 45 clips).

**If the Higgsfield connector is available**
1. `models_explore(action:"list", type:"image")` and `(type:"video")`. Choose an image model that accepts reference images and a video model that does image→video at 9:16. Keep the same models for the whole video.
2. Character sheets → `generate_image`. Save the approved ones as Elements.
3. Keyframes → `generate_image_batch` (up to 12 per call), `aspect_ratio:"9:16"`, prompt = `frame` + character element refs + style lock.
4. Clips → `generate_video_batch`, keyframe job_id as the start image, `duration:5`, `aspect_ratio:"9:16"`, prompt = `motion`.
5. Narration → `list_voices`. Pick a deep, mature male storyteller voice and generate the **whole script in one take** (better prosody than line by line) with `generate_audio`. Use `speech_rate` slightly slow if available.
6. Music → a music model from `models_explore(type:"audio")`: "dark minimal cinematic underscore, [setting instruments], slow pulse, tension, no vocals", duration = narration + 5 s.
7. Download every result into `clips/NN.mp4`, `audio/narration.mp3`, `audio/music.mp3`.

**Pollo connector**: same flow (`generate_image_batch`, `generate_video_batch`, `list_voices` / `generate_audio`, `generate_music`).

**No generation connector**: deliver a **prompt pack** (`prompts.md`: character sheets, then one numbered block per shot with image prompt + motion prompt) for Midjourney / Kling / Seedance / Hailuo + ElevenLabs. Ask the user to drop the files back in as `clips/01.mp4…`, `audio/narration.mp3`, `audio/music.mp3`, then continue at step 7.

ElevenLabs tip: their `/with-timestamps` TTS endpoint returns an `alignment` object. Save it as `audio/alignment.json` for perfect caption timing.

## 7. Assemble

Requirements: `ffmpeg` with libass, Python 3, Poppins Bold. If `fc-list | grep -i "Poppins.*Bold"` is empty:
`mkdir -p fonts && curl -sSL -o fonts/Poppins-Bold.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-Bold.ttf` and add `--fontsdir fonts`.

On first use, write the three scripts below into `scripts/`. Then:

```bash
# 1) word timings (script spelling is used for captions)
python3 scripts/align.py audio/narration.mp3 script.txt words.json [--elevenlabs audio/alignment.json]
# 2) captions
python3 scripts/captions.py words.json captions.ass
# 3) cut, caption, mix, master
python3 scripts/assemble.py project.json words.json audio/narration.mp3 captions.ass final.mp4 --music audio/music.mp3 --grain
```

`align.py` tries ElevenLabs alignment, then faster-whisper (`pip install faster-whisper --break-system-packages`), then a silence-aware estimate. If it reports **fallback**, check the caption sync against the audio and say so to the user.

## QA before delivering

- Contact sheet: `ffmpeg -i final.mp4 -vf "fps=1,scale=216:-1,tile=8x2" -frames:v 7 qa_%02d.jpg`. Look at every image.
- Characters stay on-model across shots. There is no garbled text in the art, no extra fingers or melted faces, and no faces behind captions.
- Captions are in sync and none ends on a weak word ("and", "the").
- Shot lengths average 2–3 s. Nothing sits longer than about 4 s except the final reveal.
- Loudness: `ffmpeg -i final.mp4 -af ebur128 -f null - 2>&1 | grep "I:"` should read about −14 LUFS.
- The first frame is a strong image, and the last spoken words are the name.

Regenerate failed shots. Don't ship them.

## Deliver

Send `final.mp4`. Also send post copy in a casual, human tone with no AI-sounding phrasing: the title ("How a … Destroyed …"), a one-line hook caption, and 3–5 hashtags (#history #storytime #ancienthistory + one setting tag).

---

## scripts/align.py

```python
#!/usr/bin/env python3
"""Word timestamps for the narration -> words.json  [{"word","start","end"}]
Uses the SCRIPT's spelling for captions. Tries, in order:
  1. --elevenlabs alignment.json  (ElevenLabs /with-timestamps "alignment" object)
  2. faster-whisper word timestamps (pip install faster-whisper; needs model download)
  3. fallback: silence-aware proportional timing (ffmpeg silencedetect)
usage: align.py narration.mp3 script.txt words.json [--elevenlabs alignment.json] [--force-fallback]
"""
import sys, json, re, subprocess, difflib

def norm(w): return re.sub(r"[^a-z0-9']", "", w.lower())

def script_words(path):
    txt = open(path, encoding="utf-8").read()
    txt = re.sub(r"\[[^\]]*\]", " ", txt)          # drop [stage directions]
    return [w for w in txt.split() if norm(w) or re.search(r"\w", w)]

def duration(audio):
    out = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",audio],capture_output=True,text=True).stdout
    return float(out.strip())

def from_elevenlabs(path, words):
    al = json.load(open(path)); al = al.get("alignment", al)
    chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    spoken, cur = [], None
    for c, s, e in zip(chars, st, en):
        if c.isspace():
            if cur: spoken.append(cur); cur = None
        else:
            cur = cur or {"word": "", "start": s, "end": e}
            cur["word"] += c; cur["end"] = e
    if cur: spoken.append(cur)
    return map_onto(words, spoken)

def from_whisper(audio, words):
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(audio, word_timestamps=True)
    spoken = [{"word": w.word.strip(), "start": w.start, "end": w.end} for s in segs for w in s.words]
    return map_onto(words, spoken)

def map_onto(words, spoken):
    """Align script words to recognised words; interpolate any gaps."""
    a = [norm(w) for w in words]; b = [norm(s["word"]) for s in spoken]
    res = [None] * len(words)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            s = spoken[blk.b + k]; res[blk.a + k] = (s["start"], s["end"])
    last_end = 0.0
    for i in range(len(res)):
        if res[i] is None:
            j = i
            while j < len(res) and res[j] is None: j += 1
            nxt = res[j][0] if j < len(res) else last_end + 0.35 * (j - i)
            step = max((nxt - last_end) / (j - i + 1), 0.05)
            for k in range(i, j): res[k] = (last_end + step * (k - i + 0.5), last_end + step * (k - i + 1))
        last_end = res[i][1]
    return [{"word": w, "start": round(s, 3), "end": round(e, 3)} for w, (s, e) in zip(words, res)]

def fallback(audio, words):
    dur = duration(audio)
    log = subprocess.run(["ffmpeg","-i",audio,"-af","silencedetect=noise=-35dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
    ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    sil = list(zip(ss, se + [dur] * (len(ss) - len(se))))
    speech, t = [], 0.0
    for a, b in sil:
        if a > t: speech.append((t, a))
        t = b
    if t < dur: speech.append((t, dur))
    total = sum(b - a for a, b in speech) or dur
    def syl(w): return max(1, len(re.findall(r"[aeiouy]+", norm(w)))) + (0.6 if re.search(r"[.!?…]$", w) else 0.25 if re.search(r"[,;:]$", w) else 0)
    weights = [syl(w) for w in words]; W = sum(weights)
    def to_real(x):
        acc = 0.0
        for a, b in speech:
            if x <= acc + (b - a): return a + (x - acc)
            acc += b - a
        return dur
    out, acc = [], 0.0
    for w, wt in zip(words, weights):
        s = acc / W * total; acc += wt; e = acc / W * total
        out.append({"word": w, "start": round(to_real(s), 3), "end": round(to_real(e), 3)})
    return out

if __name__ == "__main__":
    args = sys.argv[1:]
    el = args[args.index("--elevenlabs") + 1] if "--elevenlabs" in args else None
    audio, script, outp = [a for a in args if not a.startswith("--") and a != el][:3]
    words = script_words(script)
    res, how = None, ""
    if el: res, how = from_elevenlabs(el, words), "elevenlabs"
    elif "--force-fallback" not in args:
        try: res, how = from_whisper(audio, words), "whisper"
        except Exception as e: print("whisper unavailable:", str(e)[:120])
    if res is None: res, how = fallback(audio, words), "fallback (check timing!)"
    json.dump(res, open(outp, "w"), indent=1)
    print(f"{len(res)} words aligned via {how} -> {outp}")
```

## scripts/captions.py

```python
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
```

## scripts/assemble.py

```python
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
```
