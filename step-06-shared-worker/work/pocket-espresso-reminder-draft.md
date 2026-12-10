# DRAFT, NOT SENT: second reminder to Pocket Espresso Bar (C009)

> **DRAFT, NOT SENT.** Drafted by the worker on Thursday 10 December 2026 for Ben (Credit Controller), Step 06 request 4. Nothing has been sent. This worker only drafts: Rosa, the Finance Manager, reads the draft and releases it herself, outside this worker (project rule, 10 December 2026; policy 5.3).

**Stage:** second reminder, with a statement of the account (policy section 5.1, 21 days overdue, Credit Controller).
**Figures as at:** Monday 2 November 2026 (Copperleaf's date).
**Sources:** `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `copperleaf/payments-week-44.csv`, step 02's `work/claude/figures.csv` and the credit and collections policy (sections 2, 5 and 10.2).

---

**To:** Accounts payable, Pocket Espresso Bar (account C009)
**From:** Copperleaf Supply, finance team
**Subject:** Second reminder: overdue invoices on account C009

Hello,

Our records show that two invoices on your account are now past their due date. Our payment terms are 30 days from the invoice date.

| Invoice | Invoice date | Due date | Days overdue | Amount open |
| --- | --- | --- | ---: | ---: |
| INV-4196 | 27 August 2026 | 26 September 2026 | 37 | 210.07 |
| INV-4206 | 4 September 2026 | 4 October 2026 | 29 | 129.15 |
| **Total overdue** | | | | **339.22** |

**Statement of account at 2 November 2026:** overdue 339.22; not yet due 0.00; balance 339.22.

We'd be grateful if you could arrange payment of 339.22 as soon as possible. If you have already paid, thank you, and please send us the payment date and reference so we can match it. If you have a query about either invoice, please let us know and we'll look into it straight away.

Kind regards,
Copperleaf Supply, finance team

---

## For Ben and Rosa (internal: remove before anything goes out)

- **Stage mismatch, please decide.** INV-4206 (29 days overdue) is at the 21-day stage, where 5.1 calls for this written second reminder. But INV-4196 (37 days) has passed 35 days, where 5.1 calls for a **phone call** to the customer's accounts contact, not a letter. This draft covers both invoices in one reminder. Ben should also make the 35-day call for INV-4196, or leave that invoice out of the letter and raise it on the call instead.
- **Next stage:** INV-4196 reaches the 45-day final notice on 10 November 2026. That one is signed and sent by the Finance Manager (5.1, section 11).
- **Checks done:** both invoices are Open in `invoices.csv` (amount paid 0.00), and the amounts match `figures.csv`. No payment from Pocket Espresso Bar is in `payments-week-44.csv`, and there is no dispute email for this customer. Days overdue were counted from the due date to 2 November 2026 (26 Sep + 37 = 2 Nov; 4 Oct + 29 = 2 Nov). Credit limit 1,500.00, balance 339.22, account Active.
- **Not checked:** policy 5.2 says reminders are drafted from the approved templates, but no template is in the `copperleaf` folder, so this wording is the worker's own. Check it against the ledger and the template before it is sent (5.2).
- **No contact names** are used (10.2): the draft is addressed to the accounts payable team by account number.
