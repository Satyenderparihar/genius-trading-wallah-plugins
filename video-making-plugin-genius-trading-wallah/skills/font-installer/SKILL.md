---
name: font-installer
description: Installs curated Display Fonts (25 static .ttf/.otf fonts for English, Hindi/Devanagari, and Nepali typography) plus core programmatic video creation tools (FFmpeg, HyperFrames, Remotion, GSAP, auto-editor, edge-tts, and Piper/Faster-Whisper on supported platforms). Use whenever the user asks to install display fonts, fix Hindi/Devanagari rendering, or set up video production tools.
---

# Display Fonts & Video Tools Installer (`font-installer`)

Installs **25 curated static Display Fonts** (plus `README.md`) and all core programmatic video-making tools in one step:

- **Curated Display Fonts (`assets/fonts/`, `25` `.ttf`/`.otf` fonts)**:
  - **Hindi / Devanagari (`hindi/` + root):** `Kalam-Bold.ttf`, `Baloo2-Bold.ttf`, `Baloo2-ExtraBold.ttf`, `Khand-Bold.ttf`, `Kruti Dev 501 Bold.ttf`, `NotoSansDevanagari-VF.ttf`, `NotoSerifDevanagari-VF.ttf`, `YatraOne-Regular.ttf`
  - **English Display (`english/`):** `Anton-Regular.ttf`, `Aquawax-Black.ttf`, `Classic tomato.ttf`, `LiberationSans-Bold.ttf`, `Lora-Bold.ttf`, `Manrope-Bold.ttf`, `Merriweather-Bold.ttf`, `Metropolis-Bold.otf`, `Montserrat-Bold.ttf`, `NotoSerif-Regular.ttf`, `PlayfairDisplay-Bold.ttf`, `SpaceMono-Bold.ttf`, `TheGodfather.TTF`
  - **Nepali (`nepali font/`):** `0001 ARAP  BK.ttf`, `Aakriti Bold.ttf`, `Aakriti.ttf`, `ams.aaditya.ttf`
- **Video Creation Tools:**
  - **FFmpeg** (video/audio processing + `drawtext` font rendering)
  - **HyperFrames** (`hyperframes` via `pnpm`)
  - **Remotion** (`remotion` via `pnpm`)
  - **GSAP** (`gsap` via `pnpm`)
  - **auto-editor** (via `pip`)
  - **edge-tts** (neural TTS via `pip`)
  - **piper-tts** & **faster-whisper** (installed on standard Linux/macOS/Windows; skipped on Android/Termux where `cmake`/`ctranslate2` wheels are unavailable)

## Quick Install

Run the bundled installer script:

```bash
bash scripts/install.sh
```

This copies all bundled Display Fonts into `~/.local/share/fonts/display-fonts` (refreshes `fc-cache` when available) and installs the video production CLI tools so FFmpeg, Remotion, and HyperFrames can find them immediately.
