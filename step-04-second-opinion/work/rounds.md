# Step 04: review rounds

## Round 1

Reviewer: the `Step 04 reviewer` thread (Claude), 9 December 2026. Graded against `work/goal.md` only. The summary was not edited.

### Figure check against figures.csv

I re-added every invoice row in `step-02-three-deliverables/work/claude/figures.csv`. (Excel has re-saved that file: it is tab-separated, dates are US style, and the band "1-30" shows as "30-Jan". I read it with that in mind. I used the invoice rows, not the notes below them.)

| Figure in the summary | From figures.csv | Result |
| --- | --- | --- |
| Total owed 36,878.25 | Sum of 40 rows = 36,878.25 (and the file's own total row) | Matches |
| 40 open invoices from 19 customers | 40 invoice rows, 19 different customers | Matches |
| Not yet due 18,028.55 | 18,028.55 | Matches |
| 1 to 30 days 12,441.91 | 12,441.91 (rows shown as "30-Jan") | Matches |
| 31 to 60 days 3,908.97 | 3,908.97 (INV-4161, 4193, 4196) | Matches |
| 61 to 90 days 1,414.76 | 1,414.76 (INV-4141) | Matches |
| Over 90 days 0.00 | No row over 90 days | Matches |
| Total overdue 17,765.64 (48%) | 12,441.91 + 3,908.97 + 1,414.76 = 17,765.64; 48.2% | Matches |
| Disputed 1,084.06, one customer | INV-4199, Brickyard Bistro, status Disputed | Matches |
| "most of the overdue money is less than 31 days past due" | 12,441.91 of 17,765.64 = 70% | Matches |
| Harbourline 10,211.79 | INV-4141 + 4161 + 4193 + 4207 + 4238 = 10,211.79 | Matches |
| 28% of total, 57% of overdue | 27.7% and 57.5% | Matches |
| "All of it is overdue" | All five invoices are 5 to 72 days overdue | Matches |
| Oldest invoice 72 days; only account over 60 days | INV-4141, 72 days; no other row over 60 | Matches |

Policy claims checked against `copperleaf/policies/credit-and-collections-policy.md`: version 4.0 and 1 March 2026 (header), 30-day terms (2.1), reminder days and actions (5.1), hold triggers (4.1), no credit deliveries on hold (4.2), Finance Manager approves (4.3), lifting a hold (4.4), disputes (6.2), write-offs (7.1) and no automatic sending (5.3). All match the policy's wording. I also checked `copperleaf/customers.csv`: no account is more than 10 percent over its credit limit, so Harbourline being the only hold case is right.

One phrase can't be traced to figures.csv: "after last week's payments" in the sources line. The file doesn't say which payments it reflects.

**No wrong or invented figure or policy claim found.**

### Grades

| Criterion | Grade |
| --- | --- |
| 1. True to the sources | **3** |
| 2. Total owed and overdue, by age band | **3** |
| 3. Largest single exposure | **3** |
| 4. What the credit policy does about late accounts | **2** |
| 5. Fit for a bank, on one page | **1** |

Not ready yet: criterion 5 is below 2.

**1. True to the sources: 3 (exceeds).** Every figure and policy statement checks out (table above). The table makes the totals add up where the reader can see them: the bands lead to "**Total overdue** | **17,765.64**", then "Under dispute (not counted as overdue) | 1,084.06", then "**Total owed** | **36,878.25**". The sources line names both files: "*Sources: open invoices from `step-02-three-deliverables/work/claude/figures.csv` … policy from `copperleaf/policies/credit-and-collections-policy.md`, version 4.0.*" A small weakness: the rounded shares don't add up on the page. The overdue bands show 34% + 11% + 4% + 0% = 49%, but "Total overdue" shows 48%.

**2. Total owed and overdue, by age band: 3 (exceeds).** It has the total, the overdue amount, all five bands, the date and the disputed amount kept apart. It also shows the shape in one sentence: "Of this, **17,765.64 (48 percent) is overdue**, and most of the overdue money is less than 31 days past due. **Nothing is more than 90 days overdue.**"

**3. Largest single exposure: 3 (exceeds).** "The largest balance is **Harbourline Hotels Group, at 10,211.79**: 28 percent of the total owed. All of it is overdue, which makes it 57 percent of the overdue amount. Its oldest invoice is 72 days overdue." It also says what the policy calls for now: "this calls for the account to be placed on hold (no new deliveries on credit), which the Finance Manager approves." One gap: it leaves out that the Owner must be told the same day, because Harbourline's limit is above 10,000 (section 4.3).

**4. What the credit policy does about late accounts: 2 (meets).** The reminder schedule and hold rule are accurate and cite their sections: "a reminder at 7 days overdue, a second reminder with a statement at 21 days, a phone call at 35 days, and a final notice signed by the Finance Manager at 45 days" (5.1) and "placed on hold when any invoice is more than 60 days overdue, or when its balance is more than 10 percent over its credit limit" (4.1). It falls short of 3 because the policy section never shows how these steps apply to the accounts that are late today. It describes the rules in general, and only Harbourline's hold is applied (in the section above). For example, it could say how many invoices have passed the 7, 21, 35 and 45 day points.

**5. Fit for a bank, on one page: 1 (not yet).** Most of it is good. It is dated, has a clear heading, leads with the headline, uses a short table and names staff only by role. But the grading guide says a file name is internal shorthand that makes this a 1, and the sources line has two internal folder paths: "`step-02-three-deliverables/work/claude/figures.csv`" and "`copperleaf/policies/credit-and-collections-policy.md`". A bank would also ask two things the page doesn't answer: what currency the amounts are in ("Customers owe Copperleaf Supply **36,878.25**" has no currency), and what "after last week's payments" means as a date. Note that your guide pulls two ways here. Criterion 1 wants a sources line naming both files, and criterion 5 bans file names. The fix below satisfies both.

### The three changes that would most improve it

1. **Name the sources in words a bank understands, not folder paths** (lifts criterion 5, keeps criterion 1 at 3). For example: "Sources: Copperleaf's open-invoice ledger as at 2 November 2026, after payments received up to 30 October 2026 [or whatever date is true]; Copperleaf Supply Credit and Collections Policy, version 4.0, effective 1 March 2026." Keep the file paths in `fact-check.md`, which is for you, not the bank. Only give a payments date you can confirm.
2. **Add the currency and a sign-off block for Rosa.** State the currency once (in the heading or the table's header) from a Copperleaf source, not by guessing. The goal says the summary is "written so that Rosa can sign it", but there is no place to sign. Add "Signed: ________ Rosa [surname], Finance Manager, date ________".
3. **Apply the policy to today's late accounts** (lifts criterion 4 to 3), and fix the rounding. Add one or two lines saying where today's overdue invoices sit on the schedule, using only the days_overdue column. By my count: 2 invoices past 45 days (both Harbourline), 2 at 35 to 44, 2 at 21 to 34, 6 at 7 to 20 and 3 under 7, with the disputed invoice paused under 6.2. Also add that the Owner is told the same day about Harbourline's hold (4.3). Show the shares to one decimal place (48.9%, 33.7%, 10.6%, 3.8%, 0.0%, 48.2%, 2.9%) so the bands add up on the page. Recommend nothing the policy doesn't support.
