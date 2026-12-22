# Genius Trading Wallah — AntiGem Plugin Repository

[![Validate AntiGem Plugins](https://github.com/Satyenderparihar/genius-trading-wallah-plugins/actions/workflows/validate.yml/badge.svg)](https://github.com/Satyenderparihar/genius-trading-wallah-plugins/actions/workflows/validate.yml)

Add this repository in **AntiGem → Settings → Custom AntiGem Plugins → Repositories**:

```text
Satyenderparihar/genius-trading-wallah-plugins
```

All **9 plugins**, **87 skills**, and **27 live MCP tools** follow the official AntiGem v3 specification (`manifest_version: 3`, `skills/<name>.md` native entry points, sandbox-safe `worker.js`, bespoke SVG + 256×256 PNG icons) **while keeping full `skills/<name>/SKILL.md` compatibility** for Claude Code and Antigravity.

## Included Plugins (9 Plugins · 87 Skills · 27 Live MCP Tools)

| Icon | Plugin | Version | Skills | MCP Tools | Bundled Media | Description |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| <img src="all-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="all-plugin-genius-trading-wallah" /> | [**GTW · AI Productivity & Writing Utilities**](all-plugin-genius-trading-wallah/) (`all-plugin-genius-trading-wallah`) | `v1.5.0` | 3 | — | — | 3 general AI productivity & writing skills by Genius Trading Wallah: AI token compression with Headroom, bilingual (English + Hindi) email & official application drafter, and personal writing voice-profile builder (for emails, LinkedIn, newsletters, blogs & tweets). |
| <img src="android-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="android-plugin-genius-trading-wallah" /> | [**GTW · Android Mini-Apps & Storage Toolkit**](android-plugin-genius-trading-wallah/) (`android-plugin-genius-trading-wallah`) | `v1.3.0` | 3 | — | — | 3 Android & mobile utility skills by Genius Trading Wallah: single-file offline-first HTML5/CSS/JS mini web app builder, Disk Space Analyzer (largest folders/files across mobile & PC drives), and Download Folder Auto-Sorter (safe emoji-folder organization). |
| <img src="pc-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="pc-plugin-genius-trading-wallah" /> | [**GTW · PC Optimizer & Duplicate Finder**](pc-plugin-genius-trading-wallah/) (`pc-plugin-genius-trading-wallah`) | `v1.3.0` | 5 | — | — | 5 PC & cross-device maintenance skills by Genius Trading Wallah: 3-stage SHA-256 duplicate file finder (any device), disk cleaner, RAM booster, system updater, and all-in-one PC Optimizer master launcher. |
| <img src="canva-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="canva-plugin-genius-trading-wallah" /> | [**GTW · Canva Design & Brand Studio**](canva-plugin-genius-trading-wallah/) (`canva-plugin-genius-trading-wallah`) | `v1.2.0` | 10 | — | — | 10 Canva skills by Genius Trading Wallah: brand compliance check, CSV bulk create, bulk quote maker, Canva CLI workflows, design editing, design feedback & implementation, and multi-platform social media resizing. |
| <img src="youtube-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="youtube-plugin-genius-trading-wallah" /> | [**GTW · YouTube Growth, Short-Form & Video-to-Notes**](youtube-plugin-genius-trading-wallah/) (`youtube-plugin-genius-trading-wallah`) | `v1.7.0` | 25 | `7` | — | 25 YouTube & short-form creator skills + 7 live MCP tools: universal video-to-notes guide, SEO optimizer, viral hooks & scripts, competitor outlier analyzer, A/B title/thumbnail linter, YouTube chapter validator, retention/edit CLI tools, yt-dlp research, and Reels/Shorts engines. |
| <img src="video-editors-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="video-editors-plugin-genius-trading-wallah" /> | [**GTW · Video Editors & Post-Production**](video-editors-plugin-genius-trading-wallah/) (`video-editors-plugin-genius-trading-wallah`) | `v1.6.0` | 9 | `6` | 28 SFX + 8 BGM | 9 autonomous video & audio editing skills + 6 live MCP tools + 28 bundled SFX + 8 mood BGM beds: end-to-end raw editor, AI Shorts clipper, drift-free jump-cuts, Devanagari-safe captions, -14 LUFS loudness & ducking, voiceover master, compressor, universal downloader, and watermark cleaner. |
| <img src="video-making-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="video-making-plugin-genius-trading-wallah" /> | [**GTW · Video Making & Animation Studio**](video-making-plugin-genius-trading-wallah/) (`video-making-plugin-genius-trading-wallah`) | `v1.8.0` | 16 | `8` | 28 SFX + 8 BGM, 32 Fonts | 16 video making & animation skills + 8 live MCP tools + 32 static Hindi/English/Nepali fonts + 28 bundled SFX + 8 mood BGM beds: 2D documentary & horror animation, Hindi historical documentary, shadow puppet theatre, evidence board doc, cutout tales, 3D/story shorts, money explainer reels, MoneyPrinter turbo shorts, hybrid tech edits, and unified auto-installer. |
| <img src="image-making-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="image-making-plugin-genius-trading-wallah" /> | [**GTW · Image, Poster, Cover & Thumbnail Studio**](image-making-plugin-genius-trading-wallah/) (`image-making-plugin-genius-trading-wallah`) | `v1.3.0` | 5 | — | — | 5 AI image & visual design skills by Genius Trading Wallah: image-making launcher, img-to-script prompt extractor, universal poster maker, PDF/ebook cover & 3D mockup generator, and programmatic high-CTR YouTube thumbnail director. |
| <img src="skill-creator-repair-installer-plugin/icon.svg" width="28" height="28" alt="skill-creator-repair-installer-plugin" /> | [**GTW · Skill & Plugin Creator Toolkit**](skill-creator-repair-installer-plugin/) (`skill-creator-repair-installer-plugin`) | `v1.3.0` | 11 | `6` | — | 11 developer toolkit skills + 6 live MCP tools: create, validate manifests/frontmatter, scaffold plugins, repair, deduplicate, convert skills to MCP schemas, bump semver, cross-platform test, release, and 1-click install AntiGem & Antigravity skills and plugins. |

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
node scripts/test_mcp_workers.mjs       # Execute & verify all 27 live MCP tools + audio assets
```

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the release checklist. Licensed under the [MIT License](LICENSE).
