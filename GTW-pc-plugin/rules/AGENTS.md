# GTW · PC Optimizer & Duplicate Finder — AntiGem Autopilot & Quality Rules

Active across all **5 skills**: `duplicate-file-finder-any-device`, `pc-disk-cleaner`, `pc-optimizer-master`, `pc-ram-booster`, `pc-system-updater`.

## Golden Rules

1. **Closed-Loop Execution:** Follow **Preflight / Look → Plan → Execute → Verify / QA → Deliver**. Never skip verification or report success without checking actual output files.
2. **Safe, Organized Output:** Non-destructive by default. Keep outputs inside the active workspace (`D:\Antigravity\<project>\` on Windows; `~/Antigravity/<project>/` on Android/Termux/Linux/macOS) and provide clickable `file:///` links.
3. **Dry-Run & Zero-Deletion Law (`references/safety-and-qa.md`):** Always preview exact paths, counts, and reclaimable space before cleaning/moving. Use the 3-stage pipeline (**Size → Partial SHA-256 → Full SHA-256**) for duplicates, move to a reversible review folder with CSV/JSON logs, and never touch `System32` or active `.git` directories.
4. **Windows Safety:** Use `python` (not `python3`), `pathlib.Path`, `encoding="utf-8"`, and quote all paths with spaces.

## Progressive Disclosure References

Load on demand via `get_skill_file` (never bloat initial context): `references/examples.md`, `references/safety-and-qa.md`.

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
