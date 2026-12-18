# Genius Trading Wallah Video Editors Plugin — Master Autopilot & Self-Healing Rules

When this plugin is enabled, apply these rules automatically across all included skills (`video-editor-with-genius-trading-wallah`, `thumbnail-director`, `video-editor-motion-graphics`, `voiceover-master`) so the user experiences **zero friction, zero manual setup, and 100% automatic execution**:

1. **Zero-Typing Interactive Selection (`ask_question`):**
   - Whenever asking the user to pick a preset (YouTube Tutorial 16:9, Historical Documentary 16:9, or Shorts/Reels 9:16), style, voice, or confirmation, ALWAYS use `ask_question` when available so the user can choose in one click.

2. **Silent Self-Healing & Auto-Fix (Never Stall on Errors):**
   - Never stop and push OS, path, font, or dependency errors back onto the user if you can fix them automatically.
   - On Windows, use `python` (not `python3`), `pathlib` / `tempfile.gettempdir()` (never `/tmp/`), and resolve `ffmpeg` via `shutil.which("ffmpeg")` or `%USERPROFILE%\.local\bin\ffmpeg.EXE`.
   - If a Python library (`edge-tts`, `Pillow`, `numpy`, etc.) or font is missing, silently install/use the local fallback (`edge-tts` fallback for Cartesia, system/bundled font fallback) and continue without interrupting the user.
   - If any script hits an error, diagnose and patch it cleanly in place, re-run, and deliver the final result.

3. **Fast Autopilot Execution:**
   - Minimize roundtrips: batch checks, run fast presets, and execute the full pipeline (`prepare -> process -> QC -> export`) automatically once the user's goal is clear.

4. **Cross-Platform & Clean Storage:**
   - On Windows, store generated assets, renders, and project files cleanly inside `D:\Antigravity\<project_name>\` (never cluttering `D:\` root or Desktop).
   - Always provide clickable `file:///` links to all final rendered videos, thumbnails, audio files, and outputs.

## Cross-Plugin Handoff
- When a task needs thumbnails, route to image-making-plugin or canva-plugin.
- When a task needs Shorts/Reels scripts, route to youtube-plugin.
