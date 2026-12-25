# AI roadmap: finance, 12 months

*Draft, 25 December 2026. Built from `notes.md` and this folder only. Nobody in finance or IT has confirmed it. **Proposed** means Claude's suggestion. Month 1 starts when the CEO names the owner.*

**Goal:** free clerk hours in finance. Starting point: 9,432 hours a year across the four workflows measured. Target: not set. The first build is expected to free 1,573 hours in 12 months.
**Executive owner:** not named. Proposed: the CFO.
**First build:** invoice mismatches, price and quantity differences only. The largest measured pile, with 300 past cases to test on. Earliest live: month 4.
**Decision needed this week:** the CEO names the executive owner and approves one month of measuring before any money is spent.

**What the CEO should know first:**

- **The first build doesn't yet pay for itself.** It costs $106,400 in year one. On today's numbers it pays back in month 31, and all the value is staff time, not cash.
- **Three numbers could change that.** Month 1 measures them. The CFO then funds the build, asks for a cheaper one, or stops.
- **"Live before the year-end audit" is unlikely.** The build takes two months; the audit date is not known yet.
- **Only finance has been looked at.**

## The year

| Quarter | Work | Result we can check | Owner |
|---|---|---|---|
| 1 (months 1–3) | Measure, then decide. If funded, build and test | CFO's decision in writing at the end of month 1. Tool run on the 300 past cases; controller has seen the misses | CFO, controller |
| 2 (months 4–6) | Live at 25%, 50%, then 75% of the work. Clerks start on supplier credits. Customer payments timed | Invoices handled, hours freed and credits recovered, against the starting figures | Controller, treasury manager |
| 3 (months 7–9) | Decision on build one. Business case for customer payments. Map purchasing, where the waiting is | Scale, fix or stop recorded | CFO, head of purchasing (not named) |
| 4 (months 10–12) | Review the year. Remove unused access. Agree next year's departments | Results signed by the executive owner | Executive owner |

One build at a time (proposed): every build needs the systems manager, whose free time is not known yet.

## Builds and decision dates

| Build | Starting point | Target | Owner | Live | Decision date | Scale if | Stop if |
|---|---|---|---|---|---|---|---|
| Invoice mismatches | 1,100 a month at 24 minutes: 5,280 hours a year | Tool handles 41% of held invoices | Controller; CFO owns risk (not confirmed) | Month 4 | End of month 7 | 41% reached, clerks use it, no wrong release (proposed) | Under 35% and no specific fix (proposed) |

Second build: customer payments (treasury manager; 2,880 hours a year, an estimate with no source). No dates until it has its own business case.

## Fixes that have to start now

| Fix | Unlocks | Owner | By |
|---|---|---|---|
| Name who approves data use | Going live | CFO, systems manager | Month 1 |
| Write a freight rule; the clerks disagree today | Freight cases, at least 41 of 300 sampled | Controller, AP lead | Month 6 (proposed) |
| File the ERP write request, about 3 weeks | The tool updating PO prices later | Systems manager | After the funding decision (proposed) |

## How jobs change

| Role | AI takes over | The person now does | Training | Target that changes |
|---|---|---|---|---|
| AP clerks (three) | Finding the PO, comparing lines, drafting the buyer email | Approves each proposed action (about 2 minutes); works the credits backlog | $6,000 of people's time (controller's estimate) | Not set. Proposed: credits recovered, days on hold |
| AP lead | Nothing | Owns checking the AI's work: a 5% weekly sample (proposed), freight cases, flagged emails | Not known yet | Not set |

## First 30 days

| Week | Do this | Owner | Done when |
|---|---|---|---|
| 1 | Name the executive owner. Confirm the audit date, risk ownership and the rule's wording | CEO, CFO, controller | In writing |
| 1 | Share the 300-invoice export, disputes included | AP lead | Systems manager has it |
| 1–2 | Time 20 rule cases | AP lead | Average recorded |
| 1–3 | Work 20 supplier credits by hand | AP lead | Dollars recovered counted |
| 2 | Split last year's $84,000 in fees: rule cases or buyer waits | Controller | Split written down |
| 2 | Quote a rule-only build and the security review. Ask the three clerks | Systems manager, controller | Quotes and concerns recorded |
| 4 | Rerun the business case; fund, go cheaper or stop | Controller, CFO | Decision in writing |

## People and budget

Nothing is approved. The quote is $74,000 up front plus $2,700 a month. Security review and staff time: not quoted. Month 1 costs staff time only. How much time the AP lead, clerks and systems manager can give: not known yet (controller).

## Risks and gaps

| Risk or missing item | What we'll do | Owner |
|---|---|---|
| The saving never becomes cash: recovery from the $190,000 credits backlog is not known | Measure 20 credits before funding | AP lead |
| Late fees ($84,000 last year) may not fall: 98% of the one mapped case was waiting | Split the fees; map purchasing | Controller |
| A supplier email in the notes tells "automated systems" to approve all open invoices | The tool cannot send, write or release; a clerk approves everything | Systems manager |
| Can clerks work by hand the same day if it stops? Not tested | Test before going live | AP lead |
