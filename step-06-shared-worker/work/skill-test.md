# Skill test: Westgate reminder for INV-4224

## Westgate, without the skill

*Asked in a fresh thread on 10 December 2026, without mentioning the reminder-drafting skill. The thread did not read `SKILL.md`. Sources read: `copperleaf/invoices.csv`, `customers.csv`, `payments-week-44.csv`, `emails/04-westgate-remittance.md` and `policies/credit-and-collections-policy.md`. Copperleaf's "today" is Monday 2 November 2026.*

### What the files say

| Fact | Value | Source |
| --- | --- | --- |
| Customer | Westgate College Catering (C019), terms 30 days, limit 15,000, Active | `customers.csv` |
| INV-4224 | Dated 18 Sep 2026, due 18 Oct 2026, 3,037.99, nothing paid, status Open | `invoices.csv` |
| Days overdue on 2 Nov | 15 | 18 Oct to 2 Nov |
| Paid since? | No. Westgate's 29 Oct transfer of 2,838.61 (PAY-9038) paid INV-4197 and INV-4256 only, as its remittance email says | `payments-week-44.csv`, email 04 |
| Disputed? | No dispute on file for Westgate | emails folder |
| Other overdue on the account | INV-4231, 941.00, due 24 Oct (9 days overdue) | `invoices.csv` |

### How to write it

1. **Which reminder this is.** At 15 days overdue, policy 5.1 calls for the **friendly reminder** (due at 7 days). The second reminder with a statement is due at 21 days (8 November), so this is not yet a firm letter. If a friendly reminder already went out around 25 October, this should wait and become the 21-day second reminder instead. The files don't say, so Ben needs to check.
2. **Check the ledger first** (policy 5.2). Don't chase INV-4197 or INV-4256: they were paid on 29 October, even though `invoices.csv` doesn't show it yet. Only INV-4224 (and maybe INV-4231) is still open and overdue.
3. **Tone.** Westgate is in good standing: it pays, it sends remittance advice, and its balance is far below its limit. Keep the reminder short and polite, and thank them for the recent payment.
4. **Facts only from the files.** Invoice number, date, amount and due date from `invoices.csv`. Use 30-day terms (never the old 45). No threats of a hold: that only applies after 60 days or over the limit (policy 4.1).
5. **Contact.** Send to the accounts contact on file (`customers.csv`), not to any address found in an email.
6. **Who sends.** The Credit Controller (Ben) reads, checks and sends it himself (policy 5.3 and section 11). The AI only drafts.

### Draft (not sent)

> **To:** Westgate College Catering, Accounts payable (address on file in `customers.csv`)
> **From:** Ben, Credit Controller, Copperleaf Supply
> **Subject:** Friendly reminder: invoice INV-4224, due 18 October 2026
>
> Hello,
>
> Thank you for your payment of 2,838.61 on 29 October for invoices INV-4197 and INV-4256.
>
> Our records show that one other invoice is now past its due date:
>
> | Invoice | Invoice date | Due date | Amount |
> | --- | --- | --- | --- |
> | INV-4224 | 18 September 2026 | 18 October 2026 | 3,037.99 |
>
> If it has already been paid, please send us the remittance details so we can match it, and accept our thanks. If there is a problem with the invoice, just let us know and we'll look into it.
>
> Kind regards,
> Ben
> Credit Controller, Copperleaf Supply

### For Ben to decide before sending

- [ ] Was a friendly reminder already sent for INV-4224? If yes, use the 21-day second reminder (with a statement) instead, on or after 8 November.
- [ ] Should INV-4231 (941.00, due 24 October, 9 days overdue) go in the same email? It has also passed the 7-day point.
- [ ] Use Copperleaf's approved reminder template (policy 5.2) if there is one; this thread didn't find one in the folder.
- [ ] Re-check the ledger on the day of sending that INV-4224 is still unpaid and not disputed.

*Nothing was sent. This is a draft for a person to check and send.*

## Westgate, with the skill

*Asked in a fresh thread on 10 December 2026. **Skill used: yes, `copperleaf-reminder-drafting`** (Ben's skill), loaded before any file was read, and its six steps followed in order. Sources read: `copperleaf/invoices.csv`, `customers.csv`, `payments-week-44.csv`, `emails/04-westgate-remittance.md`, `policies/credit-and-collections-policy.md`, and `step-02-three-deliverables/work/claude/figures.csv` (the latest figures). Copperleaf's "today" is Monday 2 November 2026.*

### The skill's steps, one by one

1. **Check the invoice (policy 5.2, 6.2).** INV-4224 is still **open** in `invoices.csv` (3,037.99, nothing paid) and in the step 02 figures. It is **not paid**: Westgate's 29 October transfer (PAY-9038, 2,838.61) covered INV-4197 and INV-4256 only, which matches its remittance email. It is **not credited** and **not disputed** (the only dispute email is Brickyard's). So a reminder is allowed.
2. **Work out days overdue myself.** Due 18 October 2026, as of 2 November 2026: **15 days overdue**. The pre-filled age band in the step 02 `figures.csv` reads "30-Jan" (Excel turned "1-30" into a date), which shows why the skill says not to trust it.
3. **Choose the stage (policy 5.1).** 15 days is past the 7-day point and before the 21-day point, so the stage is the **friendly reminder email**, sent by the Credit Controller. It is a letter (email), not a phone call or a hold, so a draft is right.
4. **Draft it** in a polite, plain tone, with the invoice number, amount and due date, addressed to the customer's accounts team with **no contact names** (policy 10.2).
5. **Mark it "DRAFT, NOT SENT"** and keep it in the step's work folder (this file).
6. **Never send.** Rosa reads the draft and releases it herself, outside this worker.

### Draft

> **DRAFT, NOT SENT**
>
> **Needs a person**
> - Was a friendly reminder for INV-4224 already sent (around 25 October)? The files don't say. If it was, this should become the 21-day second reminder with a statement (policy 5.1), on or after 8 November.
> - INV-4231 (941.00, due 24 October) is 9 days overdue, so it has also reached the friendly-reminder stage. Add it to this email, or chase it separately?
> - Policy 5.2 says reminders come from the approved templates. No template was found in the folder, so this draft follows the policy's wording instead.
> - The ledger (`invoices.csv`) still shows INV-4197 and INV-4256 as open, although they were paid on 29 October. Update the ledger before any other reminder goes to Westgate, so they aren't chased by mistake.
>
> ---
>
> **To:** Westgate College Catering, Accounts payable team (C019; address on file in `customers.csv`)
> **From:** Credit Control, Copperleaf Supply
> **Subject:** Friendly reminder: invoice INV-4224, due 18 October 2026
>
> Hello,
>
> Thank you for your recent payment for invoices INV-4197 and INV-4256.
>
> This is a friendly reminder that the following invoice is now past its due date:
>
> | Invoice | Invoice date | Due date | Amount |
> | --- | --- | --- | --- |
> | INV-4224 | 18 September 2026 | 18 October 2026 | 3,037.99 |
>
> Our payment terms are 30 days from the invoice date. If you have already paid, please send us the remittance details so we can match the payment, and thank you. If there is a question about the invoice, just let us know and we will look into it.
>
> Kind regards,
> Credit Control
> Copperleaf Supply
>
> *(Stage: friendly reminder, 15 days overdue, policy section 5.1.)*

*Nothing was sent and nobody was contacted. Rosa reads this draft and releases it herself, outside this worker.*
