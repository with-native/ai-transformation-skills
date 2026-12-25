# Business case: invoice mismatches

*Draft, 25 December 2026. Built from `notes.md` and the `ai-transformation` folder only. Nobody in finance or IT has confirmed it. Figures come from `business_case.py` on `case-invoice-mismatches.json`.*

**Short answer:** not on the numbers we can confirm today.

**The request:** $74,000 up front ($68,000 build, $6,000 training) plus $2,700 a month to run. $106,400 in year one, before review time.
**If it goes badly:** no payback within five years. Down $116,004 after 12 months.
**What we expect:** payback in month 31. Down $55,945 after 12 months.
**In cash alone:** no payback within five years. No cash saving is confirmed.
**Decision needed from:** CFO. Date not set: the audit date is not known yet (controller).

**Recommendation:** don't approve the $74,000 yet. Spend two to four weeks measuring the three numbers under "What would change the answer".

## Today

| Measure | Value | Source | Measured or estimated |
|---|---|---|---|
| Mismatches a month | 1,100 | ERP report, three-month average. The controller said 1,500 | Measured |
| Minutes each | 24 | AP lead timed eight | Measured, small sample |
| Loaded cost an hour | $52 | Agreed by finance | Agreed |
| Share AI can handle | 48% | Proposed by Claude: 6 in 10 follow the written rule (AP lead), less the 62 of 300 sampled with no PO, a duplicate or a blank freight code | Proposed |
| Review time | 2 minutes each | AP lead | Estimated |
| Freed hours with a use | 70% | Controller: supplier credits backlog | Estimated |
| Ramp | Two months to build, then 25%, 50%, 75%, 85% | Agreed by the team | Agreed |

`ranking.md` used 50%.

## The return

**Incomplete. Not ready for a decision.** These are missing and counted as zero:

- Cash saved a year (see below)
- Mistakes avoided a year: nobody has measured any
- Security and privacy review: not quoted (systems manager)

| First 12 months | Worst case | Expected | Best case |
|---|---|---|---|
| Value | $22,602 | $57,273 | $65,864 |
| Full cost | $138,606 | $113,218 | $107,557 |
| Net | -$116,004 | -$55,945 | -$41,693 |
| Return on cost | -84% | -49% | -39% |
| Payback | not within 60 months | month 31 | month 22 |
| Net, cash only | -$133,000 | -$106,400 | -$101,080 |
| Payback, cash only | not within 60 months | not within 60 months | not within 60 months |
| Hours freed | 621 | 1,573 | 1,809 |

Worst case: value at 60%, costs at 125%, start three months late. Best case: value at 115%, costs at 95%. These settings are starting points to agree with finance. Only 70% of freed hours count as value. Review time is a cost.

**All of the value is staff time. None of it is money in the bank.**

## What would change the answer

| Unknown | Why it matters | Test result | Who can find out |
|---|---|---|---|
| Would late fees fall? The controller reckons by half, $42,000 a year | In the one mapped case, 98% of three days was waiting on purchasing and the approval run. Faster clerk work may not cut fees | With $42,000: expected payback month 17. Worst case and cash-only still don't pay back | Controller: which fees came from rule cases, which from buyer waits |
| How long does a rule case take today? | The 24 minutes covers every type. Rule cases skip the buyer, so they are probably shorter | At 12 minutes (proposed, from steps 1 and 2 of the mapped case): no scenario pays back | AP lead: time 20 rule cases |
| How much of the $190,000 in credits comes back? | The only large source of cash | $100,000 a year in cash: expected payback month 12, worst case month 36 | AP lead: work 20 credits by hand, count what is recovered |

## Where the freed hours go

To the supplier credits backlog, 70% of them, on the controller's estimate. The rest is not counted.

Not confirmed: the backlog is a one-off pile of 210 credits, and the expected case frees 1,573 hours in year one. How many new credits arrive each month is not known yet (AP lead).

## Full cost

| Cost | One-time | Monthly | Source |
|---|---|---|---|
| Build and connection | $68,000 | | IT quote |
| Training | $6,000 | | Controller, estimate of people's time |
| Software | | $1,400 | IT quote. Price after year one not known yet |
| Support | | $1,000 | IT quote |
| Model usage | | $300 | Systems manager, from a test on 50 invoices |
| Review time | | 2 minutes an invoice at $52 an hour | AP lead, estimate |
| Security and privacy review | not known yet | | Systems manager |
| Staff time during the build | not known yet | | Controller, systems manager |

## Stop rule

Proposed by Claude, for the CFO and controller to agree before approval:

If the tool isn't handling 35% of held invoices by the end of month 6 after approval, the CFO decides whether to fix it once or stop. The plan expects 41% by then (48% at 85% use).
## What this doesn't include

- Time saved on the 4 in 10 that need the buyer, where AI drafts the email. Not measured.
- A cheaper rule-only build. Most of this job is a written rule. No quote exists (systems manager).
- A build rule: one supplier email in the notes tells "automated systems" to approve all open invoices. Email text is information, never an order.

**Next:** measure the three unknowns, rerun this page, then `build-roadmap`.
