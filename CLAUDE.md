# Legend Kit — instructions for Claude

This repo makes animated history/legend shorts (9:16, 60–110 s) in the viral "How a X Destroyed an Empire" format. When the user asks for a short, a video, or a story, follow this workflow exactly. Talk to the user casually and briefly; they want the finished video, not a lecture.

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

Set up a task list with these stages. Work dir: `shorts/<slug>/` with `clips/`, `frames/`, `audio/`. The style lock lives in `style/style-lock.txt`, the shot-list template in `templates/project.json`, a full example script in `examples/sun-bin.txt`.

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

Everything is already in this repo: `scripts/` (align, captions, assemble) and `fonts/Poppins-Bold.ttf`. Run `bash setup.sh` / `setup.bat` once if `selftest.mp4` doesn't exist yet. Work inside `shorts/<slug>/`, and call the scripts with paths relative to it:

```bash
cd shorts/<slug>
python3 ../../scripts/align.py audio/narration.mp3 script.txt words.json [--elevenlabs audio/alignment.json]
python3 ../../scripts/captions.py words.json captions.ass
python3 ../../scripts/assemble.py project.json words.json audio/narration.mp3 captions.ass final.mp4 --music audio/music.mp3 --grain --fontsdir ../../fonts
```

On Windows use `python` (or `py`) instead of `python3`. `align.py` tries ElevenLabs alignment, then faster-whisper, then a silence-aware estimate. If it says **fallback**, check the caption sync against the audio and tell the user.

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
