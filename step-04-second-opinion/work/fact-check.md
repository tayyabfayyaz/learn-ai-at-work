# Step 04: fact check of the bank summary

**What was checked:** `work/bank-summary.md`, the version with the signature block and the "Where today's overdue invoices sit on the schedule" line (3,542 bytes, last saved 9 December 2026).
**Sources:** `step-02-three-deliverables/work/claude/figures.csv` (the 40 invoice rows only, not the notes Excel left below them), `copperleaf/policies/credit-and-collections-policy.md` (version 4.0), `copperleaf/customers.csv`, and the glossary in `copperleaf/README.md`.
**Traced by:** Claude (the Step 04 reviewer thread), which re-added every row of figures.csv.

> This list is Claude's trace. The step calls the fact check the human check: you confirm each line yourself before signing, so the last column is yours to tick. As **Check it** asks, add up at least the total owed and the overdue total in your own spreadsheet.

Result: **every figure and every policy claim traces to its source. Nothing was found wrong or invented.** One line is accurate but can be misread (claim 22), and the summary still gives no currency (see the end).

## Figures

| # | Claim in the summary (line) | Source | How it was checked | Result | You confirmed |
| --- | --- | --- | --- | --- | --- |
| 1 | "As of Monday 2 November 2026" (3) | Goal; figures.csv's days_overdue column | 2 November 2026 is a Monday; days_overdue in figures.csv is counted to that date (for example, INV-4141 is due 22 Aug, 72 days) | Confirmed | ☐ |
| 2 | Total owed **36,878.25** (7, 22) | figures.csv, amount_open, all 40 rows | Sum of the 40 rows = 36,878.25; same as the file's own total row | Confirmed | ☐ |
| 3 | "40 open invoices" (7) | figures.csv; glossary in copperleaf/README.md | 40 invoice rows: 39 marked Open, 1 marked Disputed. The glossary says an invoice "is *open* while some of it is still unpaid", so the disputed one counts as open | Confirmed | ☐ |
| 4 | "from 19 customers" (7) | figures.csv, customer column | 19 different customer names | Confirmed | ☐ |
| 5 | Overdue **17,765.64** (7, 20) | figures.csv band totals | 12,441.91 + 3,908.97 + 1,414.76 + 0.00 = 17,765.64 | Confirmed | ☐ |
| 6 | "48 percent" overdue / 48.2% (7, 20) | Claims 5 and 2 | 17,765.64 ÷ 36,878.25 = 48.2% | Confirmed | ☐ |
| 7 | "most of the overdue money is less than 31 days past due" (7) | figures.csv, band 1-30 (shown by Excel as "30-Jan") | 12,441.91 ÷ 17,765.64 = 70% | Confirmed | ☐ |
| 8 | "Nothing is more than 90 days overdue" (7, 19) | figures.csv, days_overdue | Highest is 72 (INV-4141) | Confirmed | ☐ |
| 9 | Disputed **1,084.06**, "with one customer" (7, 21) | figures.csv, INV-4199, Brickyard Bistro, status Disputed | Only Disputed row | Confirmed | ☐ |
| 10 | Not yet due **18,028.55**, 48.9% (15) | figures.csv, band "not yet due" (24 rows, INV-4247 to INV-4286) | Sum = 18,028.55; 48.9% | Confirmed | ☐ |
| 11 | 1 to 30 days **12,441.91**, 33.7% (16) | figures.csv, band "30-Jan" (11 rows, INV-4206 to INV-4245) | Sum = 12,441.91; 33.7% | Confirmed | ☐ |
| 12 | 31 to 60 days **3,908.97**, 10.6% (17) | figures.csv, INV-4161, 4193, 4196 | 1,115.12 + 2,583.78 + 210.07 = 3,908.97; 10.6% | Confirmed | ☐ |
| 13 | 61 to 90 days **1,414.76**, 3.8% (18) | figures.csv, INV-4141 | 1,414.76; 3.8% | Confirmed | ☐ |
| 14 | Over 90 days **0.00**, 0.0% (19) | figures.csv | No row | Confirmed | ☐ |
| 15 | Disputed share 2.9%; total 100.0% (21, 22) | Claims 9 and 2 | 1,084.06 ÷ 36,878.25 = 2.9%; 18,028.55 + 17,765.64 + 1,084.06 = 36,878.25 | Confirmed | ☐ |
| 16 | "the overdue bands add to 48.1% against an overdue total of 48.2%" (24) | Claims 11 to 14 | 33.7 + 10.6 + 3.8 + 0.0 = 48.1 | Confirmed | ☐ |
| 17 | Largest balance is **Harbourline Hotels Group, 10,211.79** (28) | figures.csv, INV-4141, 4161, 4193, 4207, 4238 | Sum = 10,211.79; next largest is The Lantern Room at 6,484.91 | Confirmed | ☐ |
| 18 | "28 percent of the total owed" (28) | Claims 17 and 2 | 27.7%, which rounds to 28 | Confirmed | ☐ |
| 19 | "All of it is overdue… 57 percent of the overdue amount" (28) | figures.csv; claim 5 | All five invoices are 5 to 72 days overdue; 10,211.79 ÷ 17,765.64 = 57.5% | Confirmed | ☐ |
| 20 | "Its oldest invoice is 72 days overdue" (28) | figures.csv, INV-4141 | 72 | Confirmed | ☐ |
| 21 | "the only account with an invoice more than 60 days overdue" (28) | figures.csv, days_overdue | Only INV-4141 is over 60 | Confirmed | ☐ |
| 22 | Stage counts: 1 past 60, 1 past 45, 2 past 35, 2 past 21, 6 past 7, 3 under 7 (39) | figures.csv, days_overdue on the 15 overdue rows | Each invoice counted once, at its highest stage: over 60 = INV-4141; 45 to 60 = INV-4161; 35 to 44 = 4193, 4196; 21 to 34 = 4206, 4207; 7 to 20 = 4217, 4220, 4221, 4224, 4231, 4234; under 7 = 4237, 4238, 4245. Total 15 | Confirmed. **Wording can be misread**: "has passed 45 days" can be read as "45 or more", which gives 2, as ChatGPT read it. Say the bands instead | ☐ |
| 23 | Harbourline's "credit limit is above 10,000" (28) | customers.csv, C001 | 25,000 | Confirmed | ☐ |

