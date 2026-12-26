# Genius Trading Wallah — AntiGem Plugin Repository

[![Validate AntiGem Plugins](https://github.com/Satyenderparihar/genius-trading-wallah-plugins/actions/workflows/validate.yml/badge.svg)](https://github.com/Satyenderparihar/genius-trading-wallah-plugins/actions/workflows/validate.yml)

Add this repository in **AntiGem → Settings → Custom AntiGem Plugins → Repositories**:

```text
Satyenderparihar/genius-trading-wallah-plugins
```

All **10 plugins**, **87 skills**, and **55 live MCP tools** follow the official AntiGem v3 specification (`manifest_version: 3`, `skills/<name>.md` native entry points, sandbox-safe `worker.js`, bespoke SVG + 256×256 PNG icons) **while keeping full `skills/<name>/SKILL.md` compatibility** for Claude Code and Antigravity.

## Included Plugins (10 Plugins · 87 Skills · 55 Live MCP Tools)

| Icon | Plugin | Version | Skills | MCP Tools | Bundled Media | Description |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| <img src="gtw-tools/icon.svg" width="28" height="28" alt="gtw-tools" /> | [**GTW · AI Productivity & Writing Utilities**](gtw-tools/) (`gtw-tools`) | `v1.7.0` | 3 | `6` | — | 3 general AI productivity & writing skills + 6 live MCP tools: Headroom token compression (preserving errors/paths/numbers), bilingual EN+HI email & application drafter, and brand voice-profile analyzer & storage. |
| <img src="gtw-android/icon.svg" width="28" height="28" alt="gtw-android" /> | [**GTW · Android Mini-Apps & Storage Toolkit**](gtw-android/) (`gtw-android`) | `v1.5.0` | 3 | `5` | — | 3 Android & mobile utility skills + 5 live MCP tools: single-file offline-first HTML5/CSS/JS mini web app scaffolder & QA validator, collision-safe Downloads folder auto-classifier, and read-only disk space report formatter. |
| <img src="gtw-pc/icon.svg" width="28" height="28" alt="gtw-pc" /> | [**GTW · PC Optimizer & Duplicate Finder**](gtw-pc/) (`gtw-pc`) | `v1.5.0` | 5 | `5` | — | 5 PC & cross-device maintenance skills + 5 live MCP tools: 3-stage SHA-256 duplicate planner (quarantine-safe), protected system path guard, dry-run Windows/macOS/Linux cleanup & updater command builder, and storage stats calculator. |
| <img src="gtw-canva/icon.svg" width="28" height="28" alt="gtw-canva" /> | [**GTW · Canva Design & Brand Studio**](gtw-canva/) (`gtw-canva`) | `v1.4.0` | 10 | `6` | — | 10 Canva skills + 6 live MCP tools: brand kit storage & RGB compliance checker, multi-platform social resize specs, CSV bulk-create validator, CLI workflows, design editing, and feedback implementation. |
| <img src="gtw-youtube/icon.svg" width="28" height="28" alt="gtw-youtube" /> | [**GTW · YouTube Growth, Short-Form & Video-to-Notes**](gtw-youtube/) (`gtw-youtube`) | `v1.9.0` | 24 | `7` | — | 25 YouTube & short-form creator skills + 7 live MCP tools: universal video-to-notes guide, SEO optimizer, viral hooks & scripts, competitor outlier analyzer, A/B title/thumbnail linter, YouTube chapter validator, retention/edit CLI tools, yt-dlp research, and Reels/Shorts engines. |
| <img src="gtw-video-edit/icon.svg" width="28" height="28" alt="gtw-video-edit" /> | [**GTW · Video Editors & Post-Production**](gtw-video-edit/) (`gtw-video-edit`) | `v1.8.0` | 9 | `6` | 28 SFX + 8 BGM | 9 autonomous video & audio editing skills + 6 live MCP tools + 28 bundled SFX + 8 mood BGM beds: end-to-end raw editor, AI Shorts clipper, drift-free jump-cuts, Devanagari-safe captions, -14 LUFS loudness & ducking, voiceover master, compressor, universal downloader, and watermark cleaner. |
| <img src="gtw-video-make/icon.svg" width="28" height="28" alt="gtw-video-make" /> | [**GTW · Video Making & Animation Studio**](gtw-video-make/) (`gtw-video-make`) | `v1.11.0` | 16 | `8` | 28 SFX + 8 BGM, 32 Fonts | 16 video making & animation skills + 8 live MCP tools + 32 fonts + 28 SFX + 8 BGM + AntiGem's real loop & QA engines (`antigravity_loop.py`, `antigravity-bulk-loop.py`, `critique.py`, `qa_validator.py`). |
| <img src="gtw-image/icon.svg" width="28" height="28" alt="gtw-image" /> | [**GTW · Image, Poster, Cover & Thumbnail Studio**](gtw-image/) (`gtw-image`) | `v1.6.0` | 5 | `5` | — | 5 AI image & visual design skills + 5 live MCP tools: canvas specs, WCAG contrast ratio checker, structured poster/thumbnail/cover prompt builder, mobile thumbnail copy & Devanagari linter, and img-to-script workflows. |
| <img src="gtw-skills/icon.svg" width="28" height="28" alt="gtw-skills" /> | [**GTW · Skill & Plugin Creator Toolkit**](gtw-skills/) (`gtw-skills`) | `v1.3.0` | 11 | `6` | — | 11 developer toolkit skills + 6 live MCP tools: create, validate manifests/frontmatter, scaffold plugins, repair, deduplicate, convert skills to MCP schemas, bump semver, cross-platform test, release, and 1-click install AntiGem & Antigravity skills and plugins. |
| <img src="gtw-insta/icon.svg" width="28" height="28" alt="gtw-insta" /> | [**GTW · Instagram Automation & OpenReply Studio**](gtw-insta/) (`gtw-insta`) | `v1.0.0` | 1 | `1` | — | Instagram comment-to-DM automation plugin powered by OpenReply (self-hosted Next.js + Prisma + worker app) and AntiGem skill/MCP helper. |

## Dual Compatibility & Verification

- **AntiGem Mobile / PC:** Loads `manifest.json` (`manifest_version: 3`), `skills/<skill>.md`, and `worker.js` MCP servers directly.
- **Antigravity / Claude Code:** Uses `skills/<skill>/SKILL.md` + `plugin.json` seamlessly.
- **Full skill index:** See [`skills-index.json`](skills-index.json).

## Maintenance & Verification

```bash
python3 scripts/sync_versions.py        # Sync manifest.json, plugin.json & antigem-plugins.json
python3 scripts/build_skills_index.py   # Rebuild skills-index.json
python3 scripts/update_readme.py        # Regenerate this README.md
python3 scripts/validate_plugins.py     # Strict AntiGem v3 + worker.js validation
node scripts/test_mcp_workers.mjs       # Execute & verify all 54 live MCP tools + audio assets
```

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the release checklist. Licensed under the [MIT License](LICENSE).
