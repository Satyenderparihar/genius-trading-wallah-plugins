---
name: video-tools-installer
description: Installs core programmatic video creation tools (FFmpeg, HyperFrames, Remotion, GSAP, auto-editor, edge-tts, and Piper/Faster-Whisper on supported platforms) plus curated Display Fonts (English, Hindi/Devanagari, Nepali) for crisp mobile and documentary typography. Use when the user asks to install or set up video production tools or display fonts.
---

# Video Tools & Display Fonts Installer

Installs all programmatic video editing, motion graphics tools, and curated Display Fonts:
- **FFmpeg** (video/audio processing + `drawtext` font rendering)
- **HyperFrames** (`hyperframes` via `pnpm`)
- **Remotion** (`remotion` via `pnpm`)
- **GSAP** (`gsap` via `pnpm`)
- **auto-editor** (via `pip`)
- **edge-tts** (neural TTS via `pip`)
- **piper-tts** & **faster-whisper** (installed on standard Linux/macOS/Windows; skipped on Android/Termux where `cmake`/`ctranslate2` wheels are unavailable)
- **Curated Display Fonts (`assets/fonts/`, `25` static `.ttf`/`.otf` fonts)**:
  - **Hindi / Devanagari (`hindi/`):** `Baloo2-Bold.ttf`, `Baloo2-ExtraBold.ttf`, `Khand-Bold.ttf`, `Kruti Dev 501 Bold.ttf`, `NotoSansDevanagari-VF.ttf`, `NotoSerifDevanagari-VF.ttf`, `YatraOne-Regular.ttf`, plus root `Kalam-Bold.ttf`
  - **English Display (`english/`):** `Anton-Regular.ttf`, `Aquawax-Black.ttf`, `Classic tomato.ttf`, `LiberationSans-Bold.ttf`, `Lora-Bold.ttf`, `Manrope-Bold.ttf`, `Merriweather-Bold.ttf`, `Metropolis-Bold.otf`, `Montserrat-Bold.ttf`, `NotoSerif-Regular.ttf`, `PlayfairDisplay-Bold.ttf`, `SpaceMono-Bold.ttf`, `TheGodfather.TTF`
  - **Nepali (`nepali font/`):** `0001 ARAP  BK.ttf`, `Aakriti Bold.ttf`, `Aakriti.ttf`, `ams.aaditya.ttf`

## Quick Install

Run the bundled installer script:

```bash
bash scripts/install.sh
```

This installs the CLI tools and copies all bundled Display Fonts into `~/.local/share/fonts/display-fonts` (and refreshes `fc-cache` when available) so FFmpeg, Remotion, and HyperFrames can find them immediately.