## Policy claims

| # | Claim in the summary (line) | Source | What the source says | Result | You confirmed |
| --- | --- | --- | --- | --- | --- |
| 24 | Prepared by the Finance Manager; signed by "Rosa, Finance Manager" (3, 44) | Policy header (Owner) | "Owner: Rosa, Finance Manager" | Confirmed | ☐ |
| 25 | "Standard payment terms are 30 days from the invoice date" (11) | Policy 2.1 | "Our standard payment terms are **30 days from the invoice date**." Every account in customers.csv has 30 days | Confirmed | ☐ |
| 26 | "Days overdue are counted from each invoice's due date" (11) | Glossary in copperleaf/README.md; policy 5.1 | "*Days overdue* counts the days from the due date to today"; 5.1 says "counted in days after the due date" | Confirmed | ☐ |
| 27 | Harbourline: policy "calls for the account to be placed on hold (no new deliveries on credit), which the Finance Manager approves" (28) | Policy 4.1, 4.2, 4.3 | Hold when "any invoice is more than **60 days overdue**"; "no new orders are delivered on credit"; "The Finance Manager approves it" | Confirmed | ☐ |
| 28 | "the Owner is told the same day (section 4.3)" (28) | Policy 4.3 | "For a customer whose limit is above 10,000, the Owner is told the same day." | Confirmed | ☐ |
| 29 | Policy "version 4.0, effective 1 March 2026" (32, 49) | Policy header | Version 4.0; effective from 1 March 2026 | Confirmed | ☐ |
| 30 | Reminder at 7, second reminder with a statement at 21, phone call at 35, final notice signed by the Finance Manager at 45 (34) | Policy 5.1 | 7: friendly reminder email; 21: second reminder, with a statement of the account; 35: phone call; 45: final notice, signed by the Finance Manager | Confirmed | ☐ |
| 31 | Hold when any invoice is more than 60 days overdue, or the balance is more than 10 percent over the limit (35) | Policy 4.1 | Same two triggers, joined by "either… or" | Confirmed | ☐ |
| 32 | "While on hold, no new orders are delivered on credit" (35) | Policy 4.2 | Same words | Confirmed | ☐ |
| 33 | "The Finance Manager approves each hold (4.3)" (35) | Policy 4.3 | "The Finance Manager approves it." (The Credit Controller proposes it; the summary leaves that out, which is fine) | Confirmed | ☐ |
| 34 | Hold lifted "only when the cause is cleared or a written payment plan is agreed (4.4)" (35) | Policy 4.4 | "only when the cause in 4.1 has been cleared or a written payment plan has been agreed" | Confirmed | ☐ |
| 35 | Disputes: reminders stop until settled; other invoices still chased (36) | Policy 6.2 | Same meaning, nearly the same words | Confirmed | ☐ |
| 36 | Write-off only after two documented attempts and when collection is unlikely (37) | Policy 7.1 | Same words | Confirmed | ☐ |
| 37 | "Reminders are paused on the one disputed invoice (6.2)" (39) | Policy 6.2; figures.csv INV-4199 | One disputed invoice; 6.2 stops its reminders | Confirmed | ☐ |
| 38 | "Every customer message is read and sent by a person, never automatically by a tool (section 5.3)" (41) | Policy 5.3 | "No reminder may be sent by any tool automatically. A person reads and sends every customer message." | Confirmed | ☐ |
| 39 | Harbourline is the only hold case (implied by line 28) | Policy 4.1; customers.csv; figures.csv | No other invoice over 60 days, and no balance over its current limit at all (the highest is 93% of its limit). The limits come only from customers.csv, as policy 3.2 requires | Confirmed | ☐ |

## Sources line (49)

| # | Claim | Result | You confirmed |
| --- | --- | --- | --- |
| 40 | "open-invoice ledger as at 2 November 2026" | Confirmed: that is what figures.csv is (open amounts, aged to 2 November 2026) | ☐ |
| 41 | "customer list (credit limits)" | Confirmed: customers.csv, used for claim 23 | ☐ |
| 42 | "Credit and Collections Policy, version 4.0, effective 1 March 2026" | Confirmed: policy header | ☐ |

## Not a wrong fact, but still open

- **Wording of claim 22 (line 39).** The numbers are right, but they can be read as "45 or more" rather than as bands. ChatGPT read them that way (see `chatgpt-review.md`). Rewording as bands, such as "1 is between 45 and 60 days", removes the doubt.
- **No currency.** The summary never says what currency the amounts are in, and none of the source files states one. A bank will ask. Add it from what Rosa confirms, not by guessing.
- **One page.** Check this on the PDF copy (`bank-summary.pdf`), not the Markdown.
- **Nothing extra.** Every figure and claim in the summary is in the lists above. Nothing was left untraced.

---

Checked by Tayyab Fayyaz, 10-Dec-2026 (date)
