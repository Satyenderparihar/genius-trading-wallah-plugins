---
name: video-editors-plugin
description: Alias launcher for video-editors — displays all 4 Genius Trading Wallah video editing skills and opens the interactive selection popup whenever the user types /video-editors-plugin.
---

# 🎬 Video Editors Plugin — Master Skill Launcher

When the user types `/video-editors-plugin`:

1. Show the concise 4-skill reference table:

| # | Skill | Use Case |
|---|---|---|
| 1 | `video-editor-with-genius-trading-wallah` | End-to-end automated video editor (Tutorials 16:9, Documentaries 16:9, Shorts/Reels 9:16) |
| 2 | `thumbnail-director` | High-CTR YouTube thumbnails with programmatic pipeline & A/B variants |
| 3 | `video-editor-motion-graphics` | 9:16 & 16:9 Motion Graphics Studio with kinetic typography & SFX |
| 4 | `voiceover-master` | Viral Hindi/Hinglish voiceovers (Cartesia sonic-3 / edge-tts fallback) |

2. Immediately call `ask_question` with all 4 skills as 1-click options so the user can pick one without typing.
3. Once selected, read that skill's `SKILL.md` and execute it in full Autopilot mode.

## Usage Examples (English & Hindi)
- **English:** "Run video editors plugin for me"
- **Hindi / Hinglish:** "Mere liye video editors plugin chalao"
