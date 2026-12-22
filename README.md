# Genius Trading Wallah — AntiGem Plugin Repository

[![Validate AntiGem Plugins](https://github.com/Satyenderparihar/genius-trading-wallah-plugins/actions/workflows/validate.yml/badge.svg)](https://github.com/Satyenderparihar/genius-trading-wallah-plugins/actions/workflows/validate.yml)

Add this repository in **AntiGem → Settings → Custom AntiGem Plugins → Repositories**:

```text
Satyenderparihar/genius-trading-wallah-plugins
```

All **9 plugins** and **87 skills** follow the official AntiGem v3 specification (`manifest_version: 3`, `skills/<name>.md` native entry points, bespoke SVG + 256×256 PNG icons) **while keeping full `skills/<name>/SKILL.md` compatibility** for Claude Code and Antigravity.

## Included Plugins (9 Plugins · 87 Skills)

| Icon | Plugin | Version | Skills | Description |
| :---: | :--- | :---: | :---: | :--- |
| <img src="all-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="all-plugin-genius-trading-wallah" /> | [**GTW · AI Productivity & Writing Utilities**](all-plugin-genius-trading-wallah/) (`all-plugin-genius-trading-wallah`) | `v1.4.0` | 3 | 3 general AI productivity & writing skills by Genius Trading Wallah: AI token compression with Headroom, bilingual (English + Hindi) email & official application drafter, and personal writing voice-profile builder (for emails, LinkedIn, newsletters, blogs & tweets). |
| <img src="android-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="android-plugin-genius-trading-wallah" /> | [**GTW · Android Mini-Apps & Storage Toolkit**](android-plugin-genius-trading-wallah/) (`android-plugin-genius-trading-wallah`) | `v1.2.0` | 3 | 3 Android & mobile utility skills by Genius Trading Wallah: single-file offline-first HTML5/CSS/JS mini web app builder, Disk Space Analyzer (largest folders/files across mobile & PC drives), and Download Folder Auto-Sorter (safe emoji-folder organization). |
| <img src="pc-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="pc-plugin-genius-trading-wallah" /> | [**GTW · PC Optimizer & Duplicate Finder**](pc-plugin-genius-trading-wallah/) (`pc-plugin-genius-trading-wallah`) | `v1.2.1` | 5 | 5 PC & cross-device maintenance skills by Genius Trading Wallah: 3-stage SHA-256 duplicate file finder (any device), disk cleaner, RAM booster, system updater, and all-in-one PC Optimizer master launcher. |
| <img src="canva-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="canva-plugin-genius-trading-wallah" /> | [**GTW · Canva Design & Brand Studio**](canva-plugin-genius-trading-wallah/) (`canva-plugin-genius-trading-wallah`) | `v1.1.1` | 10 | 10 Canva skills by Genius Trading Wallah: brand compliance check, CSV bulk create, bulk quote maker, Canva CLI workflows, design editing, design feedback & implementation, and multi-platform social media resizing. |
| <img src="youtube-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="youtube-plugin-genius-trading-wallah" /> | [**GTW · YouTube Growth, Short-Form & Video-to-Notes**](youtube-plugin-genius-trading-wallah/) (`youtube-plugin-genius-trading-wallah`) | `v1.5.0` | 25 | 25 YouTube & short-form creator skills by Genius Trading Wallah: universal video-to-notes guide, SEO optimizer, viral hooks & scripts, competitor spy, A/B title/thumbnail tester, retention/chapters/edit CLI tools, yt-dlp research, and Reels/Shorts engines. |
| <img src="video-editors-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="video-editors-plugin-genius-trading-wallah" /> | [**GTW · Video Editors & Post-Production**](video-editors-plugin-genius-trading-wallah/) (`video-editors-plugin-genius-trading-wallah`) | `v1.4.0` | 9 | 9 autonomous video & audio editing skills by Genius Trading Wallah: end-to-end raw video editor, AI Shorts clipper, auto silence jump-cut, viral captions burner, audio loudness ducking, voiceover master, video compressor, universal downloader, and watermark cleaner. |
| <img src="video-making-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="video-making-plugin-genius-trading-wallah" /> | [**GTW · Video Making & Animation Studio**](video-making-plugin-genius-trading-wallah/) (`video-making-plugin-genius-trading-wallah`) | `v1.6.2` | 16 | 16 video making & animation skills by Genius Trading Wallah: 2D documentary & horror animation, Hindi historical documentary, shadow puppet theatre, evidence board doc, cutout tales, 3D/story shorts, money explainer reels, MoneyPrinter turbo shorts, hybrid tech edits, and unified 25-font + tools auto-installer. |
| <img src="image-making-plugin-genius-trading-wallah/icon.svg" width="28" height="28" alt="image-making-plugin-genius-trading-wallah" /> | [**GTW · Image, Poster, Cover & Thumbnail Studio**](image-making-plugin-genius-trading-wallah/) (`image-making-plugin-genius-trading-wallah`) | `v1.2.0` | 5 | 5 AI image & visual design skills by Genius Trading Wallah: image-making launcher, img-to-script prompt extractor, universal poster maker, PDF/ebook cover & 3D mockup generator, and programmatic high-CTR YouTube thumbnail director. |
| <img src="skill-creator-repair-installer-plugin/icon.svg" width="28" height="28" alt="skill-creator-repair-installer-plugin" /> | [**GTW · Skill & Plugin Creator Toolkit**](skill-creator-repair-installer-plugin/) (`skill-creator-repair-installer-plugin`) | `v1.1.1` | 11 | 11 developer toolkit skills by Genius Trading Wallah: create, auto-generate, validate, repair, deduplicate, convert to MCP, cross-platform test, release, and 1-click install AntiGem & Antigravity skills and plugins. |

## Dual Compatibility Layout

- **AntiGem Mobile / PC:** Loads `manifest.json` (`manifest_version: 3`) + `skills/<skill>.md` directly via `get_skills`, `get_skill`, `get_skill_file`, and `/plu:`.
- **Antigravity / Claude Code:** Uses `skills/<skill>/SKILL.md` + `plugin.json` seamlessly.
- **Full skill index:** See [`skills-index.json`](skills-index.json).

## Maintenance & Validation

```bash
python3 scripts/sync_versions.py        # Sync manifest.json, plugin.json & antigem-plugins.json
python3 scripts/build_skills_index.py   # Rebuild skills-index.json
python3 scripts/update_readme.py        # Regenerate this README.md
python3 scripts/validate_plugins.py     # Run strict AntiGem v3 validation
```

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the release checklist. Licensed under the [MIT License](LICENSE).
