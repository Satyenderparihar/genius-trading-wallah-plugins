import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    idx = json.loads((root / "antigem-plugins.json").read_text(encoding="utf-8"))

    rows = [
        "<!-- PLUGIN_MATRIX_START -->",
        "## 📦 Installed Plugins Matrix",
        "",
        "| Plugin | Version | Skills | Path |",
        "| :--- | :---: | :---: | :--- |",
    ]
    for p in idx["plugins"]:
        pdir = root / p["path"]
        name = p.get("name", p["path"])
        ver = p.get("version", "1.0.0")
        skills = [d.name for d in sorted((pdir / "skills").iterdir()) if d.is_dir()]
        rows.append(f"| **{name}** | `v{ver}` | {len(skills)} | `{p['path']}` |")

        ref_file = pdir / "references" / "examples.md"
        if not ref_file.exists():
            ref_lines = [f"# {name} — Examples & References", "", "## Included Skills", ""]
            ref_lines.extend(f"- `{s}`" for s in skills)
            ref_file.write_text("\n".join(ref_lines) + "\n", encoding="utf-8")

        agent_file = pdir / "agents" / "README.md"
        if not agent_file.exists():
            agent_file.write_text(
                f"# {name} — Subagent & Workflow Notes\n\n"
                "Use Progressive Disclosure: load `SKILL.md` first, then `references/examples.md` only when needed.\n",
                encoding="utf-8",
            )

    rows.append("<!-- PLUGIN_MATRIX_END -->")
    matrix_block = "\n".join(rows)

    readme_path = root / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    start_tag = "<!-- PLUGIN_MATRIX_START -->"
    end_tag = "<!-- PLUGIN_MATRIX_END -->"
    if start_tag in readme and end_tag in readme:
        pre = readme.split(start_tag)[0]
        post = readme.split(end_tag)[1]
        readme = pre + matrix_block + post
    else:
        readme = readme.rstrip() + "\n\n" + matrix_block + "\n"

    readme_path.write_text(readme, encoding="utf-8")
    print(f"Updated README.md matrix and Progressive Disclosure docs for {len(idx['plugins'])} plugins!")


if __name__ == "__main__":
    main()
