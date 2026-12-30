# Changelog — canva-plugin-genius-trading-wallah

## v1.5.2
- Clarified mandatory one-time per-user Canva login prompt in `scripts/canva_pro_check.py` and `rules/AGENTS.md` (public plugin never shares credentials; new users always sign in to their own Canva account).

## v1.5.1
- Added cross-platform `scripts/canva_pro_check.py` (Android/AntiGem, macOS, Windows, Linux) to auto-verify Canva CLI install, apply the 1-line AntiGem `clipboardy` `PREFIX` patch (`--fix-antigem`), confirm login, and detect active **Canva Pro** capabilities.
- Added automatic Canva Pro preflight rule to `rules/AGENTS.md`.

## v1.5.0
- Added 8 official Canva skills from `canva-sdks/canva-skills` with AntiGem Canva Pro CLI (`canva api`) adapter notes: `canva-agent-guide`, `canva-autofill`, `canva-create-flyer`, `canva-instagram-post`, `canva-product-ad`, `canva-social-media-campaign`, `canva-template-autofill-setup`, `canva-thumbnail-maker` (10 → 18 skills).

## v1.4.0
- Added portable `scripts/canva_tools.py` CLI (`validate-csv`, `check-brand`, `resize-specs`, `self-test`).

## v1.3.0
- Added **6 real working AntiGem MCP tools** (`worker.js`): brand kit save/get (`chrome.storage.local`), RGB brand compliance checker, social media resize specs, bulk CSV validator, and plugin status.

## v1.2.0
- Upgraded `rules/AGENTS.md` (fixed stale 7-skill list → all 10 live skills), `agents/README.md`, and added `references/antigem-workflow.md`.

## v1.1.1
- Updated stale `canva-plugin` launcher count (7 → 10 skills) and removed redundant `.gitkeep` files.

## v1.1.0
- Upgraded to AntiGem v3 standard (`manifest_version: 3`, `skills/*.md` native entries for all 10 Canva skills, synced `plugin.json` & `antigem-plugins.json`, and added bespoke SVG + 256×256 PNG icons).

## v1.0.0
- Initial AntiGem repository structure with 10 skills.
