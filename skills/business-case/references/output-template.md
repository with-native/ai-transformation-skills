# Output template

```markdown
# Business case: <workflow>

**The request:** <amount and what it pays for>
**If it goes badly:** <worst-case payback and 12-month net>
**What we expect:** <expected payback and 12-month net>
**In cash alone:** <expected cash-only payback>
**Decision needed from:** <role>, by <date>

## Today

| Measure | Value | Source | Measured or estimated |
|---|---|---|---|

## The return

<output of business_case.py>

## Where the freed hours go

<named use, and who agreed it>

## Full cost

| Cost | One-time | Monthly | Source |
|---|---|---|---|

## Stop rule

If <measure> isn't at <number> by <date>, <role> decides whether to fix it once or stop.

## What this doesn't include

- <benefits or costs that couldn't be measured>
```
