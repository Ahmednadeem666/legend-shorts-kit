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
