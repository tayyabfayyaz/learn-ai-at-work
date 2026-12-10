# Step 07 notes: One Setup for the Month-End

## What I did

In this step I joined the features I already use into one setup for Copperleaf's month-end receivables report, ran it for October and tested it by its results.

- **Instructions.** `work/month-end/instructions.md` names the five inputs (invoices, payments, customers, the policy and the corrections file) and the rules: apply a payment only on an exact match of payer, reference and amount, or when `corrections.csv` confirms it (policy 8.1); hold everything else as unallocated; age every open invoice as of the run date; keep disputed invoices out of the bands; draft only, send nothing; and say at the top which files and policy version were used.
- **Corrections file.** `work/month-end/corrections.csv` started with four rows from Rosa's decisions in step 02 (PAY-9035, PAY-9036 and the two halves of PAY-9038).
- **Script and skill.** Claude wrote `work/month-end/build_report.py`, which I checked by its results, not by reading it, and `work/month-end/skill/copperleaf-month-end/SKILL.md`, which runs it and stops without sending.
- **First run (run date 2026-11-02).** Total open 36,878.25, disputed 1,084.06, unallocated 2,413.22. Every figure matched my checked step 02 figures. The hold list (Harbourline only, one invoice 72 days overdue) matched policy 4.1.
- **Correction by hand.** Ben confirmed by phone that PAY-9037 pays INV-4220. I added one row to `corrections.csv` and ran it again. Total open, the 1-30 band and the unallocated total each fell by 495.46, and nothing else changed.
- **Fresh thread.** I added the skill to the project and ran it in a fresh thread. It gave the same report.
- **Approval.** `work/test-and-approval.md` records the four tests and Rosa's approval of the instructions, skill, script and corrections file, dated 10 December 2026.

## Final assessment: Books for All

*Drafted by Claude for Tayyab, read and approved by him on 10 December 2026.*

### Part A. Is the work good?

Three checks before Amara approves:

| Check | Who or what does it |
| --- | --- |
| 1. Every payment sorted as "books" is checked against the grant letter's definition (moving books means fuel, van hire and drivers' pay; vehicle repairs are other costs). | Bilal, by hand, without the AI, from the bank lines and the grant letter |
| 2. The totals and the share are worked out again from the sorted sheet, and the document and the slides are checked to show the same figures. | Code on the cloud computer re-adds the sheet; Amara opens both files and compares the figures |
| 3. The books-given figure is compared with Chen's list. | Chen, by hand |

Check 1 would have caught the van repair, because a repair is not fuel, van hire or drivers' pay. Checks 2 and 3 would not: the sum was right, only the category was wrong.

### Part B. Whose name is on it?

The report goes out from a mailbox the charity owns, such as reports@booksforall, never from Bilal's personal address. The bank lines are read with read-only access that belongs to the charity: it can download the lines and see balances, but it can't pay, move money or change payees. These must be settings, not sentences: bank access is read-only, the AI has no connection that can send email, and only Amara and the treasurer can send from the charity's mailbox.

### Part C. Whose word does the worker take?

Amara's approval, posted in the charity's approvals channel:

> I approve the March donor report, the document and the four slides made in the same run: spending to date $40,000.00, of which $32,800.00 (82 percent) on buying, moving and giving books. This approves this version only. Any change needs a new approval. Amara, chair, [date].

If Amara is away, one other named trustee who did not prepare the report may approve, in the same channel and in the same words. Bilal can't approve, because he prepares it. If nobody who may approve is there on the day, the report waits, and Bilal tells the donors it will be a few days late. It is never sent unapproved.

### Part D. The setup

| Need | Part |
| --- | --- |
| The charity's rules (grant condition, who approves, never send) | Project instructions. The Team plan doesn't offer projects yet, so, as Nisha's firm did, the project goes in one person's own Claude account, with its results saved to the shared drive |
| The sorting method | A skill, with the grant letter's definition in it |
| The month's files (bank lines, Chen's list) | The shared drive, connected |
| Sorting and adding 300 payments | Code that Claude writes and runs on the cloud computer, the same way every time |
| The report itself | A document and slides made in one run from one set of figures |
| When it runs | A scheduled task on the first day of each month |

The bank lines should live in the charity's shared drive, put there by the bank's export, not on Bilal's laptop. A folder on a laptop is reachable only while that laptop and the app are open, so the job couldn't run on the first of the month without him.

When the van repair is found a week later:

1. The method changes, not a file: the skill gets the rule "vehicle repairs are other costs, as the grant letter says".
2. The March job runs again. The document and the slides are both rebuilt from the same figures: books $31,600.00, 79 percent.
3. The checks in Part A are done again.
4. Amara approves the new version by name and figure, and says it replaces the first one.
5. The new report goes to every donor who had the first one, from the charity's mailbox, with a note that says it replaces the March report, the share is 79 percent, not 82, why, and what the charity will do about being below the foundation's 80 percent condition.

