# GTW · Image, Poster, Cover & Thumbnail Studio — AntiGem Autopilot & Quality Rules

Active across all **5 skills**: `image-making`, `img-to-script`, `pdf-ebook-cover-generator`, `poster-maker`, `thumbnail-director`.

## Golden Rules

1. **Closed-Loop Execution:** Follow **Preflight / Look → Plan → Execute → Verify / QA → Deliver**. Never skip verification or report success without checking actual output files.
2. **Safe, Organized Output:** Non-destructive by default. Keep outputs inside the active workspace (`D:\Antigravity\<project>\` on Windows; `~/Antigravity/<project>/` on Android/Termux/Linux/macOS) and provide clickable `file:///` links.
3. **Visual QA Gates (`references/visual-qa-gates.md`):** Verify aspect ratio (`1280×720` thumbnail, `1080×1920` cover, `1600×2560` ebook cover), 160 px mobile legibility, `>= 4.5:1` contrast, safe margins clear of UI badges, and crisp Devanagari/Hindi shaping (zero broken matras).
4. **Interactive Choices & Clean Storage:** Use `ask_question` for style, aspect ratio, and color palette; save outputs in organized workspace folders with clickable `file:///` links.

## Progressive Disclosure References

Load on demand via `get_skill_file` (never bloat initial context): `references/examples.md`, `references/visual-qa-gates.md`.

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
