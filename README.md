# Legend Kit

Claude makes those animated history shorts: the spy, the betrayal, the twist at the end. Bold cartoon art, a deep narrator, yellow captions on every word. 9:16, ready for TikTok, Reels and Shorts.

Free to use. Works on Windows, Mac and Linux.

---

## 1. Unzip it
Unzip it somewhere easy to find, like your Desktop. You'll get a folder called **legend-shorts-kit-main**.

## 2. Install the two tools it needs
Skip any you already have: **ffmpeg** and **Python 3**.

**Windows (PowerShell)**
```
winget install Gyan.FFmpeg; winget install Python.Python.3.12
```
**Mac**
```
brew install ffmpeg python
```

## 3. Run setup once
On Windows, double-click **setup.bat** inside the folder. On Mac or Linux, run this inside the folder:
```
bash setup.sh
```
It checks your tools, installs the caption word-timer, and renders a 6-second `selftest.mp4`. If that file plays with yellow captions, you're set.

## 4. Open the folder in Claude Code and say what you want
```
make a short about the spy who brought down an empire
```
or use the slash command: `/make-short the spy who brought down an empire`

Claude walks you through it and stops for your OK at each step: **story → script → characters → shot list → keyframes → animation + voice + music → final cut**.

**Prefer the Claude app?** Upload `skill/cartoon-history-shorts.zip` as a skill, then ask for a short the same way.

## 5. Pick how the art gets made
- **Higgsfield or Pollo connected in Claude:** Claude generates the character sheets, keyframes, clips, voice and music for you. It shows you the cost first.
- **Nothing connected:** Claude hands you a prompt pack (one image prompt and one motion prompt per shot). Run it in Kling, Midjourney, Seedance or Hailuo, and do the voice in ElevenLabs. Drop the files back in and Claude cuts the final video.

Your video lands in `shorts/<name>/final.mp4`.

---

### What's inside
| Path | What it is |
|---|---|
| `CLAUDE.md` | The full workflow Claude follows: script formula, style lock, shot grammar, QA |
| `scripts/` | `align.py` (word timing), `captions.py` (the yellow captions), `assemble.py` (cut, caption, mix, master) |
| `style/style-lock.txt` | The prompt block that keeps every shot in the same art style |
| `templates/project.json` | Shot-list template |
| `examples/sun-bin.txt` | A full example script in the format |
| `skill/` | The same workflow as a skill for the Claude app |
| `fonts/` | Poppins Bold (SIL Open Font License) |

More free kits drop in the Telegram first: [t.me/affcooker](https://t.me/affcooker)
