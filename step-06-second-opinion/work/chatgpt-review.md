# Step 04: second opinion from ChatGPT

**Made by:** ChatGPT (chatgpt.com), 9 December 2026.
**Files given to it:** `bank-summary.md`, `goal.md` and `figures.csv`. It wasn't given the credit policy or `customers.csv`.
**Prompt:** "You are a second reviewer, independent of the AI that wrote and graded this. Read goal.md and bank-summary.md. List anything that is wrong, unclear, missing or not supported by figures.csv or the policy. For each point, quote the line, say what is wrong and how sure you are. Don't rewrite the summary."

ChatGPT's answer is copied below exactly as it came back. Under each point, a line starting **→ Decision** says what was done with it. Each decision was checked against `figures.csv`, `copperleaf/policies/credit-and-collections-policy.md` (version 4.0), `copperleaf/customers.csv` and the glossary in `copperleaf/README.md`. They apply to `bank-summary.md` as it was when ChatGPT read it, the version with the "Where today's overdue invoices sit on the schedule" line.

---

Independent review: Copperleaf Supply bank summary
I reviewed goal.md and bank-summary.md against the grading requirements. I’m treating this as an independent audit, not rewriting or correcting the summary.

Important limitation: The credit policy itself was not included among the uploaded files. I can identify policy claims that need verification, but cannot independently certify their accuracy against the original policy.

## 1. Confirmed errors and discrepancies
These are issues I can establish directly from figures.csv.

### Finding 1 — Incorrect number of open invoices
High confidence · Confirmed error
Location: bank-summary.md, line 7
"Customers owe Copperleaf Supply 36,878.25 in total, across 40 open invoices from 19 customers."

What is wrong:

The CSV contains:
- 39 invoices with status Open.
- 1 invoice with status Disputed.
- 40 invoices in total.
- 19 distinct customers.

The summary incorrectly describes all 40 invoices as open. The disputed invoice should not be classified as open.

Why it matters: This is a factual discrepancy in the opening financial statement.

**→ Decision: rejected.** The count is right. Copperleaf's glossary says an invoice "is *open* while some of it is still unpaid". INV-4199 is disputed but still unpaid, and its 1,084.06 is part of the 36,878.25, so all 40 are open. ChatGPT was reading the status column's label as the definition. Optional clarity fix: "40 unpaid invoices (one of them disputed)".

### Finding 2 — Incorrect number of invoices past 45 days
High confidence · Confirmed error
Location: bank-summary.md, line 39
"1 has passed 45 days (final notice)"

What is wrong:

The CSV contains two open invoices that have passed 45 days overdue:

| Customer | Days overdue |
| --- | --- |
| Harbourline Hotels Group | 72 |
| Harbourline Hotels Group | 58 |

Therefore, the correct count is 2, not 1.

Why it matters: The summary understates the number of invoices that have crossed the final-notice threshold described in its own policy explanation.

**→ Decision: rejected as a wrong number, accepted as a wording problem.** Line 39 puts each invoice in one stage only, the highest it has reached. The 72-day invoice (INV-4141) is already counted under "1 invoice is past 60 days", which leaves 1 invoice (INV-4161, 58 days) at the final-notice stage. The six stages add up to 1 + 1 + 2 + 2 + 6 + 3 = 15, which is every overdue invoice exactly once. ChatGPT counted each threshold separately, so the same invoice shows up in several stages. Both readings are arithmetically correct, so the line is ambiguous. Fix: describe each as a band, for example "1 is between 45 and 60 days (final notice sent, not yet at the hold point)".

### Finding 3 — Incorrect number of invoices past 35 days
High confidence · Confirmed error
Location: bank-summary.md, line 39
"2 have passed 35 days (phone call)"

What is wrong:

Four open invoices have exceeded 35 days:

| Customer | Days overdue |
| --- | --- |
| Harbourline Hotels Group | 72 |
| Harbourline Hotels Group | 58 |
| Harbourline Hotels Group | 38 |
| Pocket Espresso Bar | 37 |

The summary reports 2 instead of 4.

**→ Decision: rejected as a wrong number, accepted as a wording problem**, for the same reason as Finding 2. The invoices at the phone-call stage itself (35 to 44 days) are INV-4193 (38) and INV-4196 (37), which makes 2. The 72- and 58-day invoices are counted in the higher stages.

### Finding 4 — Incorrect number of invoices past 21 days
High confidence · Confirmed error
Location: bank-summary.md, line 39
"2 have passed 21 days (second reminder)"

What is wrong:

Six open invoices have exceeded 21 days:
- 72 days
- 58 days
- 38 days
- 37 days
- 29 days
- 29 days

The summary reports only 2.

