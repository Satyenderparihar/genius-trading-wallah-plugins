#!/usr/bin/env python3
"""Cross-platform Canva CLI & Canva Pro auto-preflight checker (Android/AntiGem, macOS, Windows, Linux).

Never reads, prints, or copies `~/.canva-cli/credentials`.
Never installs packages automatically; prints exact install/login steps instead.

Usage:
  python3 scripts/canva_pro_check.py               # JSON report
  python3 scripts/canva_pro_check.py --pretty      # Human-readable summary
  python3 scripts/canva_pro_check.py --fix-antigem # Apply 1-line AntiGem PREFIX fix in clipboardy if needed
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

PRO_MARKERS = {
    "resize",
    "background_removal",
    "export_png_transparency",
    "brand_template",
    "autofill",
}

OLD_CLIPBOARDY_CHECK = "if (process.env.PREFIX !== '/data/data/com.termux/files/usr') {"
NEW_CLIPBOARDY_CHECK = (
    "if (process.env.PREFIX !== '/data/data/com.termux/files/usr' && !process.env.TERMUX_VERSION) {"
)


def detect_platform() -> str:
    prefix = os.environ.get("PREFIX", "")
    if "ai.antigem" in prefix or os.environ.get("TERMUX_MAIN_PACKAGE_NAME") == "ai.antigem":
        return "android-antigem"
    if "com.termux" in prefix or os.environ.get("TERMUX_VERSION"):
        return "android-termux"
    sysname = platform.system().lower()
    if sysname == "darwin":
        return "macos"
    if sysname == "windows":
        return "windows"
    return sysname or "linux"


def find_clipboardy(canva_bin: str | None) -> Path | None:
    candidates: list[Path] = []
    prefix = os.environ.get("PREFIX")
    if prefix:
        candidates.append(
            Path(prefix) / "lib/node_modules/@canva/cli/node_modules/clipboardy/index.js"
        )
    if canva_bin:
        resolved = Path(canva_bin).resolve()
        for parent in resolved.parents:
            cand = parent / "node_modules/clipboardy/index.js"
            if cand.exists():
                candidates.append(cand)
                break
            cand2 = parent / "lib/node_modules/@canva/cli/node_modules/clipboardy/index.js"
            if cand2.exists():
                candidates.append(cand2)
                break
    for c in candidates:
        if c.exists():
            return c
    return None


def check_or_fix_antigem_patch(plat: str, canva_bin: str | None, fix: bool) -> dict:
    if plat != "android-antigem":
        return {"needed": False, "status": "not_required"}
    cb = find_clipboardy(canva_bin)
    if not cb:
        return {"needed": False, "status": "clipboardy_not_found"}
    text = cb.read_text(encoding="utf-8", errors="replace")
    if NEW_CLIPBOARDY_CHECK in text:
        return {"needed": False, "status": "already_patched", "path": str(cb)}
    if OLD_CLIPBOARDY_CHECK in text:
        if fix:
            cb.write_text(text.replace(OLD_CLIPBOARDY_CHECK, NEW_CLIPBOARDY_CHECK, 1), encoding="utf-8")
            return {"needed": False, "status": "patched_now", "path": str(cb)}
        return {"needed": True, "status": "patch_required", "path": str(cb)}
    return {"needed": False, "status": "custom_or_updated", "path": str(cb)}


def run_cmd(args: list[str], timeout: int = 25) -> tuple[int, str, str]:
    try:
        proc = subprocess.run(
            args,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
        return proc.returncode, proc.stdout.strip(), proc.stderr.strip()
    except subprocess.TimeoutExpired:
        return 124, "", "timeout"
    except OSError as exc:
        return 127, "", str(exc)


def parse_json_output(raw: str) -> dict | None:
    if not raw:
        return None
    start = raw.find("{")
    if start < 0:
        return None
    try:
        return json.loads(raw[start:])
    except json.JSONDecodeError:
        return None


def check_canva(fix_antigem: bool = False, profile: str | None = None) -> dict:
    plat = detect_platform()
    canva_bin = shutil.which("canva")
    result: dict = {
        "platform": plat,
        "installed": bool(canva_bin),
        "cli_version": None,
        "antigem_patch": {"needed": False, "status": "not_checked"},
        "logged_in": False,
        "display_name": None,
        "is_pro": False,
        "capabilities": [],
        "pro_capabilities": [],
        "missing_pro_capabilities": sorted(PRO_MARKERS),
        "next_step": None,
    }

    if not canva_bin:
        result["next_step"] = (
            "Ask user permission, then install: npm install -g @canva/cli@latest (requires Node v24+)."
        )
        return result

    result["antigem_patch"] = check_or_fix_antigem_patch(plat, canva_bin, fix_antigem)
    if result["antigem_patch"].get("needed"):
        result["next_step"] = "Run with --fix-antigem to apply the 1-line AntiGem PREFIX fix in clipboardy."
        return result

    rc, out, err = run_cmd([canva_bin, "--version"])
    if rc == 0 and out:
        result["cli_version"] = out.splitlines()[-1].strip()
    else:
        result["next_step"] = f"canva --version failed (rc={rc}): {err or out}"
        return result

    prof_args = ["--profile", profile] if profile else []

    rc_p, out_p, _ = run_cmd([canva_bin, "api", "users", "profile", *prof_args])
    data_p = parse_json_output(out_p)
    if rc_p == 0 and data_p and data_p.get("ok"):
        result["logged_in"] = True
        result["display_name"] = data_p.get("data", {}).get("profile", {}).get("display_name")
    else:
        login_cmd = "canva login --mode callback" if "android" in plat else "canva login"
        result["next_step"] = (
            f"LOGIN REQUIRED: One-time sign-in to YOUR own Canva account is required "
            f"(this plugin never ships shared credentials). Run: {login_cmd}"
        )
        return result

    rc_c, out_c, err_c = run_cmd([canva_bin, "api", "users", "capabilities", *prof_args])
    data_c = parse_json_output(out_c)
    if rc_c == 0 and data_c and data_c.get("ok"):
        caps = sorted(data_c.get("data", {}).get("capabilities", []))
        pro_caps = sorted(c for c in caps if c in PRO_MARKERS)
        missing = sorted(PRO_MARKERS - set(caps))
        result["capabilities"] = caps
        result["pro_capabilities"] = pro_caps
        result["missing_pro_capabilities"] = missing
        result["is_pro"] = len(pro_caps) >= 3
        result["next_step"] = (
            "READY: Canva Pro active."
            if result["is_pro"]
            else "Logged in, but most Canva Pro capabilities are missing (may be Free plan)."
        )
    else:
        result["next_step"] = f"Could not fetch capabilities (rc={rc_c}): {err_c or out_c}"

    return result


def print_pretty(res: dict) -> None:
    print(f"Platform:     {res['platform']}")
    print(f"Installed:    {res['installed']} (CLI {res['cli_version'] or '-'})")
    print(f"AntiGem Fix:  {res['antigem_patch'].get('status')}")
    print(f"Logged In:    {res['logged_in']} ({res['display_name'] or '-'})")
    print(f"Canva Pro:    {'YES' if res['is_pro'] else 'NO'}")
    print(f"Capabilities: {', '.join(res['capabilities']) or '-'}")
    if res["missing_pro_capabilities"]:
        print(f"Missing Pro:  {', '.join(res['missing_pro_capabilities'])}")
    print(f"Next Step:    {res['next_step']}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Check Canva CLI & Canva Pro status.")
    parser.add_argument("--pretty", action="store_true", help="Human-readable output")
    parser.add_argument(
        "--fix-antigem",
        action="store_true",
        help="Patch clipboardy PREFIX check for AntiGem Android if needed",
    )
    parser.add_argument("--profile", help="Optional named Canva CLI profile")
    args = parser.parse_args()

    res = check_canva(fix_antigem=args.fix_antigem, profile=args.profile)
    if args.pretty:
        print_pretty(res)
    else:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    sys.exit(0 if (res["installed"] and res["logged_in"]) else 1)


if __name__ == "__main__":
    main()
