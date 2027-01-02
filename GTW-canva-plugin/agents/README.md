# GTW · Canva Design & Brand Studio — Agent Routing & Progressive Disclosure Guide

## Loading Order (Keep Context Sharp)

1. Read `skills/<skill-name>.md` first via `get_skill` (AntiGem native entry point; `skills/<skill-name>/SKILL.md` for Claude Code / Antigravity).
2. Load targeted playbooks from `references/` only when needed via `get_skill_file`:
   - `references/antigem-workflow.md`
   - `references/examples.md`
3. Execute bundled scripts/templates inside `skills/<skill-name>/` only after preflight checks pass.

## Included Skills (10)

- `canva` (`skills/GTW-canva.md`)
- `canva-brand-check` (`skills/GTW-canva-brand-check.md`)
- `canva-bulk-create` (`skills/GTW-canva-bulk-create.md`)
- `canva-bulk-quote-maker` (`skills/GTW-canva-bulk-quote-maker.md`)
- `canva-cli` (`skills/GTW-canva-cli.md`)
- `canva-design-feedback` (`skills/GTW-canva-design-feedback.md`)
- `canva-edit-design` (`skills/GTW-canva-edit-design.md`)
- `canva-implement-feedback` (`skills/GTW-canva-implement-feedback.md`)
- `canva-plugin` (`skills/GTW-canva-plugin.md`)
- `canva-resize-for-social-media` (`skills/GTW-canva-resize-for-social-media.md`)
