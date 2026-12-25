#!/usr/bin/env python3
"""Work out the return on one AI workflow in three scenarios.

Usage:
  python3 business_case.py case.json            print the case as markdown
  python3 business_case.py case.json --json     print the numbers as JSON
  python3 business_case.py case.json --draft    run with gaps, and list every gap

Start from assets/case-template.json. Each month:
  items AI handles = volume a month x share AI can take x adoption that month
  value            = hours saved x cost an hour x share of freed hours with a use
                     + (cash a year + errors avoided a year) / 12 x adoption
  cost             = monthly running costs + the time people spend reviewing
One-time costs land before month 1. After month 12, adoption stays at its last value,
and payback is searched for up to month 60. The cash-only lines count cash_year less
one-time and monthly costs, and leave staff time out on both sides.

--draft counts a missing number as zero and a missing ramp as full use from month 1.
Both can flatter the result, so the output says it is incomplete and lists every gap.

Python standard library only.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

HORIZON = 60
# Starting points only. The user agrees them with finance or replaces them in the input.
SCENARIOS = {
    "Worst case": {"value": 0.6, "cost": 1.25, "delay_months": 3},
    "Expected": {"value": 1.0, "cost": 1.0, "delay_months": 0},
    "Best case": {"value": 1.15, "cost": 0.95, "delay_months": 0},
}
NUMBERS = ("volume_month", "minutes_each", "cost_per_hour", "ai_share", "freed_hours_used", "review_minutes_each", "cash_year", "errors_avoided_year")
SHARES = ("ai_share", "freed_hours_used")


def is_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def check(case: dict, full_from_start: bool = False) -> None:
    if not isinstance(case, dict):
        raise ValueError("the input must be an object")
    errors = []
    for field in NUMBERS:
        value = case.get(field)
        if value is None:
            errors.append(f"{field}: missing. Find the number, or enter 0 if it really is zero")
        elif not is_number(value) or value < 0:
            errors.append(f"{field}: must be a number, zero or more")
        elif field in SHARES and value > 1:
            errors.append(f"{field}: must be between 0 and 1")
    for field in ("one_time_costs", "monthly_costs"):
        costs = case.get(field)
        if not isinstance(costs, dict) or not costs:
            errors.append(f"{field}: list at least one cost, with 0 if there is none")
            continue
        errors += [f"{field}, {name}: missing or not a number" for name, v in costs.items() if not is_number(v) or v < 0]
    ramp = case.get("adoption")
    if not isinstance(ramp, list) or len(ramp) != 12 or not all(is_number(a) and 0 <= a <= 1 for a in ramp):
        errors.append("adoption: needs 12 monthly values between 0 and 1")
    elif ramp[0] == 1 and not full_from_start:
        errors.append("adoption: month 1 is at 100%. Nobody starts there, so set a realistic ramp")
    scenarios = case.get("scenarios", SCENARIOS)
    if not isinstance(scenarios, dict) or not scenarios:
        errors.append("scenarios: must be an object with at least one scenario")
    else:
        for name, s in scenarios.items():
            if not isinstance(s, dict) or not all(is_number(s.get(k)) and s[k] >= 0 for k in ("value", "cost", "delay_months")) or s["delay_months"] != int(s["delay_months"]):
                errors.append(f"scenarios, {name}: needs value, cost and a whole number of delay_months, zero or more")
    if errors:
        raise ValueError("\n".join(errors))


def fill_gaps(case: dict) -> tuple[dict, list[str]]:
    """Return a copy that can be run, and a list of everything that was missing."""
    if not isinstance(case, dict):
        raise ValueError("the input must be an object")
    case, gaps = dict(case), []
    for field in NUMBERS:
        if case.get(field) is None:
            case[field] = 0
            gaps.append(field)
    for field in ("one_time_costs", "monthly_costs"):
        costs = case.get(field)
        if costs is None or costs == {}:
            case[field] = {"not_listed": 0}
            gaps.append(field)
        elif isinstance(costs, dict):
            gaps += [f"{field}, {name}" for name, v in costs.items() if v is None]
            case[field] = {name: 0 if v is None else v for name, v in costs.items()}
    ramp = case.get("adoption")
    if ramp is None or (isinstance(ramp, list) and all(a is None for a in ramp)):
        case["adoption"] = [1.0] * 12
        gaps.append("adoption (counted as full use from month 1)")
    return case, gaps


def run(case: dict, value: float = 1.0, cost: float = 1.0, delay_months: int = 0) -> dict:
    ramp = [0.0] * int(delay_months) + [float(a) for a in case["adoption"]]
    ramp += [ramp[-1]] * max(0, HORIZON - len(ramp))
    one_time = sum(case["one_time_costs"].values()) * cost
    running = sum(case["monthly_costs"].values()) * cost
    cumulative, payback, year = -one_time, None, {}
    cash_total, cash_payback = -one_time, None
    gained = spent = freed = 0.0
    for month in range(1, HORIZON + 1):
        adoption = ramp[month - 1]
        items = case["volume_month"] * case["ai_share"] * adoption
        hours = items * case["minutes_each"] / 60 * value
        gain = hours * case["cost_per_hour"] * case["freed_hours_used"]
        cash = case["cash_year"] / 12 * adoption * value
        gain += cash + case["errors_avoided_year"] / 12 * adoption * value
        review = items * case["review_minutes_each"] / 60 * case["cost_per_hour"] * cost
        cumulative += gain - running - review
        cash_total += cash - running
        if cash_payback is None and cash > 0 and cash_total >= 0:
            cash_payback = month
        if month <= 12:
            gained, spent, freed = gained + gain, spent + running + review, freed + hours
        if payback is None and gain > 0 and cumulative >= 0:
            payback = month
        if month == 12:
            total = one_time + spent
            year = {"value": gained, "cost": total, "net": gained - total, "hours_freed": freed,
                    "return": (gained - total) / total if total else None}
            year["cash_net"] = cash_total
    return {**year, "payback_month": payback, "cash_payback_month": cash_payback}


def build(case: dict, full_from_start: bool = False) -> dict:
    check(case, full_from_start)
    return {name: run(case, s["value"], s["cost"], s["delay_months"]) for name, s in case.get("scenarios", SCENARIOS).items()}


def money(x: float) -> str:
    return f"-${abs(x):,.0f}" if round(x) < 0 else f"${abs(x):,.0f}"


def render(case: dict, results: dict, gaps: list[str] | None = None) -> str:
    scenarios = case.get("scenarios", SCENARIOS)
    names = list(results)

    def row(title: str, values: list[str]) -> str:
        return f"| {title} | " + " | ".join(values) + " |"

    def month(key: str) -> list[str]:
        return [f"month {r[key]}" if r[key] else f"not within {HORIZON} months" for r in results.values()]

    back = ["no cost entered" if r["return"] is None else f"{r['return']:.0%}" for r in results.values()]
    lines = [
        row("First 12 months", names), "|---|" + "---|" * len(names),
        row("Value", [money(r["value"]) for r in results.values()]),
        row("Full cost", [money(r["cost"]) for r in results.values()]),
        row("Net", [money(r["net"]) for r in results.values()]),
        row("Return on cost", back), row("Payback", month("payback_month")),
        row("Net, cash only", [money(r["cash_net"]) for r in results.values()]),
        row("Payback, cash only", month("cash_payback_month")),
        row("Hours freed", [f"{r['hours_freed']:,.0f}" for r in results.values()]),
        "", "**What changes between scenarios**", "",
    ]
    lines += [f"- {n}: value at {s['value']:.0%}, costs at {s['cost']:.0%}, start delayed {int(s['delay_months'])} months" for n, s in scenarios.items()]
    lines += ["", f"Only {case['freed_hours_used']:.0%} of freed hours are counted as value, because that is the share with a named use.",
              "Review time is counted as a cost.",
              "The cash-only rows leave out all staff time and mistakes avoided."]
    if gaps:
        lines = ["**Incomplete. Not ready for a decision.** These are missing and counted as zero, unless it says otherwise:", ""] + [f"- {g}" for g in gaps] + [""] + lines
    if "scenarios" not in case:
        lines.append("The scenario settings are starting points. Agree them with finance.")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Work out the return on one AI workflow.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--json", action="store_true", help="print the numbers as JSON")
    parser.add_argument("--draft", action="store_true", help="run with missing numbers and list them")
    args = parser.parse_args()
    gaps: list[str] = []
    try:
        case = json.loads(args.input.read_text(encoding="utf-8"))
        if args.draft:
            case, gaps = fill_gaps(case)
        results = build(case, full_from_start=any(g.startswith("adoption") for g in gaps))
    except (OSError, ValueError) as error:
        print(f"Cannot work out this case:\n{error}", file=sys.stderr)
        return 1
    output = json.dumps({"incomplete": gaps, "scenarios": results}, indent=2) + "\n" if args.json else render(case, results, gaps)
    print(output, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
