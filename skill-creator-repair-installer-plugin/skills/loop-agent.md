---
name: "loop-agent"
description: "Autonomous closed-loop self-healing agent protocol (Plan -> Act -> Verify -> Diagnose -> Fix -> Repeat) with max-iteration cap, identical-error stagnation detection, checkpointed state, and safe verification gates."
---

# GTW Autonomous Loop Agent (`loop-agent`)

Run multi-step tasks reliably until every verification gate passes — **never stopping on the first fixable error, and never looping blindly forever.**

## 1. The 6-Stage Loop

```text
GOAL → PLAN → ACT → VERIFY (Objective Gate)
                       ├── PASS → STOP & DELIVER (summary + clickable links)
                       └── FAIL → DIAGNOSE → FIX → RETRY (until max_iter or stalled)
```

## 2. Hard Safety Guardrails

1. **Max Iteration Cap:** Default `max_iter = 5` (never infinite!).
2. **Stagnation Detector:** If the **exact same normalized error** appears **2 times in a row**, STOP immediately as `STALLED` and escalate cleanly with root cause + options.
3. **Checkpoint State:** Save every iteration in `loop_state.json` (or via MCP `gtw_dev_loop_start` / `gtw_dev_loop_step`) so interrupted runs can resume.
4. **Destructive-Action Gate:** Pause and ask before deleting user data, pushing to protected branches, overwriting raw originals, or spending paid credits.
5. **Objective Verification Only:** Always verify using real exit codes/checks (`ffprobe`, `ebur128`, `validate_plugins.py`, `test_mcp_workers.mjs`, `self-test`, `contact_sheet.jpg`) — never assume a step succeeded.

## 3. Runnable Python CLI (`scripts/loop_agent.py`)

```bash
# 1. Start a persistent loop session
python3 skills/loop-agent/scripts/loop_agent.py init --goal "Render & verify Shorts MP4" --max-iter 5

# 2. Record each attempt (with automatic stagnation & max-iter guard)
python3 skills/loop-agent/scripts/loop_agent.py record --status fail --summary "LUFS too low" --error "I=-19.4 LUFS"
python3 skills/loop-agent/scripts/loop_agent.py record --status pass --summary "All 12 QA gates passed"

# 3. Inspect progress / verdict
python3 skills/loop-agent/scripts/loop_agent.py status

# 4. Run real verify -> fix -> retry command loop
python3 skills/loop-agent/scripts/loop_agent.py run --cmd "python3 scripts/validate_plugins.py" --fix-cmd "python3 scripts/sync_versions.py" --max-iter 3
```

## 4. Live AntiGem MCP Tools (in `skill-creator-repair-installer-plugin`)

- `gtw_dev_loop_start` — create a loop session stored in `chrome.storage.local`
- `gtw_dev_loop_step` — log an attempt and get exact next directive (`DONE`, `RETRY`, `STOP_STALLED`, `STOP_MAX_ITER`)
- `gtw_dev_loop_status` — inspect saved loop sessions & full attempt history

## 5. Final Loop Report Format

Always end every loop with:
- **Final Verdict:** `PASS` / `STALLED` / `MAX_ITER` / `BLOCKED`
- **Iterations Used:** `k / max_iter`
- **What Passed / What Changed** (exact files, metrics, links)
- **Open Blocker** (if not `PASS`) + recommended next action

---

## Bundled Detail Files (`loop-agent/`)

Use `get_skill_file` (or read relative to this skill folder) when a task needs these resources:

- `scripts/loop_agent.py`
