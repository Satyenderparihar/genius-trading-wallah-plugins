#!/usr/bin/env python3
"""Runs automated self-tests on all 6 GTW Python CLIs and validates templates/, presets/, data/ JSONs."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CLIS = [
    "GTW-video-making-plugin/core/gtw_media.py",
    "GTW-video-editors-plugin/core/gtw_media.py",
    "GTW-pc-plugin/scripts/pc_toolkit.py",
    "GTW-android-plugin/scripts/mobile_toolkit.py",
    "GTW-all-plugin/scripts/gtw_utils.py",
    "GTW-canva-plugin/scripts/canva_tools.py",
]


def main() -> int:
    for rel in CLIS:
        path = ROOT / rel
        if not path.is_file():
            print(f"FAIL: Missing CLI {rel}")
            return 1
        r = subprocess.run([sys.executable, str(path), "self-test"], capture_output=True, text=True)
        if r.returncode != 0:
            print(f"FAIL: {rel} self-test failed:\n{r.stdout}\n{r.stderr}")
            return 1
        print(r.stdout.strip())

    json_count = 0
    for folder_name in ("templates", "presets", "data"):
        for jf in sorted(ROOT.glob(f"*-plugin*/{folder_name}/*.json")):
            json.loads(jf.read_text(encoding="utf-8"))
            json_count += 1
    print(f"PASS: All {len(CLIS)} Python CLIs passed self-test and {json_count} templates/presets/data JSON files are valid!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
