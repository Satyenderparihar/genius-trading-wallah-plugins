#!/usr/bin/env python3
"""GTW Loop Agent Runner (scripts/loop_agent.py) — zero-dependency checkpointed retry/verify loop.

Subcommands:
  init --goal "..." [--max-iter 5] [--state loop_state.json]
  record --status pass|fail --summary "..." [--error "..."] [--state loop_state.json]
  status [--state loop_state.json]
  run --cmd "<verify>" [--fix-cmd "<fix>"] [--max-iter 3] [--state loop_state.json]
  self-test
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def norm_err(err: str) -> str:
    return " ".join(err.lower().split())[:240]


def load_state(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(path: Path, state: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def init_state(path: Path, goal: str, max_iter: int = 5) -> dict:
    if max_iter < 1 or max_iter > 50:
        raise ValueError("max_iter must be between 1 and 50")
    state = {
        "goal": goal,
        "max_iter": max_iter,
        "status": "running",
        "next_action": "ACT",
        "created_at": now_iso(),
        "updated_at": now_iso(),
        "iterations": [],
    }
    save_state(path, state)
    return state


def record_step(path: Path, status: str, summary: str, error: str = "") -> dict:
    state = load_state(path)
    if state["status"] != "running":
        return state
    it_num = len(state["iterations"]) + 1
    entry = {
        "iter": it_num,
        "status": status,
        "summary": summary,
        "error": error,
        "timestamp": now_iso(),
    }
    state["iterations"].append(entry)
    state["updated_at"] = now_iso()

    if status == "pass":
        state["status"] = "passed"
        state["next_action"] = "DONE"
    else:
        prev = state["iterations"][-2] if len(state["iterations"]) >= 2 else None
        stalled = bool(prev and prev["status"] == "fail" and error and norm_err(prev.get("error", "")) == norm_err(error))
        if stalled:
            state["status"] = "stalled"
            state["next_action"] = "STOP_STALLED"
        elif it_num >= state["max_iter"]:
            state["status"] = "max_iter_reached"
            state["next_action"] = "STOP_MAX_ITER"
        else:
            state["status"] = "running"
            state["next_action"] = "RETRY"

    save_state(path, state)
    return state


def cmd_init(args: argparse.Namespace) -> int:
    print(json.dumps(init_state(Path(args.state), args.goal, args.max_iter), indent=2, ensure_ascii=False))
    return 0


def cmd_record(args: argparse.Namespace) -> int:
    print(json.dumps(record_step(Path(args.state), args.status, args.summary, args.error), indent=2, ensure_ascii=False))
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    p = Path(args.state)
    if not p.is_file():
        raise SystemExit(f"State file not found: {p}")
    print(json.dumps(load_state(p), indent=2, ensure_ascii=False))
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    state_path = Path(args.state)
    init_state(state_path, f"Verify: {args.cmd}", max_iter=args.max_iter)
    for i in range(1, args.max_iter + 1):
        r = subprocess.run(args.cmd, shell=True, capture_output=True, text=True)
        if r.returncode == 0:
            st = record_step(state_path, "pass", f"Verify passed on iteration {i}.")
            print(json.dumps(st, indent=2, ensure_ascii=False))
            return 0
        err = (r.stderr or r.stdout or f"exit code {r.returncode}").strip()
        st = record_step(state_path, "fail", f"Verify failed (rc={r.returncode})", error=err[:500])
        if st["next_action"] != "RETRY":
            print(json.dumps(st, indent=2, ensure_ascii=False))
            return 1
        if args.fix_cmd:
            subprocess.run(args.fix_cmd, shell=True, check=False)
    return 1


def cmd_self_test(_args: argparse.Namespace) -> int:
    with tempfile.TemporaryDirectory() as td:
        # 1. Fail -> Retry -> Pass
        sp1 = Path(td) / "s1.json"
        init_state(sp1, "Demo retry", max_iter=3)
        assert record_step(sp1, "fail", "first try", error="err A")["next_action"] == "RETRY"
        assert record_step(sp1, "pass", "fixed!")["next_action"] == "DONE"

        # 2. Stagnation detector (identical error twice -> STOP_STALLED)
        sp2 = Path(td) / "s2.json"
        init_state(sp2, "Demo stall", max_iter=5)
        assert record_step(sp2, "fail", "try 1", error="SAME ERROR 42")["next_action"] == "RETRY"
        assert record_step(sp2, "fail", "try 2", error="same   error 42")["next_action"] == "STOP_STALLED"

        # 3. Max iteration cap
        sp3 = Path(td) / "s3.json"
        init_state(sp3, "Demo cap", max_iter=2)
        assert record_step(sp3, "fail", "try 1", error="err 1")["next_action"] == "RETRY"
        assert record_step(sp3, "fail", "try 2", error="err 2")["next_action"] == "STOP_MAX_ITER"

        # 4. Real run() loop with fix command turning verify green on iter 2
        flag = Path(td) / "fixed.ok"
        sp4 = Path(td) / "s4.json"
        vcmd = f'{sys.executable} -c "import pathlib,sys; sys.exit(0 if pathlib.Path(r\'{flag}\').exists() else 1)"'
        fcmd = f'{sys.executable} -c "import pathlib; pathlib.Path(r\'{flag}\').write_text(\'ok\')"'
        rc = cmd_run(argparse.Namespace(cmd=vcmd, fix_cmd=fcmd, max_iter=3, state=str(sp4)))
        assert rc == 0 and load_state(sp4)["status"] == "passed" and len(load_state(sp4)["iterations"]) == 2
    print("PASS: loop_agent.py self-test OK")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="GTW Autonomous Loop Agent Runner")
    sub = p.add_subparsers(dest="cmd_name", required=True)

    pi = sub.add_parser("init")
    pi.add_argument("--goal", required=True)
    pi.add_argument("--max-iter", type=int, default=5)
    pi.add_argument("--state", default="loop_state.json")
    pi.set_defaults(func=cmd_init)

    pr = sub.add_parser("record")
    pr.add_argument("--status", choices=["pass", "fail"], required=True)
    pr.add_argument("--summary", required=True)
    pr.add_argument("--error", default="")
    pr.add_argument("--state", default="loop_state.json")
    pr.set_defaults(func=cmd_record)

    ps = sub.add_parser("status")
    ps.add_argument("--state", default="loop_state.json")
    ps.set_defaults(func=cmd_status)

    px = sub.add_parser("run")
    px.add_argument("--cmd", required=True)
    px.add_argument("--fix-cmd", default=None)
    px.add_argument("--max-iter", type=int, default=3)
    px.add_argument("--state", default="loop_state.json")
    px.set_defaults(func=cmd_run)

    sub.add_parser("self-test").set_defaults(func=cmd_self_test)
    args = p.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
