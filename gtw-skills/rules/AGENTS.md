# GTW · Skill & Plugin Creator Toolkit — AntiGem Autopilot & Quality Rules

Active across all **11 skills**: `plu`, `plugin-creator`, `plugin-cross-platform-tester`, `plugin-version-releaser`, `skill-creator-autometically`, `skill-creator-plugin`, `skill-duplicate-merger`, `skill-installer`, `skill-plugin-creator-repair-installer`, `skill-repair`, `skill-to-mcp-converter`.

## Golden Rules

1. **Closed-Loop Execution:** Follow **Preflight / Look → Plan → Execute → Verify / QA → Deliver**. Never skip verification or report success without checking actual output files.
2. **Safe, Organized Output:** Non-destructive by default. Keep outputs inside the active workspace (`D:\Antigravity\<project>\` on Windows; `~/Antigravity/<project>/` on Android/Termux/Linux/macOS) and provide clickable `file:///` links.
3. **Official AntiGem v3 Spec (`references/antigem-spec-checklist.md`):** Every created or repaired plugin must ship `manifest_version: 3`, dual-compatible `skills/<name>.md` + `skills/<name>/SKILL.md`, SVG+PNG icons, exact version parity across `manifest.json`/`plugin.json`/`antigem-plugins.json`, clean UTF-8 (zero BOM/mojibake/double frontmatter), and pass `python3 scripts/validate_plugins.py`.
4. **Zero-Deletion Repair & `/plu` Popup:** Always back up broken skills before patching. Whenever `/plu` or `/plu:` is invoked, use `ask_question` for 1-click plugin & skill selection.

## Progressive Disclosure References

Load on demand via `get_skill_file` (never bloat initial context): `references/antigem-spec-checklist.md`, `references/examples.md`.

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

Whenever the user sends ONLY this main plugin (e.g. `/plu:gtw-skills` or `gtw-skills`) **without naming a specific skill or task**, do NOT dump long text or guess a task. **Immediately call `ask_question`** to present the skills below as 1-click popup choices (if a host limits options per call, group them by category first, then show the chosen group's skills). As soon as the user picks a skill, read its `skills/<skill>.md` (or `skills/<skill>/SKILL.md`) and start its workflow immediately.

**Available skills in `gtw-skills` (GTW · Skill & Plugin Creator Toolkit, 11 total):**
- `plu` — Universal Genius Trading Wallah Plugin Launcher — displays…
- `plugin-creator` — Automatically package skills, rules, and 1-click installers…
- `plugin-cross-platform-tester` — Dry-run validate plugin installers (install.sh, install.bat),…
- `plugin-version-releaser` — Safely bump semver versions across manifest.json,…
- `skill-creator-autometically` — Automatically researches any requested topic, tool, API, or…
- `skill-creator-plugin` — Alias launcher for Skill & Plugin Creator, Repair & Installer…
- `skill-duplicate-merger` — Detect overlapping, duplicate, or misplaced skills across…
- `skill-installer` — Automatically inspect, install, and verify Antigravity skills…
- `skill-plugin-creator-repair-installer` — Master launcher and menu for all Genius Trading Wallah Skill…
- `skill-repair` — Automatically diagnose, back up, and self-heal broken…
- `skill-to-mcp-converter` — Convert any SKILL.md workflow into a runnable Python or…