### Part E. What stays with people?

| The setup does | A person must still do |
| --- | --- |
| Reads the month's bank lines and Chen's list | Write and change the rules and the method |
| Sorts and adds the 300 payments | Check the categories against the grant letter, without the AI |
| Builds the document and the slides from one set of figures | Approve each report by name, month and figure |
| Runs on the first of the month | Send the report and answer the donors |
| | Decide what to do when the share is under 80 percent |

I wouldn't let the setup send the report by itself. The March report would have passed every automatic test and still been wrong. And the 80 percent condition is about the foundation's money, so a person has to read it before the charity's name goes on it.

### Part F. What the design still trusts

1. That Bilal sorts new kinds of payment correctly. The skill only knows the kinds it has seen.
2. That the bank's export is complete on the first of the month, as Northgate's early download wasn't.

To stop trusting the second, the run would wait until the bank's statement for the month is out and compare its closing balance first. That costs a few days on every report.

## Discussion questions (core)

*Drafted by Claude for Tayyab, read and approved by him on 10 December 2026.*

**1. Which of Hamza's six steps did the setup remove, shorten or leave alone?**

It removed the copying: downloading (the files sit in the shared drive), matching the 3,400 lines (code on the cloud computer), working out the leftovers and the figure, and typing the memo and slides (the artifacts are updated by each run). It shortened the review: Sana still reviews, but about an hour, plus Hamza's two hours of tests. It left the people's part alone: approving by name and figure, and sending to Dana. So most of the 17 hours went on copying and matching, not on judgement. It was the same at Copperleaf: the script does the adding up, and my time went on checking.

**2. Two parts, and what would have gone wrong on Wednesday without each.**

- **The project instructions.** They held Tuesday's new rule (slide 2 shows reconciled cash beside the minimum). Without them, Wednesday's rerun would have lost that rule, or Hamza would have had to remember to paste it.
- **The shared drive.** The morning bank check saved the new download there, and the rerun read it from there. Without it, the files would have been only in Hamza's folder, the check couldn't have run unattended, and the returned check would have been found by Dana's bank, not by the firm.

**3. What rule links Sana stopping both of Hamza's edits, and when is a fix by hand right?**

Fix the cause, not the copy. A figure or rule lives in several places and comes back next month, so the fix goes where every run reads it (the instructions, or a fresh run from the newest data), then the setup rebuilds every piece. On Wednesday the figure was in six places. A fix by hand is right only when the setup reads it: a confirmed fact the rules can't work out, written in a file every run applies. That's what my `corrections.csv` is. Ben's phone call became one row, and the next run picked it up.

**4. What could each approver know before signing, and how?**

Nisha, on Tuesday, could know that the figure of $198,300.00 added up, that 20 pairs matched the bank, that the nine leftovers were in the ledger, that the pieces she opened agreed, and that Sana had reviewed it. She knew from Hamza's tests and Sana's review. She couldn't know about the returned check, because nobody compared the closing balance with the bank's own statement. Sana, on Wednesday, could know the new figure ($194,850.00), the unrecorded item, that the status was NOT READY, and that the rerun pieces agreed, from the morning check's report, the rerun and Hamza's four tests done again. Her approval named the figure and the item, and said the pack replaced Tuesday's.

**5. Which of Hamza's tests was badly designed, and what should every approval require?**

The arithmetic test. He re-added the figure with a calculator, but he started from the closing balance in Claude's own run note, so he checked Claude against Claude. Every reconciliation approval should need the closing balance compared with the bank's own statement, a source the AI didn't produce, and a stop if they differ or there's no statement.

**6. What should Nisha tell Walter on Monday?**

Sending: prepare only, for now. Tuesday's pack was READY and above the minimum and was still wrong, so "send if READY" would have sent a wrong pack straight to Tom. Look again after thirty runs, not three. Price: charge for the service, about $1,200 a month for each company, because preparing got cheap but being responsible for the work didn't. Before anything goes to the bank directly, she needs Walter's written permission and a label on each pack saying it's a prepared reconciliation, not an audit. What could still go wrong: several companies have problems on the same Friday while Sana is away, or two payments of the same amount on the same day get paired the wrong way round. The morning bank check would catch a change at the bank, and the named approver catches the rest, but only if there's time to read every pack.

## Time taken

*I taken around 3.5 hours to complete this step-07 with the self test and check the AI result to validate through files.*

## Check yourself

*my score in this self check exam 11/13, the wrong question is 3, and 6*

## Reflection

*What you learn? I learn lot of things means that how to cover the all 6 steps in one.*
*what was hard and how you got pass it? No, in this step aver all nothing is hard but some places where I stuck for some times but I did it complete.*
*what you will learn next on your own? I want to learn next to build the large SKILLS properly.*