---
name: shadow-puppet-theatre
description: Shadow Puppet Theatre kit — Black lace-cut puppets on rods behind a lamp-lit cloth screen, drawn in code in the browser with synthesized sound, storyboard runner, 16:9 player, and 9:16 vertical reel builder.
---

> **Prerequisites & Auto-Install**: Before using this skill on a new machine, automatically run `bash ../video-tools-installer/scripts/install.sh` (or install `FFmpeg`, `HyperFrames`, `Remotion`, `GSAP`, `auto-editor`, `edge-tts`, and `piper-tts`/`faster-whisper` on supported platforms) so all required video tools are ready in one go.


# Shadow Puppet Theatre Kit

Black lace-cut puppets on rods behind a lamp-lit cloth screen, drawn in code in the browser. Voice-over only, every sound synthesized (no audio files in this kit).

See `README.md`, `build.py`, `render.mjs`, and `src/` in this skill folder for full usage.

## Pro-Grade Execution & Quality Standards
- **Voiceover & Silence Removal**: Use the `voiceover-master` skill (Cartesia `sonic-3` or `edge-tts` fallback) with automatic silence removal (`silenceremove`) and broadcast loudness (`loudnorm=I=-14:TP=-1.5:LRA=11`).
- **Audio-Visual Sync**: Always match scene timings and visual cuts to the exact voiceover duration (`silenceremove` + `loudnorm=I=-14:TP=-1.5:LRA=11`).
- **Devanagari Typography**: On Android/Termux, use `NotoSansDevanagari` with FFmpeg `ass`/`libass` (HarfBuzz-ng) so conjuncts render accurately without boxes.
- **Visual Polish**: Use soft, unclipped shadows, clean die-cut outlines, and smooth organic camera motion (no harsh jitter).
- **Security**: Never hardcode or commit API keys; always load from environment variables.
