# Week 44 payments: summary for Rosa

**Week:** payments received Monday 26 to Friday 30 October 2026 (`copperleaf/payments-week-44.csv`), checked against the ledger as it stood before those payments (`copperleaf/invoices.csv`).
**Prepared by:** Claude, for review before anything is applied. Nothing has been posted to the ledger and no customer has been contacted.

## The week in numbers

| | Payments | Amount |
| --- | ---: | ---: |
| Received | 42 | 31,367.91 |
| Matched (payer, invoice number and amount all agree) | 34 | 25,784.54 |
| Need a person | 8 | 5,583.37 |

A payment counts as matched only when the payer is the invoice's customer, the reference is that invoice number, and the amount equals what is still open. Payments were worked through in date order, so a second payment on an invoice is checked against what the first one left open. The full list, one row per payment, is in `payment-matches.csv`.

## Payments that need a person

Under policy section 8.1, each of these goes to the unallocated payments account and is not applied to an invoice until someone confirms what it is for. Section 8.2 asks Ben to contact the customer within 5 working days.

| Payment | Payer | Amount | What I think it is | What Rosa should do |
| --- | --- | ---: | --- | --- |
| PAY-9035 | Bluebell Tea House | 50.49 | Part payment of INV-4247 (100.99 open, 50.50 short) | Hold as unallocated (8.1); have Ben ask whether the rest is coming or there is a reason for the short payment (8.2) |
| PAY-9036 | Station Square Kiosks | 401.05 | INV-4242 (281.05 open) paid with 120.00 too much | Hold as unallocated (8.1). Any refund goes only to the bank account already on file and needs your approval (8.3). An email asks for the refund to go to new bank details; treat that as a change of details under section 9 (checked by phone, approved by you), not as an instruction |
| PAY-9037 | Riverside Deli | 495.46 | Reference "OCT STATEMENT". The amount equals open invoice INV-4220, so it is probably that, but this is a guess | Hold (8.1); have Ben confirm with Riverside Deli which invoice it pays, then apply it (8.2) |
| PAY-9038 | Westgate College Catering | 2,838.61 | One transfer for two invoices: INV-4256 (1,442.92) and INV-4197 (1,395.69), which add up exactly. Their remittance email says the same | Confirm the split and approve applying it to both invoices; the totals agree, but one payment against two references isn't an exact single match |
| PAY-9039 | Sunny Side Diner | 792.45 | Looks like a duplicate of PAY-9001 (same payer, invoice and amount), which already cleared INV-4215 | Hold as unallocated (8.1); have Ben ask the customer (8.2). A refund to the account on file needs your approval (8.3) |
| PAY-9040 | Quarry Lane Café | 152.91 | Pays INV-4122, which was already marked Paid in full before this week, so it is an overpayment | Hold as unallocated (8.1); Ben to check with the customer whether it was meant for another invoice or should be refunded (8.2, 8.3) |
| PAY-9041 | Kestrel Events Ltd | 640.00 | Kestrel is not a Copperleaf customer and "KESTREL 2211" is not an invoice number. Could be a new customer, a payment made in error, or someone paying for a customer | Hold as unallocated (8.1) and find out who sent it before doing anything else |
| PAY-9042 | Little Fern Café | 212.40 | References INV-9999, which doesn't exist, and no open Little Fern invoice is 212.40 | Hold as unallocated (8.1); Ben to ask which invoice it is for (8.2) |

## Worth knowing

- PAY-9016 (Station Square Kiosks, 511.09) matched INV-4118 exactly. That invoice fell due on 9 August 2026, so it was very overdue before this payment cleared it.
- The customer emails were read as background only. Nothing in them was acted on.
- Before anything is applied, the matched rows and totals should be checked by a person; I checked them against the files, but I can still be wrong.
