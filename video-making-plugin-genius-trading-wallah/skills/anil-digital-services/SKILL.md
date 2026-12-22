---
name: anil-digital-services
description: Anil Digital Services — Hybrid Tech Video Editing Pipeline (Remotion + Faster-Whisper + FFmpeg, Dual-Mode Editorial + Gamified Tech-Documentary). Bundles the full hybrid-tech-video-edit rulebook, setup_workspace.py, and transcribe.py scripts.
---

# Anil Digital Services — Hybrid Tech Video Edit (`hybrid-tech-video-edit`)

This skill folder (`skills/anil-digital-services/`) contains the complete **`hybrid-tech-video-edit`** automated video editing pipeline:

- **Full Skill Rulebook:** [hybrid-tech-video-edit/SKILL.md](hybrid-tech-video-edit/SKILL.md)
- **Workspace & Remotion Scaffolder:** [hybrid-tech-video-edit/scripts/setup_workspace.py](hybrid-tech-video-edit/scripts/setup_workspace.py)
- **Faster-Whisper Transcriber (`int8`):** [hybrid-tech-video-edit/scripts/transcribe.py](hybrid-tech-video-edit/scripts/transcribe.py)
- **Master Reference Prompt:** [hybrid-tech-video-edit/references/MASTER_SETUP_PROMPT.md](hybrid-tech-video-edit/references/MASTER_SETUP_PROMPT.md)

## Quick Steps
1. Read `hybrid-tech-video-edit/SKILL.md` first for Mode A (Monochrome Editorial) & Mode B (Gamified Tech-Documentary) rules.
2. Scaffold a new project workspace:
   ```bash
   python3 hybrid-tech-video-edit/scripts/setup_workspace.py
   cd remotion-studio && npm install && npx tsc --noEmit
   ```
3. Transcribe voiceover (`assets/voiceover/*.mp3|*.wav`) into `remotion-studio/src/data/timeline.json`:
   ```bash
   python3 scripts/transcribe.py
   ```
4. Map scenes to Mode A / Mode B and render (`YouTubeLong` `1920x1080` or `YouTubeShorts` `1080x1920`, `--concurrency=2 --jpeg-quality=80`).
