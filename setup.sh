#!/usr/bin/env bash
# Legend Kit setup: checks tools, installs the word-timer, renders a test short.
cd "$(dirname "$0")"
ok=1
for t in ffmpeg ffprobe python3; do command -v $t >/dev/null || { echo "missing: $t"; ok=0; }; done
[ $ok = 1 ] || { echo "Install the missing tools (see README step 2), then run this again."; exit 1; }
ffmpeg -hide_banner -filters 2>/dev/null | grep -q " subtitles " || echo "warning: your ffmpeg has no libass (captions). Mac: brew reinstall ffmpeg"
echo "installing faster-whisper (word timing for captions)..."
python3 -m pip install -q faster-whisper 2>/dev/null || python3 -m pip install -q --user faster-whisper 2>/dev/null || python3 -m pip install -q --break-system-packages faster-whisper || echo "(skipped: captions will use the backup timer)"
python3 scripts/selftest.py
