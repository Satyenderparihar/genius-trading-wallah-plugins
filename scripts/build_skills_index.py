import json
from pathlib import Path


def parse_frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    meta: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    idx = json.loads((root / "antigem-plugins.json").read_text(encoding="utf-8"))
    skills = []
    for p in idx["plugins"]:
        pdir = root / p["path"]
        for sk in sorted((pdir / "skills").glob("*/SKILL.md")):
            fm = parse_frontmatter(sk.read_text(encoding="utf-8", errors="replace"))
            skills.append({
                "name": fm.get("name", sk.parent.name),
                "description": fm.get("description", ""),
                "plugin": p["path"],
                "path": f"{p['path']}/skills/{sk.parent.name}/SKILL.md",
            })
    out = root / "skills-index.json"
    out.write_text(json.dumps({"total": len(skills), "skills": skills}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Generated skills-index.json with {len(skills)} skills!")


if __name__ == "__main__":
    main()
