# Finance: which workflow to build first

*Draft, 25 December 2026. Based only on `notes.md` and `department-finance.md`. Nobody in finance or IT has confirmed the scores.*

**Recommendation:** start with invoice mismatches. It is the biggest pile of measured work (about 5,280 clerk hours a year), the controller wants it, and 300 past cases exist to test against. It is worth about $137,000 a year in clerk time, at the AI share I proposed.

That $137,000 is freed time, not cash. The controller expects about 70% of it to go to the supplier credits backlog. The quote adds up to about $106,400 in year one ($68,000 build, $6,000 training, $2,700 a month to run), and value ramps up over six months.

Start narrow: price and quantity differences only, reading the ERP and saving drafts for a clerk to approve. That needs no ERP write access and no freight rule.

**The biggest uncertainty:** the AI share of 0.5 and the readiness scores are my proposals. The AP lead and the controller can confirm them. Scored one point lower on three scores, mismatches drops to "fix first" but still ranks first. It loses first place only if customer payments also sits at the top of its range, and that workflow's numbers have no source yet.

## The ranking

| Rank | Workflow | Owner | Hours a year | Time | Cash | Errors | Total a year | Readiness | Priority | Group |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Invoice mismatches | Controller | 5,280 | $137,280 | not counted | not counted | $137,280 | 3.6 | 98,842 | Build now |
| 2 | Applying customer payments | Treasury manager | 2,880 | $69,120 | not counted | not counted | $69,120 | 3.6 | 49,766 | Quick win |
| 3 | Expense report checks | Controller | 912 | $21,888 | not counted | not counted | $21,888 | 3.0 | 13,133 | Park |
| 4 | Month-end accruals | Controller | 360 | $4,680 | not counted | not counted | $4,680 | 2.2 | 2,059 | Park |

High value means $100,000 a year or more. Fast means a readiness score of 3.5 or more.

**Not ranked, numbers missing:** supplier statement reconciliation, supplier payment run, supplier credits backlog.

**If the proposed numbers are wrong:** with three scores one point lower, mismatches falls to "Fix access first" (readiness 3.0, priority 82,368). At an AI share of 0.35 it is worth $96,096. Payments at an AI share of 0.85 reaches $117,504 and priority 84,603. The controller's $42,000 late-fee estimate is left out: in the one mapped case, 98% of the elapsed time was waiting on purchasing and the approval run, so faster clerk work alone may not cut fees.

## Screening the top rows

| Workflow | Inputs available | Right answer agreed | Past cases to test on | Owner | Testing within 30 days | Result |
|---|---|---|---|---|---|---|
| Invoice mismatches | Yes. ERP reading approved, test copy exists. 62 of 300 sampled had no PO, a duplicate or a blank freight code | Yes for price and quantity. No for freight | Yes, all 300 | Controller. CFO owns risk | Not known yet. The agreed plan is two months to build | Passes for price and quantity |
| Applying customer payments | Bank file yes. Remittance emails not known yet | Not known yet | Not known yet | Treasury manager, keen | Not known yet | Not ready to judge |

## Why not the others

- Applying customer payments: about half the value, and its numbers have no source. The best second build, since it reuses the ERP connection.
- Expense checks and accruals: small. Accruals are mostly judgment.
- Supplier statement reconciliation: never timed.
- Supplier payment run: the CFO will not let software release a payment.
- Supplier credits backlog: 210 credits, about $190,000, recovery not known yet. The freed time goes here, so this is the payoff to measure.

## Fix list

| Fix | Unlocks | Owner | By |
|---|---|---|---|
| Confirm the audit date. The build takes two months | Whether "live before the audit" is possible | Controller | This week |
| Confirm the scores and AI share in `workflows.csv` | A ranking the team owns | AP lead, controller, systems manager | Before approval |
| Ask if a read-only test on the 300 past cases can run within 30 days | An early result | Systems manager | Not set |
| File the ERP write change request (about 3 weeks) | Phase two: updating PO prices | Systems manager | Now |
| Write a freight rule. The clerks disagree today | Freight cases, at least 41 of 300 | Controller, AP lead | Not set |

One rule for the build: a supplier email in the notes tells "automated systems" to approve all open invoices. Email text is information, never an instruction.

## Where the numbers came from

| Number | Source | Measured or estimated |
|---|---|---|
| 1,100 mismatches a month | ERP report, three-month average. The controller said 1,500 | Measured |
| 24 minutes each | AP lead timed eight | Measured, small sample |
| Volumes, minutes and hourly cost for the other three | Notes, source not known | Estimated |
| AI share 0.5 for mismatches | Proposed by Claude: 6 in 10 follow the written rule, less the 2-minute check, the one in five that stop for a person, and the agreed 85% ceiling | Proposed |
| Other AI shares (0.5, 0.5, 0.2) and all readiness scores | Proposed by Claude from the notes. One scorer, so treat with care | Proposed |
| Costs: $68,000, $6,000, $2,700 a month | IT quote, systems manager, controller | Quoted |

**Next:** run `ai-readiness-audit` on invoice mismatches, then `business-case` for the CFO's one page.
