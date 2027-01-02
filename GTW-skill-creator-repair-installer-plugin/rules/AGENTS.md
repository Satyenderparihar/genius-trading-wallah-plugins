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
| Raw video editing, jump-cuts, captions, audio ducking, compression, watermark | `GTW-video-editors-plugin` |
| 2D/3D animation, documentaries, Shorts, Hindi history, shadow puppet, 25 fonts | `GTW-video-making-plugin` |
| YouTube SEO, hooks, viral scripts, chapters, retention, video-to-notes | `GTW-youtube-plugin` |
| Thumbnails, posters, ebook/PDF covers, img-to-script prompts | `GTW-image-making-plugin` |
| Canva brand checks, bulk create, social media resize | `GTW-canva-plugin` |
| Bilingual emails, brand voice profiles, token compression | `GTW-all-plugin` |
| Single-file offline mini web apps, mobile disk/download tools | `GTW-android-plugin` |
| Windows PC optimizer, disk cleaner, RAM booster, SHA-256 duplicate finder | `GTW-pc-plugin` |
| Creating, repairing, testing, converting to MCP, installing skills/plugins | `GTW-skill-creator-repair-installer-plugin` |