**→ Decision: rejected as a wrong number, accepted as a wording problem**, for the same reason as Finding 2. The invoices at 21 to 34 days are INV-4206 (29) and INV-4207 (29), which makes 2.

### Finding 5 — Incorrect number of invoices past 7 days
High confidence · Confirmed error
Location: bank-summary.md, line 39
"6 have passed 7 days (first reminder)"

What is wrong:

Twelve open invoices have exceeded 7 days overdue.

The summary reports 6.

The other count in this sentence is correct:
"3 are under 7 days."

There are indeed three open invoices overdue by fewer than seven days (2, 5 and 5 days).

**→ Decision: rejected as a wrong number, accepted as a wording problem**, for the same reason as Finding 2. The invoices at 7 to 20 days are INV-4217, 4220, 4221, 4224, 4231 and 4234, which makes 6. ChatGPT's 12 counts every overdue invoice of 7 days or more (15 − 3). The "3 under 7 days" count is right.

## 2. Claims that are not supported by the available evidence
These are not necessarily false. However, they cannot be independently verified from the uploaded CSV and summary.

### Finding 6 — Customer credit limit is not established
High confidence · Unsupported
Location: bank-summary.md, line 28
"Because the account's credit limit is above 10,000, the Owner is told the same day (section 4.3)."

What is wrong:

The uploaded figures.csv does not contain customer credit limits.

The summary references a customer list as an additional source, but that list was not provided.

Consequently, I cannot verify:
- Harbourline's actual credit limit.
- Whether it exceeds 10,000.
- Whether the Owner notification requirement applies to this account.

What needs checking: The original customer credit-limit records and policy section 4.3.

**→ Decision: checked, not a problem.** `customers.csv` gives Harbourline Hotels Group (C001) a credit limit of 25,000, which is above 10,000. Policy 4.3 says: "For a customer whose limit is above 10,000, the Owner is told the same day." ChatGPT just didn't have the customer list.

### Finding 7 — Policy reminder schedule cannot be independently verified
High confidence · Verification unavailable
Location: bank-summary.md, line 34
"A reminder at 7 days overdue, a second reminder with a statement at 21 days, a phone call at 35 days, and a final notice signed by the Finance Manager at 45 days."

What is wrong:

The policy document was not uploaded.

I cannot verify whether:
- These four thresholds are correct.
- A statement is specifically required at 21 days.
- The final notice must be signed by the Finance Manager.
- The policy uses precisely these requirements.

The summary's section references are not sufficient evidence by themselves.

**→ Decision: checked, not a problem.** Policy 5.1 lists: 7 days, friendly reminder email; 21 days, second reminder with a statement of the account; 35 days, phone call; 45 days, final notice signed by the Finance Manager. That matches the summary.

### Finding 8 — Credit hold rules cannot be verified
High confidence · Verification unavailable
Location: bank-summary.md, line 35
"An account is placed on hold when any invoice is more than 60 days overdue, or when its balance is more than 10 percent over its credit limit."

What is wrong:

The original policy is missing.

The following claims require checking against sections 4.1 and 4.2:
- The 60-day threshold.
- The 10% credit-limit threshold.
- Whether either condition independently triggers a hold.

The same applies to the approval and release conditions attributed to sections 4.3 and 4.4.

**→ Decision: checked, not a problem.** Policy 4.1 says an account goes on hold when "either" any invoice is more than 60 days overdue "or" the balance is more than 10 percent over the limit, so either one triggers it. 4.2: no new orders delivered on credit. 4.3: the Finance Manager approves. 4.4: only the Finance Manager lifts a hold, when the cause is cleared or a written payment plan is agreed. All match. I also checked `customers.csv`: no account is more than 10 percent over its limit.

### Finding 9 — Dispute handling is unverified
High confidence · Verification unavailable
Location: bank-summary.md, line 36
"Reminders stop on a disputed invoice until the dispute is settled, but the customer's other invoices are still chased."

What is wrong:

This is a specific operational policy claim.

The CSV confirms that one invoice is disputed, but it cannot establish what the credit policy requires for disputed invoices.

Section 6.2 needs to be checked.

**→ Decision: checked, not a problem.** Policy 6.2: "Reminders stop for a disputed invoice until the dispute is settled. Other invoices on the same account are still chased." That matches.

### Finding 10 — Write-off requirements are unverified
High confidence · Verification unavailable
Location: bank-summary.md, line 37
"A debt is written off only after at least two documented attempts to collect it, and only when collection is unlikely."

What is wrong:

The CSV contains no collection-attempt records.

The policy document is also unavailable.

Therefore, neither the two-attempt requirement nor the collection-unlikely condition can be independently verified.

