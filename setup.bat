@echo off
REM Legend Kit setup: checks tools, installs the word-timer, renders a test short.
cd /d "%~dp0"
where ffmpeg >nul 2>nul || (echo missing: ffmpeg - see README step 2 & pause & exit /b 1)
set PY=python
where python >nul 2>nul || set PY=py
%PY% --version >nul 2>nul || (echo missing: Python 3 - see README step 2 & pause & exit /b 1)
echo installing faster-whisper (word timing for captions)...
%PY% -m pip install -q faster-whisper || echo (skipped: captions will use the backup timer)
%PY% scripts\selftest.py
pause
