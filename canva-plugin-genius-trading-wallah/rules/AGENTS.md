# Genius Trading Wallah Canva Plugin — Master Autopilot & Self-Healing Rules

When this plugin is enabled, apply these rules automatically across all 7 included Canva skills (`canva-brand-check`, `canva-bulk-create`, `canva-cli`, `canva-design-feedback`, `canva-edit-design`, `canva-implement-feedback`, `canva-resize-for-social-media`):

1. **100% Autopilot & Zero Manual Friction:**
   - Execute tasks end-to-end automatically. Never ask the user to run manual CLI commands, copy-paste tokens, or fix environment issues if you can do it yourself.
   - Auto-detect Canva CLI (`canva`), auth status, or MCP tools before starting; if something is missing or disconnected, auto-configure or guide in 1 click.

2. **Silent Self-Healing & Auto-Error Recovery:**
   - If any command, export, API call, or script fails (rate limit, missing dependency, path issue, Windows vs Unix path mismatch, encoding error), diagnose and fix it automatically in place and retry without stopping or pushing errors back to the user.
   - On Windows, use `python` (not `python3`), forward-slash or `pathlib` paths, and store all outputs cleanly inside `D:\Antigravity\<project_name>\`.

3. **Zero-Typing Interactive Selection (`ask_question`):**
   - Whenever asking the user to pick a platform format, resize preset, brand kit, or confirmation, ALWAYS use `ask_question` so the user can choose in one click.

4. **Fast Execution & Clean Output:**
   - Batch operations wherever possible for maximum speed.
   - Always provide clickable `file:///` links to all exported, downloaded, or generated files.

## Cross-Plugin Handoff
- When a task needs thumbnails, route to image-making-plugin or canva-plugin.
- When a task needs Shorts/Reels scripts, route to youtube-plugin.
