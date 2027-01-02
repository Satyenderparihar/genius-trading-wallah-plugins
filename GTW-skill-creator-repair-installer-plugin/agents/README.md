# GTW · Skill & Plugin Creator Toolkit — Agent Routing & Progressive Disclosure Guide

## Loading Order (Keep Context Sharp)

1. Read `skills/<skill-name>.md` first via `get_skill` (AntiGem native entry point; `skills/<skill-name>/SKILL.md` for Claude Code / Antigravity).
2. Load targeted playbooks from `references/` only when needed via `get_skill_file`:
   - `references/antigem-spec-checklist.md`
   - `references/examples.md`
3. Execute bundled scripts/templates inside `skills/<skill-name>/` only after preflight checks pass.

## Included Skills (11)

- `plu` (`skills/GTW-plu.md`)
- `plugin-creator` (`skills/GTW-plugin-creator.md`)
- `plugin-cross-platform-tester` (`skills/GTW-plugin-cross-platform-tester.md`)
- `plugin-version-releaser` (`skills/GTW-plugin-version-releaser.md`)
- `skill-creator-autometically` (`skills/GTW-skill-creator-autometically.md`)
- `skill-creator-plugin` (`skills/GTW-skill-creator-plugin.md`)
- `skill-duplicate-merger` (`skills/GTW-skill-duplicate-merger.md`)
- `skill-installer` (`skills/GTW-skill-installer.md`)
- `skill-plugin-creator-repair-installer` (`skills/GTW-skill-plugin-creator-repair-installer.md`)
- `skill-repair` (`skills/GTW-skill-repair.md`)
- `skill-to-mcp-converter` (`skills/GTW-skill-to-mcp-converter.md`)
