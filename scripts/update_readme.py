import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    idx = json.loads((root / "antigem-plugins.json").read_text(encoding="utf-8"))

    total_skills = 0
    rows = []
    for p in idx["plugins"]:
        pdir = root / p["path"]
        name = p.get("name", p["path"])
        ver = p.get("version", "1.0.0")
        desc = p.get("description", "")
        icon = p.get("icon", "icon.svg")
        skills = sorted(f.stem for f in (pdir / "skills").glob("*.md"))
        total_skills += len(skills)
        rows.append(
            f"| <img src=\"{p['path']}/{icon}\" width=\"28\" height=\"28\" alt=\"{p['id']}\" /> "
            f"| [**{name}**]({p['path']}/) (`{p['id']}`) | `v{ver}` | {len(skills)} | {desc} |"
        )

    readme = f"""# Genius Trading Wallah — AntiGem Plugin Repository

[![Validate AntiGem Plugins](https://github.com/Satyenderparihar/genius-trading-wallah-plugins/actions/workflows/validate.yml/badge.svg)](https://github.com/Satyenderparihar/genius-trading-wallah-plugins/actions/workflows/validate.yml)

Add this repository in **AntiGem → Settings → Custom AntiGem Plugins → Repositories**:

```text
Satyenderparihar/genius-trading-wallah-plugins
```

All **{len(idx['plugins'])} plugins** and **{total_skills} skills** follow the official AntiGem v3 specification (`manifest_version: 3`, `skills/<name>.md` native entry points, bespoke SVG + 256×256 PNG icons) **while keeping full `skills/<name>/SKILL.md` compatibility** for Claude Code and Antigravity.

## Included Plugins ({len(idx['plugins'])} Plugins · {total_skills} Skills)

| Icon | Plugin | Version | Skills | Description |
| :---: | :--- | :---: | :---: | :--- |
""" + "\n".join(rows) + """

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
"""
    (root / "README.md").write_text(readme, encoding="utf-8")
    print(f"Updated README.md for {len(idx['plugins'])} plugins and {total_skills} skills!")


if __name__ == "__main__":
    main()
