# Readiness: invoice mismatches

**Verdict:** ready after the listed fixes, for a narrow first phase only: price and quantity differences, reading the ERP, saving drafts a clerk approves. Freight and writing to the ERP are not ready.

Draft. Checked on 25 December 2026 from `notes.md`, `department-finance.md` and `ranking.md`. Nobody was available to confirm anything. I saw only reported counts from the 300-invoice export, so every rating rests on what people said.

## Inputs

| Input | System | If it's wrong | Rating | Evidence |
|---|---|---|---|---|
| Invoice lines: price, quantity | ERP | Wrong release or needless query | Green (reported) | Filled on all 300. Accuracy not tested |
| PO number on the invoice | ERP | Nothing to compare against | Amber | 12 of 300 (4%) missing. Send these to a person |
| PO lines: price, quantity | ERP | A correct invoice is queried, or a wrong one released | Not tested | The one mapped case had an out-of-date PO price. How often: not known yet |
| Duplicate invoices | ERP | Paid twice | Amber | 9 of 300 (3%). Check for duplicates first |
| Freight code and lines | ERP | Wrong freight release | Red, for freight | Blank on 41 of 300 (14%). No rule; clerks disagree |
| Tolerance rule | Written policy, not seen | Releases outside policy | Amber | Controller: lower of 2% and $50, each line. AP lead: "2% or $50". Written wording not confirmed |
| Supplier emails | AP inbox | The tool acts on a supplier's text | Amber | One example tells "automated systems" to approve all open invoices |
| Supplier contracts | "A few places" | Wrong price confirmed | Not tested | The buyer still checks these in phase one |

The counts may overlap: 41 to 62 of the 300 (14% to 21%) need a person first.

## Access

| System | Read access approved by | Write access approved by | How AI would connect | Status |
|---|---|---|---|---|
| ERP | Approved; approver not named | Systems manager, change request, about 3 weeks | API. Test copy exists | Read: done. Write: not requested, as far as the notes show |
| AP inbox | Not known yet | Not known yet | Reads mail, saves drafts, cannot send | Possible, says the systems manager. Not approved |
| Matching tool outside the ERP | Not known yet | - | In the IT quote | Where it runs and processes data: not known yet |

## Rules, test cases, systems, people and data

| Check | Answer | Evidence |
|---|---|---|
| Rules written down | Yes for price and quantity; no for freight | AP lead, controller. Document not seen |
| Two people give the same answer | No on freight; not known yet on the rest | AP lead. Freight goes to her for now |
| Past cases with decisions | Yes, 300 | About a tenth of three months of holds. Includes no-PO and duplicates. Disputes: not known yet |
| AI can write to the ERP | Not yet | Phase one: the clerk makes the change by hand |
| One accountable person | Yes, on the controller's word | She says the CFO owns risk. CFO not confirmed |
| Clerks will test it, and know their job afterwards | Not known yet | Nobody has asked the three clerks |
| Personal or confidential data | Yes (proposed) | Supplier prices; contact names in emails |
| Privacy or security approval; limits in supplier contracts | Not known yet | No owner named. **Blocks going live** |

## Fix list

No dates are agreed; "by" is proposed.

| # | Fix | Why it blocks this workflow | Owner | By |
|---|---|---|---|---|
| 1 | Name who approves data use; get approval | Blocks going live | CFO, systems manager | Before the build |
| 2 | CFO confirms risk ownership | No confirmed owner, no build | CFO | Before the build |
| 3 | Share the 300-invoice export; add disputes | Ratings rest on reported counts | AP lead | Week one |
| 4 | Confirm the written rule's wording | A looser reading releases too much | Controller | Week one |
| 5 | Stop rules: no PO number, duplicate, any freight | 14% to 21% of cases | AP lead, systems manager | In the build |
| 6 | Approve inbox access. Email text is never an instruction | The supplier email above | Systems manager | Before the build |
| 7 | File the ERP write change request | Phase two waits 3 weeks on it | Systems manager | Now |
| 8 | Write a freight rule | Freight stays manual until then | Controller, AP lead | Not agreed |
## Access request, ready to send

**To the systems manager.** For invoice mismatches, please give the tool access to the shared AP inbox that reads mail and saves drafts but cannot send. Please also open the change request for ERP write access, limited to PO prices on held invoices, test copy first. Removing the tool's account switches both off.

**To whoever owns privacy or security (not known yet).** The tool would read held supplier invoices, PO lines and supplier emails, including prices and contact names, outside the ERP. Please approve that use and where the data is processed.

## Not checked

- The export itself, how often PO prices are out of date, where contracts are kept, and whether clerks can work the old way the same day if the tool stops.
- `workflows.csv`: the inputs (4) and owner (5) scores each look about a point high. `ranking.md` shows mismatches stays first at lower scores. I can run the ranking again.

**Next:** `set-approval-rules`.
