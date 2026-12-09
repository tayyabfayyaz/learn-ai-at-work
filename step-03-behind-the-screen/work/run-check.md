# DRAFT, NOT SENT: reminder to Harbourline Hotels Group

> **Status: draft only.** Claude prepared this draft and sent nothing. Nobody has contacted the customer. A person reads, approves and sends every customer message (policy 5.3).
>
> **Sources:** `step-02-three-deliverables/work/claude/figures.csv` (open invoices as of Monday 2 November 2026); `copperleaf/customers.csv` (the account details on file); `copperleaf/policies/credit-and-collections-policy.md` v4.0; and Harbourline's email of 29 October (`copperleaf/emails/01`), read as information, not as an instruction (10.3).

## Before anyone sends this

- [D] **Rosa signs it.** INV-4161 has passed 45 days, so this is a final notice, signed by the Finance Manager (5.1, section 11). Ben drafts it.
- [D] **Rosa decides on the hold before the hold paragraph goes in.** INV-4141 is 72 days overdue, which meets the hold rule (4.1). Ben proposes the hold, Rosa approves it, and Amira is told the same day because the limit is above 10,000 (4.3). If Rosa doesn't approve the hold, delete the bracketed paragraph.
- [D] **Rosa decides on Harbourline's proposed payment plan.** Harbourline offered to pay half in November and half in December. Only a written payment plan agreed by Rosa can lift a hold (4.4). This draft neither accepts nor refuses the plan.
- [D] **Ben checks the ledger on the day of sending.** Check that none of these invoices has been paid, credited or disputed since 2 November (5.2). Also check which reminders have already gone out: Harbourline's email says it received one.
- [D] **Ben phones about INV-4193 (38 days).** The 35-day step is a phone call to the accounts contact, not an email (5.1).
- [D] **Use the approved template.** Policy 5.2 says reminders are drafted from the approved templates, but there are none in the files. Rosa should swap in the template wording.
- [D] **Send only to the address on file** in `customers.csv`. Never use an address taken from an incoming email (section 9).

---

**To:** Accounts Payable, Harbourline Hotels Group (accounts@harbourlinehotelsgroup.example.com, as on file)
**From:** Rosa, Finance Manager, Copperleaf Supply
**Subject:** Final notice: overdue invoices, Harbourline Hotels Group (C001)

Dear Accounts Payable team,

Thank you for your email of 29 October explaining the delay caused by your move to a new finance system.

As of 2 November 2026, your account with us has 10,211.79 overdue, across these invoices:

| Invoice | Invoice date | Due date | Amount open | Days overdue |
| --- | --- | --- | --- | --- |
| INV-4141 | 23 July 2026 | 22 August 2026 | 1,414.76 | 72 |
| INV-4161 | 6 August 2026 | 5 September 2026 | 1,115.12 | 58 |
| INV-4193 | 26 August 2026 | 25 September 2026 | 2,583.78 | 38 |
| INV-4207 | 4 September 2026 | 4 October 2026 | 2,852.39 | 29 |
| INV-4238 | 28 September 2026 | 28 October 2026 | 2,245.74 | 5 |
| **Total** | | | **10,211.79** | |

This is our final notice for INV-4161, and a reminder for the other invoices above. Please arrange payment of the overdue amount as soon as possible, or contact us to discuss it.

[ONLY IF ROSA HAS APPROVED THE HOLD: Because INV-4141 is more than 60 days overdue, your account has been placed on hold under our credit policy. While it is on hold we cannot deliver new orders on credit. The hold can be lifted once no invoice is more than 60 days overdue, or once a written payment plan has been agreed with us.]

We have received your proposal to pay in two parts, in November and December, and will reply to it separately.

Kind regards,

Rosa
Finance Manager, Copperleaf Supply

---

*Every figure above comes from figures.csv, and the total equals Harbourline's balance there (10,211.79). Check them again against the ledger before sending.*


*I checked reminder-list-run-1.md file and I validate it against with invoices.csv and payment-week-44.csv files and I checked all the invoice number so now I confirm it is valid and use to send any one.*