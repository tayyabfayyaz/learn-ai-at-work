# Step 07: Test and approval

The month-end setup is tested by its results: run it on October's data, where I already know the right answers from step 02, and compare.

## The setup under test

| Part | File |
| --- | --- |
| Standing instructions | `work/month-end/instructions.md` |
| Skill | `work/month-end/skill/copperleaf-month-end/SKILL.md` |
| Script | `work/month-end/build_report.py` |
| Corrections file | `work/month-end/corrections.csv` |
| Report | `work/month-end/october-report.md` |

Run date for both runs: **2026-11-02**. Policy version named in the report: **4.0** (effective from 1 March 2026).

## Test 1: the report matches my checked step 02 figures

First run, with the four corrections from Rosa's decisions in step 02. I compared it with my checked `step-02-three-deliverables/work/claude/figures.csv` and `work/my-checks.md`.

| Figure | Step 02 (checked) | October report, run 1 | Same? |
| --- | ---: | ---: | --- |
| Total open | 36,878.25 | 36,878.25 | Yes |
| Not yet due | 18,028.55 | 18,028.55 | Yes |
| 1-30 | 12,441.91 | 12,441.91 | Yes |
| 31-60 | 3,908.97 | 3,908.97 | Yes |
| 61-90 | 1,414.76 | 1,414.76 | Yes |
| Over 90 | 0.00 | 0.00 | Yes |
| Disputed (INV-4199, outside the bands) | 1,084.06 | 1,084.06 | Yes |
| Unallocated payments | 2,413.22 | 2,413.22 | Yes |

The five largest balances (Harbourline 10,211.79, The Lantern Room 6,484.91, Westgate 4,699.53, Maple Court 2,417.84, Saltmarsh Inn 2,157.01) also match step 02.

My own checks:

- I added up the totals of the open and disputed invoices and the status of each, and they are the same as `figures.csv`.
- I checked the invoice numbers against `copperleaf/invoices.csv`: every invoice number is exactly the same, and no wrong one exists.
- I matched every payment number with `copperleaf/payments-week-44.csv`.
- I checked `corrections.csv`: every row matches one of Rosa's decisions in step 02.

Result: **pass.** Every figure agrees.

## Test 2: the hold list against policy 4.1

Policy 4.1 puts an account on hold when any invoice is more than 60 days overdue, or the balance is more than 10 percent over the credit limit (limits from `customers.csv` only, policy 3.2).

- **More than 60 days overdue:** only one open invoice, INV-4141 (Harbourline Hotels Group, 72 days). The report lists Harbourline, and only Harbourline.
- **More than 10 percent over the limit:** no account. The closest is The Lantern Room at 6,484.91 against 7,000 (93 percent of its limit), which is under the limit, so it is correctly not on the list.
- The disputed invoice INV-4199 is 33 days past due, so it does not reach the 60-day rule either way.

Result: **pass.** Every account on the list meets 4.1, and every account that meets 4.1 is on it. The hold is a proposal only: Ben proposes and Rosa approves (policy 4.3).

## Test 3: the correction, and only the correction

Ben confirmed by phone that PAY-9037 (Riverside Deli, 495.46, reference "OCT STATEMENT") pays INV-4220. I added one row to `corrections.csv` and ran the script again with the same run date.

| Figure | Run 1 | Run 2 | Change |
| --- | ---: | ---: | ---: |
| Total open | 36,878.25 | 36,382.79 | −495.46 |
| 1-30 | 12,441.91 | 11,946.45 | −495.46 |
| Unallocated | 2,413.22 | 1,917.76 | −495.46 |
| Corrections applied | 4 | 5 | +1 |

- INV-4220 is no longer open, and PAY-9037 shows as applied by the correction (Ben, 2026-11-02).
- PAY-9037 has left the unallocated list and the "Needs a person" list.
- Not yet due, 31-60, 61-90, over 90, the disputed total, the hold list and the final-notice list did not change.
- The bands plus the disputed total still equal the total open.

Result: **pass.** Only what should change did.

## Test 4: same result in a fresh thread

I added the `copperleaf-month-end` skill to the project and asked for a fresh thread to run "Run the Copperleaf month-end report for the run date 2026-11-02." on 10 December 2026.

- The thread used the `copperleaf-month-end` skill.
- Its report matched `october-report.md` from run 2 exactly: total open 36,382.79, the same bands and disputed total, the same five unallocated payments (1,917.76), the Harbourline hold and the INV-4161 final notice.
- It changed no file and sent nothing.

Result: **pass.**

## Rosa's approval

- **Approval:** Copperleaf month-end receivables setup
- **Files covered:**
  - `step-07-month-end-setup/work/month-end/instructions.md` (standing instructions)
  - `step-07-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md` (skill)
  - `step-07-month-end-setup/work/month-end/build_report.py` (script)
  - `step-07-month-end-setup/work/month-end/corrections.csv` (corrections file, 5 rows: 4 confirmed by Rosa and 1 by Ben, all on 2 November 2026)
- **Version:** the commit that adds this approval together with these files
- **Approved by:** Rosa, Finance Manager, on 10 December 2026, after tests 1 to 4 above passed
- **Scope:** drafting the month-end receivables report only. It sends nothing; holds and final notices stay with Rosa. Any change to these files needs a new approval, except a new row in corrections.csv confirmed by a named person.
