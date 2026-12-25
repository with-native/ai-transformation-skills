#!/usr/bin/env python3
"""Turn a list of process steps into a map: elapsed time, waits, handoffs and rework.

Usage:
  python3 analyze_process.py steps.json            print the map as markdown
  python3 analyze_process.py steps.json --json     print the numbers as JSON

Input:
  {"process": "Invoice mismatches",
   "steps": [{"name": "Find the purchase order", "owner": "AP clerk", "system": "ERP",
              "type": "work", "time": "10m"}, ...]}

type is work, wait or rework. time is a number of minutes, or text such as "45m",
"3h" or "2d" (a working day is 8 hours). Use null when nobody knows the time yet:
the step stays on the map and the totals say what is missing.

Python standard library only. Adapted from the process-mapper scripts by Alireza
Rezvani (MIT). See THIRD_PARTY_NOTICES.md for what changed.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

TYPES = ("work", "wait", "rework")
UNIT = {"m": 1, "h": 60, "d": 480}


def parse_time(value) -> float | None:
    """Minutes from a number or from text such as 45m, 3h or 2d. None means not known yet."""
    if value is None or (isinstance(value, str) and not value.strip()):
        return None
    if isinstance(value, bool):
        raise ValueError(f"cannot read the time {value!r}")
    if isinstance(value, (int, float)):
        minutes = float(value)
    else:
        match = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*([mhd]?)\s*", value.lower())
        if not match:
            raise ValueError(f"cannot read the time {value!r}: use 45m, 3h or 2d")
        minutes = float(match.group(1)) * UNIT[match.group(2) or "m"]
    if not math.isfinite(minutes) or minutes < 0:
        raise ValueError(f"the time {value!r} must be zero or more")
    return minutes


def show(minutes: float | None) -> str:
    if minutes is None:
        return "not known yet"
    if minutes >= 480:
        return f"{minutes / 480:.1f} working days"
    if minutes >= 60:
        return f"{minutes / 60:.1f} hours"
    return f"{minutes:.0f} min"


def analyze(data: dict) -> dict:
    if not isinstance(data, dict) or not isinstance(data.get("steps"), list) or not data["steps"]:
        raise ValueError("the input needs a 'steps' list with at least one step")
    steps, errors = [], []
    for number, raw in enumerate(data["steps"], 1):
        if not isinstance(raw, dict):
            errors.append(f"step {number}: must be an object")
            continue
        for field in ("name", "owner"):
            if not str(raw.get(field) or "").strip():
                errors.append(f"step {number}: missing {field}")
        if raw.get("type") not in TYPES:
            errors.append(f"step {number}: type must be work, wait or rework")
        try:
            minutes = parse_time(raw.get("time"))
        except ValueError as error:
            errors.append(f"step {number}: {error}")
            minutes = None
        steps.append({
            "number": number, "name": str(raw.get("name") or "").strip(), "owner": str(raw.get("owner") or "").strip(),
            "system": str(raw.get("system") or "").strip(), "type": raw.get("type"), "minutes": minutes,
        })
    if errors:
        raise ValueError("\n".join(errors))

    known = [s for s in steps if s["minutes"] is not None]
    total = sum(s["minutes"] for s in known)
    by_type = {t: sum(s["minutes"] for s in known if s["type"] == t) for t in TYPES}
    handoffs = [
        {"from": a["owner"], "to": b["owner"], "at_step": b["number"]}
        for a, b in zip(steps, steps[1:]) if a["owner"].lower() != b["owner"].lower()
    ]
    return {
        "process": str(data.get("process") or "Untitled process"),
        "steps": steps,
        "elapsed_minutes": total,
        "work_minutes": by_type["work"],
        "wait_minutes": by_type["wait"],
        "rework_minutes": by_type["rework"],
        "complete": len(known) == len(steps),
        "missing_times": [s["number"] for s in steps if s["minutes"] is None],
        "handoffs": handoffs,
        "systems": sorted({s["system"] for s in steps if s["system"]}),
        "longest_waits": sorted((s for s in known if s["type"] == "wait"), key=lambda s: -s["minutes"])[:3],
    }


def cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def label(text: str) -> str:
    return text.replace('"', "'").replace("\n", " ")


def render(result: dict) -> str:
    total = result["elapsed_minutes"]

    def share(minutes: float) -> str:
        return f" ({minutes / total:.0%})" if total else ""

    partial = "" if result["complete"] else " so far"
    lines = [
        f"## {result['process']}", "",
        f"- **Start to finish:** {show(total)}{partial}",
        f"- **Hands-on work:** {show(result['work_minutes'])}{share(result['work_minutes'])}",
        f"- **Waiting:** {show(result['wait_minutes'])}{share(result['wait_minutes'])}",
        f"- **Rework:** {show(result['rework_minutes'])}{share(result['rework_minutes'])}",
        f"- **Handoffs between people:** {len(result['handoffs'])}",
        f"- **Systems touched:** {len(result['systems'])}" + (f" ({', '.join(result['systems'])})" if result["systems"] else ""),
    ]
    if not result["complete"]:
        numbers = ", ".join(str(n) for n in result["missing_times"])
        lines += ["", f"**Not complete:** nobody has given a time for step {numbers}. The totals and shares leave those steps out."]
    lines += ["", "| # | Step | Who | System | Type | Time |", "|---|---|---|---|---|---|"]
    for s in result["steps"]:
        lines.append(f"| {s['number']} | {cell(s['name'])} | {cell(s['owner'])} | {cell(s['system']) or '-'} | {s['type']} | {show(s['minutes'])} |")
    if result["longest_waits"]:
        lines += ["", "**Longest waits**", ""]
        lines += [f"{i}. {s['name']}: {show(s['minutes'])}{share(s['minutes'])}" for i, s in enumerate(result["longest_waits"], 1)]
    lines += ["", "```mermaid", "flowchart LR"]
    for s in result["steps"]:
        left, right = {"work": ("[", "]"), "wait": ("([", "])"), "rework": ("{{", "}}")}[s["type"]]
        lines.append(f"  s{s['number']}{left}\"{label(s['name'])}<br/>{label(s['owner'])}, {show(s['minutes'])}\"{right}")
    lines += [f"  s{a['number']} --> s{b['number']}" for a, b in zip(result["steps"], result["steps"][1:])]
    return "\n".join(lines + ["```", ""])


def main() -> int:
    parser = argparse.ArgumentParser(description="Map a process: elapsed time, waits, handoffs and rework.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--json", action="store_true", help="print the numbers as JSON")
    args = parser.parse_args()
    try:
        result = analyze(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        print(f"Cannot map this process:\n{error}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2) if args.json else render(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
