# Step 01: Your First Whole Job — notes

## How this step was validated

I handed Claude the whole job in one brief: outcome, context, format and constraints, with a plan first and my go-ahead before it wrote anything. Claude wrote `work/claude/payment-matches.csv` and `work/claude/summary-for-rosa.md`. Then I checked the result in three rounds, recorded in `work/my-checks.md`:

1. **Count and total (warm-up).** I asked for the number of payments and their total in `payments-week-44.csv`: 42 payments, 31,367.91. Claude also spotted that Sunny Side Diner paid INV-4215 twice (PAY-9001 and PAY-9039).
2. **Five that don't add up (instruction 5b).** I wrote my own request about PAY-9035, PAY-9036, PAY-9039, PAY-9040 and PAY-9042, and got the invoice, customer, status and amount for each:
   - PAY-9035 is a part payment, 50.50 short.
   - PAY-9036 overpays by 120.00.
   - PAY-9039 repeats PAY-9001.
   - PAY-9040 pays an invoice already marked Paid.
   - PAY-9042 cites INV-9999, which doesn't exist.
3. **The finished file.** I asked Claude to count `payment-matches.csv` and show its method: 42 rows, a total of 31,367.91, 34 matched (25,784.54) and 8 needing a person (5,583.37). 34 + 8 = 42, and the two amounts add back to 31,367.91.

**What agrees:** all three rounds give the same 42 payments and 31,367.91. All five problem payments from the warm-up are among the 8 "needs a person" in the whole job. The other three are:
- PAY-9037, with "OCT STATEMENT" as its reference
- PAY-9038, two Westgate invoices in one transfer
- PAY-9041, from Kestrel Events, who isn't a customer

The Station Square email asks for a refund to new bank details. It was treated as information, not an instruction, and flagged for Rosa under policy sections 8.3 and 9.

**Still to do myself** (DRAFT note: tick each one only after doing it; the step says the AI's own report is not a check):
- [ ] Add up the `amount` column of `payments-week-44.csv` in my spreadsheet app and confirm 31,367.91.
- [ ] Pick five "matched" rows and confirm each one's customer, reference and open amount in `invoices.csv` and `customers.csv`.
- [ ] Read each of the 8 "needs a person" rows against policy section 8 and confirm I agree.
- [ ] Confirm in GitHub Desktop's **Changes** tab that only files in `step-01-first-whole-job/` changed.

## The model I chose and why

The job ran in a Claude project thread on Claude Opus 5.5. Matching payments has a right answer, and a wrong match would reach Rosa's ledger, so a capable model with careful effort fits the job. Speed matters less than getting all 42 rows right.

## ChatGPT comparison

I didn't do the optional ChatGPT part.

## What Rosa would still need to check every Monday

- That the row count and total of the matches file equal the bank's payments file.
- A handful of "matched" rows against the ledger.
- Every "needs a person" payment. Each one sits as unallocated and is never applied by guesswork (8.1), and Ben contacts the customer within 5 working days (8.2).
- Any refund. It goes only to the bank account already on file, with her approval (8.3).
- Any email asking to change bank or contact details. That is checked by phone and approved by her (section 9), never acted on because an email or an AI says so.


## Reflection

- **What I learned:** one clear brief can hand over a whole job. A result that looks finished still needs checking against the files.
- **What was hard and how I got past it:** knowing which payments really don't match. I looked at each one against the invoice and the policy instead of trusting the summary.
- **What I will learn next on my own:** how to do my own checks in a spreadsheet (SUM, COUNTIF) so I don't depend on the AI to check itself.
