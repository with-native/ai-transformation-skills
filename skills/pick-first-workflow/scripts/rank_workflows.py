#!/usr/bin/env python3
"""Price and rank a department's workflows, and put each one in a group.

Usage:
  python3 rank_workflows.py workflows.csv
  python3 rank_workflows.py workflows.csv --value-line 100000 --readiness-line 3.5 --csv ranking.csv

Start from assets/workflows-template.csv. The formulas:
  hours a year  = volume a month x 12 x minutes each / 60
  time value    = hours a year x share AI can take x loaded cost an hour
  risk value    = volume a month x 12 x error rate x cost an error x share prevented
  total a year  = time value + cash a year + risk value
  readiness     = average of the five 1 to 5 scores
  priority      = total a year x readiness / 5

A row missing a number it needs is listed as "not ranked", never filled with a guess.
Python standard library only.
"""
from __future__ import annotations

import argparse
import csv
import math
import sys
from pathlib import Path

SCORES = ("rules", "inputs", "access", "owner_score", "exceptions")
REQUIRED = ("volume_month", "minutes_each", "ai_share", "cost_per_hour") + SCORES
RISK = ("error_rate", "cost_per_error", "share_prevented")
SHARES = ("ai_share", "error_rate", "share_prevented")
COLUMNS = ("workflow", "owner") + REQUIRED[:4] + ("cash_year",) + RISK + SCORES
GROUPS = ("Build now", "Fix access first", "Quick win", "Park")


def whole(x: float) -> int:
    """Round half up, the way a spreadsheet does."""
    return math.floor(x + 0.5)


def number(row: dict, field: str) -> float | None:
    text = str(row.get(field) or "").strip().replace(",", "").replace("$", "")
    if not text:
        return None
    percent = text.endswith("%")
    try:
        value = float(text.rstrip("%"))
    except ValueError:
        raise ValueError(f"{field} is {text!r}, which is not a number") from None
    value = value / 100 if percent else value
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{field} must be zero or more")
    if field in SHARES and value > 1:
        raise ValueError(f"{field} must be between 0 and 1, or a percentage such as 60%")
    if field in SCORES and not 1 <= value <= 5:
        raise ValueError(f"{field} must be a score from 1 to 5")
    return value


def price(row: dict, value_line: float, readiness_line: float) -> dict:
    n = {f: number(row, f) for f in REQUIRED + RISK + ("cash_year",)}
    missing = [f for f in REQUIRED if n[f] is None]
    base = {"workflow": row["workflow"].strip(), "owner": (row.get("owner") or "").strip()}
    if missing:
        return {**base, "missing": missing}
    hours = n["volume_month"] * 12 * n["minutes_each"] / 60
    time_value = hours * n["ai_share"] * n["cost_per_hour"]
    risk_known = all(n[f] is not None for f in RISK)
    risk = n["volume_month"] * 12 * n["error_rate"] * n["cost_per_error"] * n["share_prevented"] if risk_known else 0.0
    total = whole(time_value + (n["cash_year"] or 0) + risk)
    readiness = whole(sum(n[f] for f in SCORES) / 5 * 10) / 10
    high, fast = total >= value_line, readiness >= readiness_line
    group = ("Build now" if fast else "Fix access first") if high else ("Quick win" if fast else "Park")
    left_out = (["cash"] if n["cash_year"] is None else []) + ([] if risk_known else ["errors"])
    return {
        **base, "missing": [], "hours_year": whole(hours), "time_value": whole(time_value),
        "cash_value": whole(n["cash_year"] or 0), "risk_value": whole(risk), "total_year": total,
        "readiness": readiness, "priority": whole(total * readiness / 5), "group": group,
        "left_out": left_out, "low_scores": [f for f in SCORES if n[f] <= 2],
    }


def rank(rows: list[dict], value_line: float = 100_000, readiness_line: float = 3.5) -> tuple[list[dict], list[dict]]:
    priced, errors = [], []
    for line, row in enumerate(rows, 2):
        if not (row.get("workflow") or "").strip():
            errors.append(f"line {line}: missing the workflow name")
            continue
        try:
            priced.append(price(row, value_line, readiness_line))
        except ValueError as error:
            errors.append(f"line {line} ({row['workflow'].strip()}): {error}")
    if errors:
        raise ValueError("\n".join(errors))
    ranked = sorted((r for r in priced if not r["missing"]), key=lambda r: -r["priority"])
    return ranked, [r for r in priced if r["missing"]]


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        absent = [c for c in COLUMNS if c not in (reader.fieldnames or [])]
        if absent:
            raise ValueError(f"the file is missing these columns: {', '.join(absent)}")
        rows = list(reader)
    if any(None in r for r in rows):
        raise ValueError("a row has more values than columns. Put quotes around any value that contains a comma")
    if not rows:
        raise ValueError("the file has no workflows in it")
    return rows


def render(ranked: list[dict], unranked: list[dict], value_line: float, readiness_line: float) -> str:
    lines = [
        "| Rank | Workflow | Owner | Hours a year | Time | Cash | Errors | Total a year | Readiness | Priority | Group |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for i, r in enumerate(ranked, 1):
        cash = "not counted" if "cash" in r["left_out"] else f"${r['cash_value']:,}"
        risk = "not counted" if "errors" in r["left_out"] else f"${r['risk_value']:,}"
        name, owner = (t.replace("|", "\\|") for t in (r["workflow"], r["owner"] or "not named yet"))
        lines.append(f"| {i} | {name} | {owner} | {r['hours_year']:,} | ${r['time_value']:,} | {cash} | {risk} | ${r['total_year']:,} | {r['readiness']:.1f} | {r['priority']:,} | {r['group']} |")
    lines += ["", f"Ranked total: {sum(r['hours_year'] for r in ranked):,} hours and ${sum(r['total_year'] for r in ranked):,} a year. "
              f"High value means ${value_line:,.0f} a year or more. Fast means a readiness score of {readiness_line:g} or more."]
    for group in GROUPS:
        names = [r["workflow"] for r in ranked if r["group"] == group]
        if names:
            lines.append(f"- **{group}:** {'; '.join(names)}")
    fixes = [r for r in ranked if r["low_scores"]]
    if fixes:
        lines += ["", "**Scores of 2 or lower, which are the fix list**", ""]
        lines += [f"- {r['workflow']}: {', '.join(s.replace('_score', '') for s in r['low_scores'])}" for r in fixes]
    if unranked:
        lines += ["", "**Not ranked: numbers still missing**", ""]
        lines += [f"- {r['workflow']}: {', '.join(r['missing'])}" for r in unranked]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Price and rank a department's workflows.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--value-line", type=float, default=100_000, help="dollars a year that count as high value")
    parser.add_argument("--readiness-line", type=float, default=3.5, help="readiness score that counts as fast")
    parser.add_argument("--csv", type=Path, help="also write the ranking to this CSV file")
    args = parser.parse_args()
    try:
        if args.csv and args.csv.resolve() == args.input.resolve():
            raise ValueError("--csv points at the input file. Choose another name")
        ranked, unranked = rank(read(args.input), args.value_line, args.readiness_line)
        if args.csv:
            fields = ["workflow", "owner", "hours_year", "time_value", "cash_value", "risk_value", "total_year", "readiness", "priority", "group"]
            with args.csv.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fields, extrasaction="ignore")
                writer.writeheader()
                writer.writerows(ranked)
    except (OSError, ValueError) as error:
        print(f"Cannot rank these workflows:\n{error}", file=sys.stderr)
        return 1
    print(render(ranked, unranked, args.value_line, args.readiness_line), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
