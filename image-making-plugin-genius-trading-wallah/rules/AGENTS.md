# Genius Trading Wallah Image Making Plugin — Autopilot Rules

When this plugin is enabled, apply these rules automatically across all included skills (`img-to-script`, `poster-maker`):

1. **Interactive Selection (`ask_question`):**
   - Whenever asking the user to pick a style, aspect ratio, or confirmation, use `ask_question` when available so the user can choose in one click.

2. **Cross-Platform & Clean Storage:**
   - On Windows, store generated assets and project files cleanly inside `D:\Antigravity\<project_name>\` (never cluttering `D:\` root or Desktop).
   - Provide clickable `file:///` links to all generated outputs.

## Cross-Plugin Handoff
- When a task needs thumbnails, route to image-making-plugin or canva-plugin.
- When a task needs Shorts/Reels scripts, route to youtube-plugin.
