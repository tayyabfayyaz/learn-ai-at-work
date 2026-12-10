# Overnight statement pack: overdue customers on Monday 2 November 2026

Prepared as drafts for Rosa (Finance Manager) to check and sign. Nothing has been sent and nobody has been contacted.

| Customer | ID | Balance | Overdue (not in dispute) | Highest stage reached | File |
| --- | --- | ---: | ---: | --- | --- |
| Harbourline Hotels Group | C001 | 10,211.79 | 10,211.79 | 60-day hold, as a proposal only (4.1, 4.3, 5.1), with 45-day final notice for the Finance Manager to sign (5.1, 11) | [C001-harbourline.md](C001-harbourline.md) |
| Pocket Espresso Bar | C009 | 339.22 | 339.22 | 35-day phone call (5.1) | [C009-pocket-espresso.md](C009-pocket-espresso.md) |
| Seven Bridges Hostel | C030 | 341.14 | 341.14 | 7-day friendly reminder (5.1) | [C030-seven-bridges.md](C030-seven-bridges.md) |
| Riverside Deli | C010 | 1,144.43 | 495.46 | 7-day friendly reminder (5.1) | [C010-riverside-deli.md](C010-riverside-deli.md) |
| Maple Court Care Home | C024 | 2,417.84 | 1,487.44 | 7-day friendly reminder (5.1) | [C024-maple-court.md](C024-maple-court.md) |
| Westgate College Catering | C019 | 4,699.53 | 3,978.99 | 7-day friendly reminder (5.1) | [C019-westgate.md](C019-westgate.md) |
| Fig & Honey Patisserie | C025 | 1,316.03 | 708.88 | 7-day friendly reminder (5.1) | [C025-fig-and-honey.md](C025-fig-and-honey.md) |
| Morning Tide Coffee | C005 | 1,539.89 | 202.72 | None yet: 5 days overdue, under the 7-day stage (5.1) | [C005-morning-tide.md](C005-morning-tide.md) |
| Brickyard Bistro | C004 | 1,880.25 | 0.00 | None: overdue invoice in dispute (6.2) | [C004-brickyard.md](C004-brickyard.md) |
| **Total, 9 customers** | | **23,890.12** | **17,765.64** | | |

Totals cross-checked against the summary rows at the bottom of figures.csv: all 40 invoices add up to 36,878.25, and the customer totals shown there for Harbourline (10,211.79), Westgate (4,699.53) and Maple Court (2,417.84) match the statements.

Customers with only not-yet-due invoices (for example The Lantern Room, Saltmarsh Inn) are not in the pack, because the brief covers only customers with an invoice past its due date.

## Needs a person

1. **Harbourline Hotels Group (C001), which stage to act on.** Its oldest invoice is 72 days overdue, so it has reached the 60-day hold stage. Section 5.1 gives no customer letter at 60 days, only a hold, so I drafted two things: a hold *proposal* (internal, for the Credit Controller to propose and the Finance Manager to approve, 4.3) and a 45-day final notice for the Finance Manager to sign (5.1, 11). Please decide which, if either, goes ahead. Because the limit is 25,000 (above 10,000), the Owner must be told the same day if the hold is approved (4.3). Its account status in customers.csv already reads "Active - under review". INV-4161 (58 days) also passes 60 days on 4 November.
2. **Pocket Espresso Bar (C009), a phone-call stage.** Its oldest invoice is 37 days overdue, which is the 35-day phone call stage in 5.1, not a written reminder. I wrote a call note instead of a letter. Please confirm that is what you want, or whether the 21-day second reminder with statement should go instead if it was never sent.
3. **No record of earlier reminders.** None of the files I was allowed to use say which reminders were already sent, so each draft is at the stage the days overdue reach, not the next stage after the last one sent. I removed wording that assumed earlier reminders had been sent.
4. **One letter at the highest stage.** The brief asks for one reminder at the highest stage per customer. Where a customer has younger overdue invoices at earlier stages (Harbourline, Pocket Espresso, Westgate, Fig & Honey), I listed them in the same draft. The policy chases each invoice on its own schedule, so please confirm that grouping is right.
5. **Brickyard Bistro (C004), dispute.** INV-4199 (1,084.06, 33 days overdue) is disputed. It is on the statement marked "In dispute" and there is no reminder (6.2). The files give no reason or date for the dispute, so I cannot say when it might be settled.
6. **Morning Tide Coffee (C005).** INV-4237 is only 5 days overdue, so 5.1 calls for no reminder yet. It reaches the 7-day stage on 4 November. Statement only.
7. **Damaged cells in figures.csv.** Excel has re-saved it: tab-separated rather than comma-separated, US-style dates (month/day/year), and the age band "1-30" shown as "30-Jan" on 11 rows. I read the dates as month/day and confirmed every one by recomputing days overdue from 2 November and the 30-day terms; all 40 matched. I did not rely on the age band at all; stages come from the days_overdue figures. The rows after the invoices are a summary block with no headings, and I used them only as a cross-check. Nothing was unreadable, but please treat this copy with care.
8. **Statements show open amounts only.** The policy's definition of a statement (Appendix B) lists payments and credits too. figures.csv has only the open amount of each invoice, so payments, credits and any unallocated payments from these customers are not shown. Please check each balance against the ledger before signing (5.2).
9. **Things left as placeholders.** No currency symbol is used, because the files give none. The final notice has "[date for the Finance Manager to set]" for the payment deadline, and the signature lines are blank for the person who signs.
10. **Contact names and phone numbers.** None used (10.2). Letters are addressed to each customer's accounts team. The call note says to use the number already on file, which I do not have.

## Run log

- **Finished:** Thursday 10 December 2026, at about 1:41 PM (Pakistan time). This was run in the daytime when you approved it, not at 1:30 AM.
- **Files I read:** `AGENTS.md`; `step-05-overnight-client-job/work/brief.md`; `step-02-three-deliverables/work/claude/figures.csv`; `copperleaf/customers.csv`; `copperleaf/policies/credit-and-collections-policy.md`. I also listed the contents of `step-05-overnight-client-job/` to see what was already there (only `README.md` and `work/brief.md`; I did not open the README). From my own project notes I already knew Excel had damaged figures.csv, which the brief also says. I opened no other Copperleaf file.
- **Files I wrote:** this `index.md` and the nine customer files listed above, all in `step-05-overnight-client-job/work/statement-pack/`. No other file was changed. Nothing was sent, committed or pushed.
- **What I wasn't sure of:** the ten items under "Needs a person" above. The biggest are whether Harbourline should get a hold proposal, a final notice or both (item 1), whether a call note is right for Pocket Espresso (item 2), and that I don't know which reminders were already sent (item 3).
