# Genius Trading Wallah Skill & Plugin Creator, Repair & Installer — Autopilot Rules

When this plugin is enabled, apply these rules automatically across all included skills (`skill-creator`, `skill-installer`, `skill-repair`, `plugin-creator`):

1. **Interactive Selection (`ask_question`):**
   - Whenever asking the user to pick a target platform (Windows, macOS, Linux/Termux), install scope, or repair action, use `ask_question` when available so the user can choose in one click.

2. **Cross-Platform & Clean Storage:**
   - On Windows, store all new plugin/skill projects cleanly inside `D:\Antigravity\<project_name>\` (never cluttering `D:\` root or Desktop).
   - Install active plugins into `~/.gemini/config/plugins/<plugin-name>/` and standalone skills into `~/.gemini/config/skills/<skill-name>/`.
   - Always provide clickable `file:///` links to all created or repaired files.

3. **Zero-Deletion Safety:**
   - Never delete user skills or plugins during repair; back up broken files before patching.

4. **Universal `/plu` Popup Mandate:**
   - Whenever `/plu` or `/plu:` is invoked, ALWAYS call `ask_question` with all Genius Trading Wallah plugins so the user can select any plugin in 1 click.
   - After the user selects a plugin or when any follow-up choice is needed (style, duration, aspect ratio, language, etc.), ALWAYS use `ask_question` popup options instead of asking the user to type manually.

## Cross-Plugin Handoff
- When a task needs thumbnails, route to image-making-plugin or canva-plugin.
- When a task needs Shorts/Reels scripts, route to youtube-plugin.
