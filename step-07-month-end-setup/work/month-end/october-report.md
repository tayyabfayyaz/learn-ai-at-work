# Copperleaf month-end receivables report: October 2026

**DRAFT: not checked, not sent.**

- Run date: 2026-11-02
- Inputs:
  - `copperleaf/invoices.csv`
  - `copperleaf/payments-week-44.csv`
  - `copperleaf/customers.csv`
  - `copperleaf/policies/credit-and-collections-policy.md`
  - `step-07-month-end-setup/work/month-end/corrections.csv`
- Policy version: 4.0 (effective from 1 March 2026)
- Corrections: 5 row(s) read, 5 applied

## Totals

| | Amount |
| --- | ---: |
| **Total open** | **36,382.79** |
| not yet due | 18,028.55 |
| 1-30 | 11,946.45 |
| 31-60 | 3,908.97 |
| 61-90 | 1,414.76 |
| over 90 | 0.00 |
| Disputed (outside the bands) | 1,084.06 |

Check: bands 35,298.73 + disputed 1,084.06 = 36,382.79; total open 36,382.79. Adds up.

## Disputed invoices

- INV-4199, Brickyard Bistro: 1,084.06 (due 2026-09-30)

## Payments applied

| Payment | Invoice | Amount | How |
| --- | --- | ---: | --- |
| PAY-9020 | INV-4240 | 259.83 | exact match |
| PAY-9023 | INV-4227 | 186.25 | exact match |
| PAY-9024 | INV-4239 | 174.97 | exact match |
| PAY-9028 | INV-4264 | 1,318.72 | exact match |
| PAY-9034 | INV-4181 | 221.09 | exact match |
| PAY-9001 | INV-4215 | 792.45 | exact match |
| PAY-9002 | INV-4258 | 401.77 | exact match |
| PAY-9003 | INV-4216 | 520.91 | exact match |
| PAY-9004 | INV-4255 | 1,637.58 | exact match |
| PAY-9006 | INV-4260 | 467.51 | exact match |
| PAY-9008 | INV-4252 | 1,075.65 | exact match |
| PAY-9014 | INV-4243 | 852.14 | exact match |
| PAY-9021 | INV-4257 | 1,224.34 | exact match |
| PAY-9022 | INV-4200 | 1,271.27 | exact match |
| PAY-9027 | INV-4187 | 1,467.27 | exact match |
| PAY-9029 | INV-4244 | 615.76 | exact match |
| PAY-9030 | INV-4254 | 734.17 | exact match |
| PAY-9032 | INV-4228 | 156.56 | exact match |
| PAY-9035 | INV-4247 | 50.49 | correction (Rosa, 2026-11-02) |
| PAY-9007 | INV-4235 | 270.69 | exact match |
| PAY-9013 | INV-4210 | 186.43 | exact match |
| PAY-9015 | INV-4232 | 218.28 | exact match |
| PAY-9025 | INV-4236 | 773.06 | exact match |
| PAY-9036 | INV-4242 | 281.05 | correction (Rosa, 2026-11-02) |
| PAY-9037 | INV-4220 | 495.46 | correction (Ben, 2026-11-02) |
| PAY-9005 | INV-4259 | 1,678.28 | exact match |
| PAY-9010 | INV-4226 | 1,536.39 | exact match |
| PAY-9011 | INV-4248 | 1,946.95 | exact match |
| PAY-9012 | INV-4253 | 941.76 | exact match |
| PAY-9016 | INV-4118 | 511.09 | exact match |
| PAY-9019 | INV-4246 | 765.27 | exact match |
| PAY-9031 | INV-4230 | 566.42 | exact match |
| PAY-9033 | INV-4267 | 542.52 | exact match |
| PAY-9038 | INV-4197 | 1,395.69 | correction (Rosa, 2026-11-02) |
| PAY-9038 | INV-4256 | 1,442.92 | correction (Rosa, 2026-11-02) |
| PAY-9009 | INV-4241 | 881.14 | exact match |
| PAY-9017 | INV-4229 | 469.86 | exact match |
| PAY-9018 | INV-4249 | 696.54 | exact match |
| PAY-9026 | INV-4263 | 421.62 | exact match |

## Unallocated payments (total 1,917.76)

| Payment | Received | Payer | Reference | Held | Why |
| --- | --- | --- | --- | ---: | --- |
| PAY-9040 | 2026-10-26 | Quarry Lane Café | INV-4122 | 152.91 | INV-4122 is not open (already paid or cleared) |
| PAY-9041 | 2026-10-27 | KESTREL EVENTS LTD | KESTREL 2211 | 640.00 | reference is not a known invoice |
| PAY-9036 | 2026-10-28 | Station Square Kiosks | INV-4242 | 120.00 | left over after the confirmed correction (policy 8.1) |
| PAY-9042 | 2026-10-29 | Little Fern Café | INV-9999 | 212.40 | reference is not a known invoice |
| PAY-9039 | 2026-10-30 | Sunny Side Diner | INV-4215 | 792.45 | INV-4215 is not open (already paid or cleared) |

## Five largest balances against credit limits

| Customer | Balance | Credit limit | Used |
| --- | ---: | ---: | ---: |
| C001 Harbourline Hotels Group | 10,211.79 | 25,000.00 | 41% |
| C015 The Lantern Room | 6,484.91 | 7,000.00 | 93% |
| C019 Westgate College Catering | 4,699.53 | 15,000.00 | 31% |
| C024 Maple Court Care Home | 2,417.84 | 7,000.00 | 35% |
| C007 Saltmarsh Inn | 2,157.01 | 10,000.00 | 22% |

## Accounts that meet the hold rule (policy 4.1)

Proposed only. Ben proposes a hold and Rosa approves it (policy 4.3).

- C001 Harbourline Hotels Group: 1 invoice(s) more than 60 days overdue (oldest 72 days)

## Invoices at the final-notice stage (45 to 60 days overdue, policy 5.1)

Rosa signs and sends any final notice. This report sends nothing.

- INV-4161, Harbourline Hotels Group: 1,115.12, 58 days overdue

## Needs a person

- Unallocated PAY-9040 (Quarry Lane Café, 152.91): INV-4122 is not open (already paid or cleared).
- Unallocated PAY-9041 (KESTREL EVENTS LTD, 640.00): reference is not a known invoice.
- Unallocated PAY-9036 (Station Square Kiosks, 120.00): left over after the confirmed correction (policy 8.1).
- Unallocated PAY-9042 (Little Fern Café, 212.40): reference is not a known invoice.
- Unallocated PAY-9039 (Sunny Side Diner, 792.45): INV-4215 is not open (already paid or cleared).
