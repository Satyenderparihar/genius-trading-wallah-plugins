# video-making-plugin-genius-trading-wallah — Rules

1. Follow safe, non-destructive execution.
2. Keep all generated outputs organized in the active workspace.
3. **Mandatory Zero-Friction Preflight (`font-installer`)**: Before starting any video generation/editing skill, silently check whether `ffmpeg`, `ffprobe`, `yt-dlp`, `node`, `edge-tts`, and `~/.local/share/fonts/display-fonts` exist. If any tool or display font is missing, automatically run `bash skills/font-installer/scripts/install.sh` (from plugin root; or `bash ../font-installer/scripts/install.sh` from inside `skills/<name>/`) on macOS/Linux/Termux, or `powershell -ExecutionPolicy Bypass -File skills\font-installer\scripts\install.ps1` on Windows — or invoke `font-installer` — so every dependency is ready without forcing the user to reinstall manually.

## Cross-Plugin Handoff
- When a task needs thumbnails, route to image-making-plugin or canva-plugin.
- When a task needs Shorts/Reels scripts, route to youtube-plugin.
