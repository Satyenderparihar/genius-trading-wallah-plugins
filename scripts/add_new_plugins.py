import json
import shutil
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    idx_path = root / "antigem-plugins.json"
    idx = json.loads(idx_path.read_text(encoding="utf-8"))
    sample_png = root / "all-plugin-genius-trading-wallah" / "icon.png"

    new_plugins = [
        {
            "path": "trend-intelligence-plugin-genius-trading-wallah",
            "name": "Trend Intelligence Plugin (Genius Trading Wallah)",
            "category": "research",
            "tags": ["trends", "reddit", "youtube", "research"],
            "skills": {
                "last30days-trend-scanner": "Scan Reddit, YouTube, X, and Hacker News over the last 30 days for viral topics and sentiment.",
                "viral-idea-validator": "Validate content or product ideas against real community signals and search demand.",
            },
        },
        {
            "path": "dev-superpowers-plugin-genius-trading-wallah",
            "name": "Dev Superpowers Plugin (Genius Trading Wallah)",
            "category": "devtools",
            "tags": ["git", "code-review", "simplify", "tdd"],
            "skills": {
                "smart-commit-pr": "Analyze git diff, stage changes, and generate clean conventional commits and PR reviews.",
                "code-simplifier": "Refactor complex code to reduce nesting, duplication, and cyclomatic complexity.",
                "grill-my-plan": "Stress-test any architecture or feature plan with tough edge-case questions before coding.",
            },
        },
        {
            "path": "live-docs-scraper-plugin-genius-trading-wallah",
            "name": "Live Docs & Scraper Plugin (Genius Trading Wallah)",
            "category": "devtools",
            "tags": ["docs", "context7", "firecrawl", "scraping"],
            "skills": {
                "live-docs-fetcher": "Fetch up-to-date library documentation and API references to prevent outdated code.",
                "web-to-markdown-scraper": "Convert any documentation URL or web page into clean, structured Markdown.",
            },
        },
        {
            "path": "browser-automation-plugin-genius-trading-wallah",
            "name": "Browser Automation Plugin (Genius Trading Wallah)",
            "category": "testing",
            "tags": ["playwright", "devtools", "e2e", "browser"],
            "skills": {
                "playwright-e2e-runner": "Automate browser navigation, form filling, screenshots, and end-to-end UI tests.",
                "devtools-inspector": "Inspect console errors, network requests, and DOM performance in live browser sessions.",
            },
        },
        {
            "path": "safety-governance-plugin-genius-trading-wallah",
            "name": "Safety & Governance Plugin (Genius Trading Wallah)",
            "category": "security",
            "tags": ["safety", "guardrails", "audit", "zero-deletion"],
            "skills": {
                "command-guardrail": "Block destructive shell commands and enforce zero-deletion and backup-first policies.",
                "session-audit-logger": "Generate clean audit trails of file changes, commands, and verification results.",
            },
        },
    ]

    existing_paths = {p["path"] for p in idx["plugins"]}

    for np in new_plugins:
        pdir = root / np["path"]
        for sub in ("skills", "rules", "references", "assets", "agents"):
            (pdir / sub).mkdir(parents=True, exist_ok=True)
        (pdir / "assets" / ".gitkeep").write_text("", encoding="utf-8")

        manifest = {"name": np["name"], "version": "1.0.0", "description": f"{np['name']} for Antigravity & AntiGem."}
        (pdir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        (pdir / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        (pdir / "CHANGELOG.md").write_text("# Changelog\n\n## v1.0.0\n- Initial release.\n", encoding="utf-8")
        (pdir / "rules" / "AGENTS.md").write_text(
            f"# {np['name']} Rules\n\n- Follow Progressive Disclosure (`SKILL.md` -> `references/examples.md`).\n",
            encoding="utf-8",
        )
        (pdir / "agents" / "README.md").write_text(
            f"# {np['name']} — Subagent Notes\n\nLoad `SKILL.md` first, then `references/examples.md` only when needed.\n",
            encoding="utf-8",
        )

        initials = "".join(w[0].upper() for w in np["path"].split("-")[:2])
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">'
            '<rect width="128" height="128" rx="24" fill="#111827"/>'
            f'<text x="64" y="78" font-family="sans-serif" font-size="48" font-weight="bold" fill="#38bdf8" text-anchor="middle">{initials}</text>'
            "</svg>\n"
        )
        (pdir / "icon.svg").write_text(svg, encoding="utf-8")
        if sample_png.exists() and not (pdir / "icon.png").exists():
            shutil.copy2(sample_png, pdir / "icon.png")

        ref_lines = [f"# {np['name']} — Examples & References", "", "## Included Skills", ""]
        for sname, sdesc in np["skills"].items():
            sdir = pdir / "skills" / sname
            sdir.mkdir(parents=True, exist_ok=True)
            (sdir / "SKILL.md").write_text(
                f"---\nname: {sname}\ndescription: {sdesc}\n---\n\n# {sname}\n\n{sdesc}\n",
                encoding="utf-8",
            )
            ref_lines.append(f"- `{sname}`: {sdesc}")
        (pdir / "references" / "examples.md").write_text("\n".join(ref_lines) + "\n", encoding="utf-8")

        if np["path"] not in existing_paths:
            idx["plugins"].append({
                "name": np["name"],
                "path": np["path"],
                "version": "1.0.0",
                "category": np["category"],
                "tags": np["tags"],
            })

    idx_path.write_text(json.dumps(idx, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Scaffolded 5 new plugins! Total plugins: {len(idx['plugins'])}")


if __name__ == "__main__":
    main()
