"""Build Copperleaf's month-end receivables report, following instructions.md.

Usage: python build_report.py 2026-11-02

Drafts a report only. It never sends anything and never changes an input file.
"""
import csv
import re
import sys
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

# Paths are worked out from where this file sits, so the run gives the same
# result whoever starts it and from whichever folder.
HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent.parent
INVOICES = REPO / "copperleaf" / "invoices.csv"
PAYMENTS = REPO / "copperleaf" / "payments-week-44.csv"
CUSTOMERS = REPO / "copperleaf" / "customers.csv"
POLICY = REPO / "copperleaf" / "policies" / "credit-and-collections-policy.md"
CORRECTIONS = HERE / "corrections.csv"

BANDS = ["not yet due", "1-30", "31-60", "61-90", "over 90"]
ZERO = Decimal("0.00")


def money(text):
    # Decimal, not float, so pennies never drift when hundreds of amounts are added.
    return Decimal(str(text).strip()).quantize(Decimal("0.01"))


def fmt(amount):
    return f"{amount:,.2f}"


def read_csv(path):
    # utf-8-sig tolerates the invisible marker Excel adds when it saves a CSV.
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def policy_details(path):
    # The report must name the policy version it followed, read from the
    # policy itself rather than typed in here, so a new version is noticed.
    text = path.read_text(encoding="utf-8")
    version = re.search(r"\|\s*Version\s*\|\s*([^|]+?)\s*\|", text)
    effective = re.search(r"\|\s*Effective from\s*\|\s*([^|]+?)\s*\|", text)
    return (version.group(1) if version else "NOT FOUND",
            effective.group(1) if effective else "NOT FOUND")


def band_for(days_overdue):
    if days_overdue <= 0:
        return "not yet due"
    if days_overdue <= 30:
        return "1-30"
    if days_overdue <= 60:
        return "31-60"
    if days_overdue <= 90:
        return "61-90"
    return "over 90"