**→ Decision: checked, not a problem.** Policy 7.1 has the same words: "only after at least two documented attempts to collect it, and only when collection is unlikely." The summary states the rule and makes no claim about any write-off, so no collection records are needed.

### Finding 11 — Human approval of customer communications is unverified
High confidence · Verification unavailable
Location: bank-summary.md, line 41
"Every customer message is read and sent by a person, never automatically by a tool (section 5.3)."

What is wrong:

This is a specific claim about the company's communication controls.

Neither the CSV nor the supplied goal establishes this requirement.

The original policy's section 5.3 is needed.

**→ Decision: checked, not a problem.** Policy 5.3: "No reminder may be sent by any tool automatically. A person reads and sends every customer message." That matches.

## 3. Figures that I independently checked
I also checked the financial calculations rather than focusing exclusively on errors.

Verified against figures.csv

| Statement | Summary | Review |
| --- | --- | --- |
| Total owed | 36,878.25 | Correct |
| Not yet due | 18,028.55 | Correct |
| 1–30 days overdue | 12,441.91 | Correct |
| 31–60 days overdue | 3,908.97 | Correct |
| 61–90 days overdue | 1,414.76 | Correct |
| More than 90 days overdue | 0.00 | Correct |
| Total overdue | 17,765.64 | Correct |
| Disputed | 1,084.06 | Correct |
| Harbourline balance | 10,211.79 | Correct |

Other checks:
- Harbourline Hotels Group is the largest customer exposure.
- Its balance is entirely overdue.
- Its oldest invoice is 72 days overdue.
- It is the only customer with an invoice exceeding 60 days overdue.
- Its balance represents approximately 27.7% of total owed.
- Its balance represents approximately 57.5% of total overdue.
- Total overdue plus not-yet-due plus disputed equals total owed.
- The age-band percentages are consistent with the stated rounding explanation.

One positive observation: The financial table is internally consistent. I did not identify an incorrect monetary amount in the supplied summary.

**→ Decision: checked, not a problem.** I re-added all 40 rows and got the same results: every amount, 27.7% and 57.5%, and the overdue bands at one decimal place adding to 48.1% against 48.2%, as line 24 says.

## 4. Overall independent assessment
Based on the grading guide in goal.md:

| Criterion | Assessment | Reason |
| --- | --- | --- |
| 1. True to sources | 1 – Not yet | Incorrect invoice count and incorrect reminder-stage counts. Policy claims remain unverified. |
| 2. Total owed and overdue | 3 – Exceeds | All financial amounts and age bands reconcile. |
| 3. Largest exposure | 3 – Exceeds | Correct customer, balance, proportions and overdue context. |
| 4. Credit policy | Not independently gradable | Policy document missing; application counts contain confirmed errors. |
| 5. Fit for a bank | Not fully verifiable | Plain business English and clear structure, but actual one-page rendering cannot be confirmed from Markdown alone. |

**→ Decision:**
- **Criterion 1: rejected.** The invoice count and the stage counts are right (Findings 1 to 5), and every policy claim matches the policy (Findings 6 to 11). The stage line's wording needs fixing so nobody reads it as ChatGPT did.
- **Criteria 2 and 3: checked, not a problem.** Agreed.
- **Criterion 4: rejected.** The policy was checked, and the counts are correct.
- **Criterion 5: accepted** for the one-page point only. Confirm it fits on one page in the PDF copy (`bank-summary.pdf`) before Rosa signs.

## 5. Final reviewer verdict
Independent review result
Not ready for sign-off

The summary has a sound financial foundation, but its operational reporting contains multiple factual errors.

My priority list before Rosa signs:
1. Correct the 40-open-invoice statement.
2. Reconcile all five reminder-stage counts against the ledger.
3. Verify Harbourline's credit limit against the customer list.
4. Verify every cited policy requirement against the original policy.
5. Recheck the final document's one-page layout.

Important distinction: I have not classified every unverified policy statement as false. They are evidence gaps, not confirmed policy violations.

My strongest finding is that the reminder-stage counts are demonstrably wrong. Under the grading guide, that alone prevents the summary from achieving a passing score for source accuracy.

I would not recommend submitting this version to the bank until those issues have been resolved.

**→ Decision:**
1. **Rejected** (see Finding 1). Optional wording: "40 unpaid invoices (one of them disputed)".
2. **Accepted as a wording fix only.** The counts reconcile to the ledger (15 overdue invoices, each counted once). Reword line 39 as bands.
3. **Checked, not a problem.** The limit is 25,000 in `customers.csv`.
4. **Checked, not a problem.** Every cited section matches version 4.0.
5. **Accepted.** Check the PDF copy is one page.

Verdict: **rejected.** The summary has no factual error. The one real change from this review is to reword the reminder-stage line (line 39) so each stage reads as a band.
