---
name: skill-creator
description: Automatically research, generate, validate, and install a complete, self-healing Antigravity Skill (SKILL.md + helper scripts) for any topic, API, or workflow in one shot. Use whenever the user asks to "create a skill", "make a skill", or "skill banao".
---

# ⚡ Skill Creator — Zero-Friction Autopilot (Genius Trading Wallah)

## Core Autopilot Rules
- **Zero Manual Steps**: Never ask the user to create folders, edit YAML, or run commands manually. Do everything end-to-end.
- **Self-Healing Validation**: Automatically validate YAML frontmatter (`---`, `name`, `description`), UTF-8 encoding, and cross-platform paths before finishing.
- **Fast Execution**: Batch file creation and verification into minimal steps.

## Automated Workflow
1. **Parse Intent**: Extract skill name (`kebab-case`), trigger phrases, and required tools/APIs.
2. **Select Target**:
   - Standalone skill: `~/.gemini/config/skills/<skill-name>/SKILL.md`
   - Plugin skill: `<plugin-dir>/skills/<skill-name>/SKILL.md`
3. **Generate `SKILL.md` + Scripts**:
   - Write clean YAML frontmatter (`name`, `description`).
   - Include **Self-Healing & Error Recovery** instructions (auto-detect OS: Windows `python` vs Unix `python3`, auto-fallback if a tool is missing, auto-retry on transient errors).
   - Add any needed helper script inside `scripts/` with cross-platform `pathlib` support.
4. **Auto-Verify**:
   - Parse YAML frontmatter to confirm zero syntax errors.
   - Provide clickable `file:///` links to the created files.

## Usage Examples (English & Hindi)
- **English:** "Run skill creator for me"
- **Hindi / Hinglish:** "Mere liye skill creator chalao"
