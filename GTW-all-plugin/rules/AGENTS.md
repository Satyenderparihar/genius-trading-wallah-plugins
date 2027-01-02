# GTW · AI Productivity & Writing Utilities — AntiGem Autopilot & Quality Rules

Active across all **3 skills**: `ai-token-saved-with-headroom`, `email-and-application-creator-any-topic`, `voice-builder`.

## Golden Rules

1. **Closed-Loop Execution:** Follow **Preflight / Look → Plan → Execute → Verify / QA → Deliver**. Never skip verification or report success without checking actual output files.
2. **Safe, Organized Output:** Non-destructive by default. Keep outputs inside the active workspace (`D:\Antigravity\<project>\` on Windows; `~/Antigravity/<project>/` on Android/Termux/Linux/macOS) and provide clickable `file:///` links.
3. **Quality Rules (`references/antigem-workflow.md`):** Preserve exact errors, paths, and numbers during Headroom compression; output **two separate copy-friendly Markdown blocks** (English + Hindi Devanagari) for emails/applications with clear `[PLACEHOLDER]` markers; extract concrete tone rules (not fluff) in `voice-builder`.
4. **Zero-Leak Rule:** Never store passwords, bank numbers, Aadhaar/PAN, or API keys in templates, logs, or repo files.

## Progressive Disclosure References

Load on demand via `get_skill_file` (never bloat initial context): `references/antigem-workflow.md`, `references/examples.md`.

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
