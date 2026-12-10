# Brief: overnight statement pack (Step 05)

## Outcome
For every Copperleaf customer with at least one invoice past its due date on
Monday 2 November 2026:
- a statement of the account, and
- where copperleaf/policies/credit-and-collections-policy.md section 5.1 calls
  for one, a draft reminder for the highest stage reached.
Rosa checks and signs them in the morning.

## Context (use only these files)
- step-02-three-deliverables/work/claude/figures.csv: open invoices and days
  overdue. Excel has damaged some cells in this copy (for example "30-Jan" for
  the 1-30 band). Read them for what they mean, and list anything you can't
  read safely under "Needs a person".
- copperleaf/customers.csv: customer IDs and names.
- copperleaf/policies/credit-and-collections-policy.md: the reminder schedule
  and every rule below.

## Rules
- Use the policy's schedule (5.1). Each reminder says which stage it is and
  which section it follows.
- Disputed invoices: leave them out of reminders (6.2), but show them on the
  statement marked "in dispute".
- The 45-day final notice is signed by the Finance Manager (5.1, 11).
- A hold at 60 days is proposed by the Credit Controller and approved by the
  Finance Manager (4.3). Show it as a proposal only.

## Format
- One Markdown file per customer in
  step-05-overnight-client-job/work/statement-pack/, named
  <customer_id>-<short-name>.md.
- Statement first. Draft reminder (if any) below it, headed
  "DRAFT, NOT SENT".
- step-05-overnight-client-job/work/statement-pack/index.md: a table of every
  customer in the pack with balance, stage and file name, then a
  "Needs a person" section.

## Constraints
- Draft only. Send nothing and contact nobody.
- Use only the files above.
- No contact names (policy 10.2). Address each letter to the customer's
  accounts team.
- If something doesn't fit the policy, write it under "Needs a person" in
  index.md instead of guessing.
- Change no other file. Never commit or push.

## Done when
Every overdue customer has a file, every file is in index.md, and every
reminder names its stage and section.

## Policy wording (quoted)
Exact wording of each section this brief cites, from
copperleaf/policies/credit-and-collections-policy.md (version 4.0, effective
1 March 2026). If anything above disagrees with these quotes, the policy wins.

**4.3 (credit holds)**
> 4.3 The Credit Controller proposes a hold. The Finance Manager approves it.
> For a customer whose limit is above 10,000, the Owner is told the same day.

**5.1 (reminder schedule)**
> 5.1 Overdue invoices are chased on this schedule, counted in days after the
> due date:
>
> | Days overdue | Action | Who |
> | --- | --- | --- |
> | 7 | Friendly reminder email | Credit Controller |
> | 21 | Second reminder, with a statement of the account | Credit Controller |
> | 35 | Phone call to the customer's accounts contact | Credit Controller |
> | 45 | Final notice, signed by the Finance Manager | Finance Manager |
> | 60 | Account placed on hold (section 4) | Finance Manager |

**6.2 (disputes)**
> 6.2 Reminders stop for a disputed invoice until the dispute is settled.
> Other invoices on the same account are still chased.

**10.2 (customer data and AI tools)**
> 10.2 Bank details are never uploaded to an AI tool. Contact names are
> removed or replaced with the customer's account number before data is shared
> with an AI tool, unless the tool is one the Owner has approved for that data.

**11 (who may approve what), the two rows this brief uses**
> | Decision | Credit Controller | Finance Manager | Owner |
> | --- | --- | --- | --- |
> | Place an account on hold | Propose | Approve | Told (limits above 10,000) |
> | Final notice (45 days) | Draft | Sign and send | |
