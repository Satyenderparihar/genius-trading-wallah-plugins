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

Whenever the user sends ONLY this main plugin (e.g. `/plu:gtw-tools` or `gtw-tools`) **without naming a specific skill or task**, do NOT dump long text or guess a task. **Immediately call `ask_question`** to present the skills below as 1-click popup choices (if a host limits options per call, group them by category first, then show the chosen group's skills). As soon as the user picks a skill, read its `skills/<skill>.md` (or `skills/<skill>/SKILL.md`) and start its workflow immediately.

**Available skills in `gtw-tools` (GTW · AI Productivity & Writing Utilities, 3 total):**
- `ai-token-saved-with-headroom` — Compression proxy stripping repetitive terminal logs and raw…
- `email-and-application-creator-any-topic` — Automatically researches official contacts, guidelines, or…
- `voice-builder` — Build a personalised voice profile inside a Codex or Claude…