def main():
    # A month-end report is always "as of" a stated date; guessing today's
    # date would make two runs of the same month disagree.
    if len(sys.argv) != 2:
        sys.exit("Stopped: give the run date, for example: python build_report.py 2026-11-02")
    run_date = date.fromisoformat(sys.argv[1])

    customers = {c["customer_id"]: c for c in read_csv(CUSTOMERS)}
    invoices = read_csv(INVOICES)
    payments = read_csv(PAYMENTS)
    corrections = read_csv(CORRECTIONS)
    policy_version, policy_effective = policy_details(POLICY)

    inv_by_no = {i["invoice_no"]: i for i in invoices}
    open_bal = {}
    for inv in invoices:
        bal = money(inv["amount"]) - money(inv["amount_paid"])
        if inv["status"].strip() != "Paid" and bal > ZERO:
            open_bal[inv["invoice_no"]] = bal

    corr_by_payment = defaultdict(list)
    for row in corrections:
        corr_by_payment[row["payment_id"].strip()].append(row)

    unallocated = []      # (payment, amount held, reason)
    needs_person = []     # plain-language lines for Rosa
    applied = []          # (payment_id, invoice_no, amount, how)
    corr_applied = 0
    payment_ids = {p["payment_id"].strip() for p in payments}

    # Date order means the earliest payment gets an invoice; a later copy of
    # the same payment then finds it closed and is held, not applied twice.
    for p in sorted(payments, key=lambda p: (p["date_received"], p["payment_id"])):
        pid = p["payment_id"].strip()
        amount = money(p["amount"])
        rows = corr_by_payment.get(pid)

        if rows:
            # A person confirmed these matches, so they win over the exact-match
            # test, but only if they still make sense against the ledger.
            total = sum((money(r["amount"]) for r in rows), ZERO)
            problems = []
            if total > amount:
                problems.append(f"corrections add up to {fmt(total)}, more than the payment")
            for r in rows:
                no = r["invoice_no"].strip()
                if not r["confirmed_by"].strip() or not r["date"].strip():
                    problems.append(f"row for {no} has no confirmed_by or date")
                elif open_bal.get(no, ZERO) < money(r["amount"]):
                    problems.append(f"{no} is not open for {fmt(money(r['amount']))}")
            if problems:
                needs_person.append(f"Correction for {pid} not applied: " + "; ".join(problems) + ".")
                unallocated.append((p, amount, "correction could not be applied"))
                continue
            for r in rows:
                no = r["invoice_no"].strip()
                open_bal[no] -= money(r["amount"])
                applied.append((pid, no, money(r["amount"]),
                                f"correction ({r['confirmed_by'].strip()}, {r['date'].strip()})"))
                corr_applied += 1
            left = amount - total
            if left > ZERO:
                unallocated.append((p, left, "left over after the confirmed correction (policy 8.1)"))
            continue

        # Exact match only (policy 8.1): payer, reference and amount must all
        # point at one open invoice. Anything looser would be guesswork.
        ref = p["reference"].strip()
        payer = p["payer_name"].strip()
        inv = inv_by_no.get(ref)
        if inv is None:
            unallocated.append((p, amount, "reference is not a known invoice"))
        elif open_bal.get(ref, ZERO) <= ZERO:
            unallocated.append((p, amount, f"{ref} is not open (already paid or cleared)"))
        elif customers.get(inv["customer_id"], {}).get("name", "").strip() != payer:
            unallocated.append((p, amount, f"payer does not match {ref}'s customer"))
        elif amount != open_bal[ref]:
            unallocated.append((p, amount, f"amount differs from {ref}'s open balance of {fmt(open_bal[ref])}"))
        else:
            open_bal[ref] = ZERO
            applied.append((pid, ref, amount, "exact match"))

    # A confirmed fix for a payment that isn't in this file can't be applied,
    # and a person should know it was skipped rather than lose it silently.
    for pid in corr_by_payment:
        if pid not in payment_ids:
            needs_person.append(f"Correction rows for {pid} not applied: no such payment in the payments file.")

    # Ageing. Disputed invoices sit outside the bands so they are never chased
    # or counted as ordinary overdue money (policy 6.2).
    band_totals = {b: ZERO for b in BANDS}
    disputed = []
    still_open = []
    for no, bal in open_bal.items():
        if bal <= ZERO:
            continue
        inv = inv_by_no[no]
        days = (run_date - date.fromisoformat(inv["due_date"])).days
        still_open.append((inv, bal, days))
        if inv["status"].strip() == "Disputed":
            disputed.append((inv, bal, days))
        else:
            band_totals[band_for(days)] += bal

    disputed_total = sum((b for _, b, _ in disputed), ZERO)
    total_open = sum((b for _, b, _ in still_open), ZERO)
    bands_sum = sum(band_totals.values(), ZERO)
    unalloc_total = sum((a for _, a, _ in unallocated), ZERO)
    adds_up = bands_sum + disputed_total == total_open

    # Balance means everything owed, due or not, disputed or not (policy
    # Appendix B), because that is what is measured against the credit limit.
    balance = defaultdict(lambda: ZERO)
    for inv, bal, _ in still_open:
        balance[inv["customer_id"]] += bal

    def name(cid):
        return customers.get(cid, {}).get("name", cid)

    def limit(cid):
        return money(customers.get(cid, {}).get("credit_limit", "0"))

    # Hold rule, policy 4.1: any invoice over 60 days overdue, or balance more
    # than 10 percent over the limit. Listed as a proposal: only Rosa approves a hold.
    holds = []
    for cid in sorted(balance):
        reasons = []
        late = [d for inv, _, d in still_open
                if inv["customer_id"] == cid and inv["status"].strip() != "Disputed" and d > 60]
        if late:
            reasons.append(f"{len(late)} invoice(s) more than 60 days overdue (oldest {max(late)} days)")
        lim = limit(cid)
        if lim > ZERO and balance[cid] > lim * Decimal("1.10"):
            reasons.append(f"balance {fmt(balance[cid])} is more than 10% over the limit of {fmt(lim)}")
        if reasons:
            holds.append((cid, "; ".join(reasons)))

    # Whether a disputed invoice counts towards a hold is a judgement, so it
    # goes to a person instead of being decided here.
    for inv, _, d in disputed:
        if d > 60:
            needs_person.append(f"{inv['invoice_no']} ({name(inv['customer_id'])}) is disputed and "
                                f"{d} days past due: decide whether it affects a hold.")

    # Final-notice stage, policy 5.1: from 45 days overdue until the 60-day hold.
    # Disputed invoices are never chased (policy 5.2).
    final_notice = sorted(
        [(inv, bal, d) for inv, bal, d in still_open
         if inv["status"].strip() != "Disputed" and 45 <= d <= 60],
        key=lambda x: -x[2])

    top5 = sorted(balance.items(), key=lambda kv: kv[1], reverse=True)[:5]

    for p, a, reason in unallocated:
        needs_person.append(f"Unallocated {p['payment_id']} ({p['payer_name'].strip()}, {fmt(a)}): {reason}.")

    # The report is named for the month that just ended, not the run month.
    month = run_date.replace(day=1) - timedelta(days=1)
    out = HERE / f"{month.strftime('%B').lower()}-report.md"

    L = []
    L.append(f"# Copperleaf month-end receivables report: {month.strftime('%B %Y')}")
    L.append("")
    L.append("**DRAFT: not checked, not sent.**")
    L.append("")
    L.append(f"- Run date: {run_date.isoformat()}")
    L.append("- Inputs:")
    for path in (INVOICES, PAYMENTS, CUSTOMERS, POLICY, CORRECTIONS):
        L.append(f"  - `{path.relative_to(REPO).as_posix()}`")
    L.append(f"- Policy version: {policy_version} (effective from {policy_effective})")
    L.append(f"- Corrections: {len(corrections)} row(s) read, {corr_applied} applied")
    L.append("")
    L.append("## Totals")
    L.append("")
    L.append("| | Amount |")
    L.append("| --- | ---: |")
    L.append(f"| **Total open** | **{fmt(total_open)}** |")
    for b in BANDS:
        L.append(f"| {b} | {fmt(band_totals[b])} |")
    L.append(f"| Disputed (outside the bands) | {fmt(disputed_total)} |")
    L.append("")
    L.append(f"Check: bands {fmt(bands_sum)} + disputed {fmt(disputed_total)} = "
             f"{fmt(bands_sum + disputed_total)}; total open {fmt(total_open)}. "
             f"{'Adds up.' if adds_up else 'DOES NOT ADD UP: stop and check.'}")
    L.append("")
    L.append("## Disputed invoices")
    L.append("")
    for inv, bal, d in disputed:
        L.append(f"- {inv['invoice_no']}, {name(inv['customer_id'])}: {fmt(bal)} (due {inv['due_date']})")
    if not disputed:
        L.append("- None")
    L.append("")
    L.append("## Payments applied")
    L.append("")
    L.append("| Payment | Invoice | Amount | How |")
    L.append("| --- | --- | ---: | --- |")
    for pid, no, a, how in applied:
        L.append(f"| {pid} | {no} | {fmt(a)} | {how} |")
    L.append("")
    L.append(f"## Unallocated payments (total {fmt(unalloc_total)})")
    L.append("")
    L.append("| Payment | Received | Payer | Reference | Held | Why |")
    L.append("| --- | --- | --- | --- | ---: | --- |")
    for p, a, reason in unallocated:
        L.append(f"| {p['payment_id']} | {p['date_received']} | {p['payer_name'].strip()} | "
                 f"{p['reference'].strip()} | {fmt(a)} | {reason} |")
    L.append("")
    L.append("## Five largest balances against credit limits")
    L.append("")
    L.append("| Customer | Balance | Credit limit | Used |")
    L.append("| --- | ---: | ---: | ---: |")
    for cid, bal in top5:
        lim = limit(cid)
        used = f"{(bal / lim * 100):.0f}%" if lim > ZERO else "no limit"
        L.append(f"| {cid} {name(cid)} | {fmt(bal)} | {fmt(lim)} | {used} |")
    L.append("")
    L.append("## Accounts that meet the hold rule (policy 4.1)")
    L.append("")
    L.append("Proposed only. Ben proposes a hold and Rosa approves it (policy 4.3).")
    L.append("")
    for cid, why in holds:
        L.append(f"- {cid} {name(cid)}: {why}")
    if not holds:
        L.append("- None")
    L.append("")
    L.append("## Invoices at the final-notice stage (45 to 60 days overdue, policy 5.1)")
    L.append("")
    L.append("Rosa signs and sends any final notice. This report sends nothing.")
    L.append("")
    for inv, bal, d in final_notice:
        L.append(f"- {inv['invoice_no']}, {name(inv['customer_id'])}: {fmt(bal)}, {d} days overdue")
    if not final_notice:
        L.append("- None")
    L.append("")
    L.append("## Needs a person")
    L.append("")
    for line in needs_person or ["Nothing."]:
        L.append(f"- {line}")
    L.append("")

    out.write_text("\n".join(L), encoding="utf-8")
    print(f"Draft written to {out.relative_to(REPO).as_posix()}. "
          f"Totals {'add up' if adds_up else 'DO NOT add up'}.")


if __name__ == "__main__":
    main()
