#!/usr/bin/env bash
set -e

echo "=== Installing Node tools (HyperFrames, Remotion, GSAP) ==="
export PATH="$HOME/.local/share/pnpm/bin:$PATH"
pnpm add -g hyperframes remotion gsap

echo "=== Installing Python tools (auto-editor, edge-tts) ==="
pip install --upgrade auto-editor edge-tts

if [ "$(uname -o 2>/dev/null)" != "Android" ]; then
  echo "=== Installing Piper TTS & Faster Whisper ==="
  pip install --upgrade piper-tts faster-whisper
else
  echo "=== Skipping piper-tts & faster-whisper on Android/Termux (use edge-tts instead) ==="
fi

echo "=== Checking FFmpeg ==="
which ffmpeg || echo "Install ffmpeg via pkg install ffmpeg (Termux) or your OS package manager."
