#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
FONTS_SRC="$SKILL_ROOT/assets/fonts"
FONTS_DST="${DISPLAY_FONTS_DIR:-$HOME/.local/share/fonts/display-fonts}"

echo "=== Installing Node tools (HyperFrames, Remotion, GSAP) ==="
export PATH="$HOME/.local/share/pnpm/bin:$PATH"
if command -v pnpm >/dev/null 2>&1; then
  pnpm add -g hyperframes remotion gsap
else
  echo "pnpm not found — skipping global Node tools (install pnpm first)."
fi

echo "=== Installing Python tools (auto-editor, edge-tts) ==="
pip install --upgrade auto-editor edge-tts

if [ "$(uname -o 2>/dev/null)" != "Android" ]; then
  echo "=== Installing Piper TTS & Faster Whisper ==="
  pip install --upgrade piper-tts faster-whisper
else
  echo "=== Skipping piper-tts & faster-whisper on Android/Termux (use edge-tts instead) ==="
fi

echo "=== Installing Curated Display Fonts (English, Hindi, Nepali) ==="
if [ -d "$FONTS_SRC" ]; then
  mkdir -p "$FONTS_DST"
  cp -rf "$FONTS_SRC"/. "$FONTS_DST/"
  echo "Installed Display Fonts -> $FONTS_DST"
  if command -v fc-cache >/dev/null 2>&1; then
    fc-cache -f "$FONTS_DST" >/dev/null 2>&1 || true
    echo "Refreshed fontconfig cache."
  fi
else
  echo "Fonts source directory not found at $FONTS_SRC"
fi

echo "=== Checking FFmpeg ==="
which ffmpeg || echo "Install ffmpeg via pkg install ffmpeg (Termux) or your OS package manager."
