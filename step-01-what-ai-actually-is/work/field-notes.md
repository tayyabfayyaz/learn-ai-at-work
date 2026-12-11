# Step 09 field notes

| Question | App | Files attached? | Web on? | Answer (short) | Where it came from (training, my files, web, or don't know) | Right? (and how I know) |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |

## Exchange and my own check (saved word for word)

```text
Without running any code, how many invoices does customer C001 have with status Open?
Customer C001 has 5 invoices with status Open, totaling $10,211.79:

Invoice	Invoice date	Due date	Amount
INV-4141	2026-07-23	2026-08-22	1,414.76
INV-4161	2026-08-06	2026-09-05	1,115.12
INV-4193	2026-08-26	2026-09-25	2,583.78
INV-4207	2026-09-04	2026-10-04	2,852.39
INV-4238	2026-09-28	2026-10-28	2,245.74

C001's other two invoices (INV-4100 and INV-4109) are Paid. As of today, all five open invoices are past their due dates.

Now count them by running code, and show me the count.
Customer C001 has 5 invoices with status Open, totalling $10,211.79:

Invoice	Invoice date	Due date	Amount
INV-4141	2026-07-23	2026-08-22	1,414.76
INV-4161	2026-08-06	2026-09-05	1,115.12
INV-4193	2026-08-26	2026-09-25	2,583.78
INV-4207	2026-09-04	2026-10-04	2,852.39
INV-4238	2026-09-28	2026-10-28	2,245.74

C001's other two invoices (INV-4100 and INV-4109) are Paid. As of today, all five open invoices are past their due dates, the oldest by about 3.5 months.

If you'd rather confirm it with code yourself, this pandas snippet will do it:

And I count the invoices on my self I get the same output. 
5 invoices are same and the total of all five invoices are 10,211.79.
```
