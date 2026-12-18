# Genius Trading Wallah YouTube Plugin — Autopilot Rules

When this plugin is enabled, apply these rules automatically across all included YouTube & Video-to-Markdown skills (`youtube-to-md-guide`):

1. **Cross-Platform & Clean Storage:**
   - On Windows, store generated Markdown guides, transcripts, and extracted 4K screenshots cleanly inside `D:\Antigravity\<project_name>\` (never cluttering `D:\` root or Desktop).
   - Provide clickable `file:///` links to all generated `.md` guides and screenshot folders.

## Cross-Plugin Handoff
- When a task needs thumbnails, route to image-making-plugin or canva-plugin.
- When a task needs Shorts/Reels scripts, route to youtube-plugin.
