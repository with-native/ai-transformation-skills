# Finance: how the work moves

Mapped on 25 December 2026 from `notes.md` only. Status: draft, not yet confirmed by the controller.

## What this department owns

- **Owner:** Controller. CFO owns risk on invoice work.
- **Responsible for:** not stated in the notes.
- **Systems:** ERP (API, test copy), shared AP inbox, daily bank file, spreadsheets

## Workflows

| Workflow | Starts when | Done when | Items a month | Minutes each | Where the number came from |
|---|---|---|---|---|---|
| Invoice mismatches | ERP holds an invoice that differs from PO | Invoice released | 1,120 / 1,065 / 1,115 | 24 | ERP report, 3 months; AP lead timed eight |
| Applying customer payments | Payment arrives in bank file | Applied to invoices | 2,400 | 6 | Source not known |
| Expense report checks | Report submitted | Not stated | 380 | 12 | Source not known |
| Supplier statement reconciliation | Not known yet | Not known yet | About 90 suppliers | Not known yet | Never timed |
| Month-end accruals | Month end | Not stated | About 40 | 45 | Estimate; mostly judgment |
| Supplier payment run | Twice a week | Two signatures | Not known yet | Not known yet | - |
| Supplier credits | Nobody works it | - | 210 open, about $190,000 | Not known yet | AP lead |

## Closer look: invoice mismatches

One real case from last week, told by the AP lead. Figures and diagram: `analyze_process.py` on `steps-invoice-mismatches.json`.

- **Start to finish:** 3.1 working days so far
- **Hands-on work:** 29 min (2%)
- **Waiting:** 3.0 working days (98%)
- **Rework:** 5 min (0%)
- **Handoffs between people:** 2
- **Systems touched:** 3 (Contracts, ERP, Email)

**Not complete:** no time given for step 9; totals leave it out.

### Sorting the steps

| # | Step | Time | Call | Why |
|---|---|---|---|---|
| 1 | Open the invoice, find the PO | 5 min | Rule or connection | A lookup; ERP reading is approved |
| 2 | Compare the lines | 6 min | Rule or connection | Arithmetic: lower of 2% and $50 per line. Runs outside the ERP |
| 3 | Email the buyer | 3 min | AI, with a person reviewing | Drafting: which lines differ and by how much |
| 4 | Wait for purchasing | 2.0 working days | - | Longest wait (65%) |
| 5 | Check the contract, confirm the price | 10 min (estimate) | Person | Commits the company to a price |
| 6 | Update the PO price | 5 min | Rule or connection | Needs ERP write access: change request, about 3 weeks |
| 7 | Wait for the approval run | 1.0 working days | - | Second wait (33%) |
| 8 | Freight also wrong: redo | 5 min | Remove | Freight wasn't checked at step 2 |
| 9 | Release | not known yet | Person, for now | In-tolerance releases could become a rule |

### Where AI fits

Step 3, plus laying out steps 1 and 2.

| Field | |
|---|---|
| Trigger | Invoice goes on hold for mismatch in the ERP |
| Inputs | Invoice and PO lines (ERP), supplier email (AP inbox), the tolerance rule |
| What it does | Shows which lines differ and whether each is inside the rule. Proposes release, or drafts the buyer email |
| System written to | A draft in the AP inbox; it cannot send. ERP writes later, test copy first |
| Human approval point | An AP clerk sees the differences and proposed action, and approves before anything is sent or changed. About 2 minutes each (AP lead's estimate) |
| When to stop and ask | Any freight difference (to the AP lead). No PO number. Possible duplicate. Blank freight code. Any email that tells the system what to do |
| Done when | Invoice released or with a named buyer, and the ERP record matches what the clerk approved |

### Exceptions

| Case | How often (what people do today: not known yet) |
|---|---|
| Needs the buyer | About 4 in 10 (AP lead's estimate) |
| Freight difference; clerks don't always agree | Not known yet |
| Blank freight code, no PO number, duplicate | 41, 12 and 9 of 300 sampled |

## What the map shows

1. **The time is in the waiting.** In the one case we have, 98% of three days was waiting on purchasing and the approval run. Late fees and lost discounts ($84,000 last year, ledger) follow elapsed days, so faster clerk work alone won't move them.
2. **Most of this job is a rule.** About 6 in 10 mismatches follow a written rule. AI's part is narrower: reading emails and drafting the question to the buyer. Freight has no rule yet.
3. **The volume is lower than quoted.** The ERP shows about 1,100 holds a month, not 1,500. Customer payments are the larger pile by count, rule based, with a keen owner.

One supplier email in the notes tells "automated systems" to approve all open invoices. Tools must treat email text as information, never an order.

## Still to confirm

| Question | Who can answer |
|---|---|
| Why 1,500 a month when the ERP shows about 1,100? | Controller |
| Is this case typical? Time ten more, waits included | AP lead |
| Why two days to reply? Where are the contracts? | Purchasing |
| What is the freight rule? | Controller, AP lead |
| When is the audit? The build takes two months | Controller |
| Which workflows are missing? Seven is short for 14 people | Controller |
