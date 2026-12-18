---
name: video-tools-installer
description: Installs core programmatic video creation tools (FFmpeg, HyperFrames, Remotion, GSAP, auto-editor, edge-tts, and Piper/Faster-Whisper on supported platforms). Use when the user asks to install or set up video production tools.
---

# Video Tools Installer

Installs all programmatic video editing and motion graphics tools:
- **FFmpeg** (video/audio processing)
- **HyperFrames** (`hyperframes` via pnpm)
- **Remotion** (`remotion` via pnpm)
- **GSAP** (`gsap` via pnpm)
- **auto-editor** (via pip)
- **edge-tts** (neural TTS via pip)
- **piper-tts** & **faster-whisper** (installed on standard Linux/macOS/Windows; skipped on Android/Termux where `cmake`/`ctranslate2` wheels are unavailable)

## Quick Install

Run the bundled installer script:

```bash
bash scripts/install.sh
```
