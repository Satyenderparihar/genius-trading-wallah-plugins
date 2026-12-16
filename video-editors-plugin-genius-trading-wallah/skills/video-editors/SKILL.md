---
name: video-editors
description: Master launcher and menu for all Genius Trading Wallah video-editors skills. Use whenever the user types /video-editors or asks to list, choose, or start any video editing skill without remembering exact skill names.
---

# 🎬 Video Editors — Master Skill Launcher

When the user types `/video-editors` or asks to see/choose a video editing skill:

1. Show the concise 4-skill reference table below:

| # | Skill | Use Case |
|---|---|---|
| 1 | `video-editor-with-genius-trading-wallah` | End-to-end automated video editor (Tutorials 16:9, Documentaries 16:9, Shorts/Reels 9:16) |
| 2 | `thumbnail-director` | High-CTR YouTube thumbnails with programmatic pipeline & A/B variants |
| 3 | `video-editor-motion-graphics` | 9:16 & 16:9 Motion Graphics Studio with kinetic typography & SFX |
| 4 | `voiceover-master` | Viral Hindi/Hinglish voiceovers (Cartesia sonic-3 / edge-tts fallback) |

2. Immediately call `ask_question` with all 4 skills as 1-click options so the user can pick one without typing.
3. Once selected, read that skill's `SKILL.md` and execute it in full Autopilot mode.

## Usage Examples (English & Hindi)
- **English:** "Run video editors for me"
- **Hindi / Hinglish:** "Mere liye video editors chalao"
