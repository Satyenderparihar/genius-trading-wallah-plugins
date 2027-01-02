# GTW · Android Mini-Apps & Storage Toolkit — AntiGem Autopilot & Quality Rules

Active across all **3 skills**: `disk-space-analyzer`, `download-folder-auto-sorter`, `prompt-to-mini-app-builder`.

## Golden Rules

1. **Closed-Loop Execution:** Follow **Preflight / Look → Plan → Execute → Verify / QA → Deliver**. Never skip verification or report success without checking actual output files.
2. **Safe, Organized Output:** Non-destructive by default. Keep outputs inside the active workspace (`D:\Antigravity\<project>\` on Windows; `~/Antigravity/<project>/` on Android/Termux/Linux/macOS) and provide clickable `file:///` links.
3. **Mobile & Offline-First Law (`references/mobile-qa-gates.md`):** Generate self-contained single-file `.html` apps (inline CSS + vanilla JS, **zero** external CDN dependencies), `>= 44×44 px` touch targets, inline validation (never `alert`/`confirm`/`prompt`), and `try/catch` around `localStorage`.
4. **Zero-Deletion Storage Safety:** Always scan read-only and show the plan before moving files in `disk-space-analyzer` / `download-folder-auto-sorter`; handle name collisions safely (`file (1).ext`) without overwriting or deleting.

## Progressive Disclosure References

Load on demand via `get_skill_file` (never bloat initial context): `references/examples.md`, `references/mobile-qa-gates.md`.

## Cross-Plugin Handoff (All 9 GTW Plugins)

| Need | Target Plugin |
| :--- | :--- |
| Raw video editing, jump-cuts, captions, audio ducking, compression, watermark | `GTW-video-editors-plugin` |
| 2D/3D animation, documentaries, Shorts, Hindi history, shadow puppet, 25 fonts | `GTW-video-making-plugin` |
| YouTube SEO, hooks, viral scripts, chapters, retention, video-to-notes | `GTW-youtube-plugin` |
| Thumbnails, posters, ebook/PDF covers, img-to-script prompts | `GTW-image-making-plugin` |
| Canva brand checks, bulk create, social media resize | `GTW-canva-plugin` |
| Bilingual emails, brand voice profiles, token compression | `GTW-all-plugin` |
| Single-file offline mini web apps, mobile disk/download tools | `GTW-android-plugin` |
| Windows PC optimizer, disk cleaner, RAM booster, SHA-256 duplicate finder | `GTW-pc-plugin` |
| Creating, repairing, testing, converting to MCP, installing skills/plugins | `GTW-skill-creator-repair-installer-plugin` |
