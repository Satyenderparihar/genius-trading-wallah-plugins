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
| Raw video editing, jump-cuts, captions, audio ducking, compression, watermark | `video-editors-plugin-genius-trading-wallah` |
| 2D/3D animation, documentaries, Shorts, Hindi history, shadow puppet, 25 fonts | `video-making-plugin-genius-trading-wallah` |
| YouTube SEO, hooks, viral scripts, chapters, retention, video-to-notes | `youtube-plugin-genius-trading-wallah` |
| Thumbnails, posters, ebook/PDF covers, img-to-script prompts | `image-making-plugin-genius-trading-wallah` |
| Canva brand checks, bulk create, social media resize | `canva-plugin-genius-trading-wallah` |
| Bilingual emails, brand voice profiles, token compression | `all-plugin-genius-trading-wallah` |
| Single-file offline mini web apps, mobile disk/download tools | `android-plugin-genius-trading-wallah` |
| Windows PC optimizer, disk cleaner, RAM booster, SHA-256 duplicate finder | `pc-plugin-genius-trading-wallah` |
| Creating, repairing, testing, converting to MCP, installing skills/plugins | `skill-creator-repair-installer-plugin` |

---

## Auto-Popup Skill Menu (Bare Plugin Invocation)

Whenever the user sends ONLY this main plugin (e.g. `/plu:gtw-image` or `gtw-image`) **without naming a specific skill or task**, do NOT dump long text or guess a task. **Immediately call `ask_question`** to present the skills below as 1-click popup choices (if a host limits options per call, group them by category first, then show the chosen group's skills). As soon as the user picks a skill, read its `skills/<skill>.md` (or `skills/<skill>/SKILL.md`) and start its workflow immediately.

**Available skills in `gtw-image` (GTW · Image, Poster, Cover & Thumbnail Studio, 5 total):**
- `image-making` — Master launcher and menu for all Genius Trading Wallah…
- `img-to-script` — Analyze any image or screenshot (with optional…
- `pdf-ebook-cover-generator` — Generates high-converting ebook/PDF cover designs and 3D…
- `poster-maker` — High-Tech Universal AI Poster Studio skill for creating every…
- `thumbnail-director` — Design and render high-CTR YouTube thumbnails with a…
