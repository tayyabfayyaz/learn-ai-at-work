# Step 02: memo review rounds

## Round 1

**Reviewer:** Claude, reading `work/claude/overdue-memo.docx` as Amira, Copperleaf's owner, would. The memo was not changed.

**Grade: 7.5 / 10**

**What works for Amira:** it fits on one page, and the headline figures (36,878.25 owed, 17,765.64 overdue, 1,084.06 disputed) come first. Every action is tied to a policy section and to the person who does it. It says plainly that nothing has been sent and that a person sends every reminder.

**The three changes that would raise the grade most, in order:**

1. **Open with what Amira has to do, and why Harbourline matters.** Her own item is the last bullet on the page, and it is vague: "any change to its limit needs your approval" doesn't say whether anyone is asking her for a change. Put a two-line summary under the headline instead. Say that she has one thing to note (Rosa will tell her about the Harbourline hold the same day) and nothing to approve today. Add that Harbourline's 10,211.79, all of it overdue, is more than half of the 17,765.64 overdue.
2. **Make the table quicker to scan.** The "Reminder schedule now" column runs to five sentences for Harbourline, and the hold column repeats the 4.1 test three times. Give each account one line with its next action, who does it and when (for example, "Hold: Ben proposes, Rosa approves, today"), and show the invoice-by-invoice detail in fewer words.
3. **Make each decision say when and what happens next.** "Approve the hold" doesn't say when, or what it means for Harbourline's next order (no new orders on credit, 4.2). The Brickyard item doesn't say what Rosa needs in order to settle the dispute, or when it was logged (6.1). Adding a "by when" to each decision turns the list into something Amira can follow up on.

**Facts I re-checked (not opinion):** the figures match `figures.csv`. Every section cited (3.3, 4.1, 4.2, 4.3, 5.1, 5.2, 5.3, 6.2, 6.3, 10.4 and section 11) says what the memo says it does. Credit limits come from `customers.csv` (3.2). The 4 November date for INV-4238's first reminder is right: it was due on 28 October, plus 7 days.

> A grade is an opinion, not a check. Check every figure and citation yourself before keeping the memo.

## Round 2

**Reviewer:** Claude, reading the revised `work/claude/overdue-memo.docx` (with Round 1's changes 2 and 3 made) as Amira would. The memo was not changed in this round.

**Grade: 8.5 / 10**

**What improved:** the table now gives one action per line, with who does it and when, so Amira can scan it in seconds. Each of Rosa's decisions now says when it happens and what follows. For example, while Harbourline is on hold, nothing more is delivered on credit until INV-4141 is cleared or a payment plan is agreed.

**The three changes that would raise the grade most, in order:**

1. **Open with what Amira has to do, and why Harbourline matters.** This is Round 1's change 1, which still hasn't been made. Her own item is still the last bullet, and it doesn't say whether anyone is asking her for a decision. Harbourline's 10,211.79 is more than half of the 17,765.64 overdue, and the memo never says so.
2. **Say what happens to the rest of the overdue money.** Of the 17,765.64 overdue, the memo explains only the three accounts in the table. Amira will ask about the remainder: other customers' invoices, all 30 days overdue or less. One line saying they're on the normal reminder schedule (5.1) and that none triggers a hold (4.1) would answer that before she asks.
3. **Tell Amira what the Brickyard dispute is about.** The memo asks Rosa to settle it but gives no reason or date, so Amira can't judge whether 1,084.06 is at risk. Add the reason and the date it was logged from the dispute record (6.1), checked against that record, not taken from figures.csv.

**Facts I re-checked (not opinion):** every figure in the memo matches `figures.csv`, checked by script. The dates are right: INV-4141 passed 60 days on 21 October (due 22 August), INV-4161 passed 45 days on 20 October and reaches 60 days on 4 November (due 5 September), and INV-4238's first reminder falls on 4 November (due 28 October). Sections 4.2, 4.4 and 6.1, newly cited in this round, say what the memo says they do.

> A grade is an opinion, not a check. A failed check always outweighs a grade.

## Round 3

**Reviewer:** Claude, reading the memo with Round 2's changes 1 and 2 made, as Amira would. The memo was not changed in this round.

**Grade: 9 / 10**

**What improved:** Amira now sees her part at once: one thing to note, nothing to approve today. She also sees why Harbourline matters, because its 10,211.79 is more than half of the overdue total. The new line on the other 7,214.63 overdue answers "what about everyone else?" before she asks.

**The three changes that would raise the grade most, in order:**

1. **Tell Amira what the Brickyard dispute is about.** This is Round 2's change 3, which still hasn't been made. Add the reason and the date it was logged, taken from the dispute record and checked against it (6.1). That lets her judge whether the 1,084.06 is at risk.
2. **Cut the repetition so the page breathes.** "You are told the same day (4.3)" now appears both in the "For you" line and in Rosa's first decision. The "Now" note under the table spells out two dates the table already implies. Removing both would free space and make the footer and the "Before anything is sent" paragraph easier to read.
3. **Put the point in the subject line.** "Overdue accounts as of 2 November 2026" doesn't tell Amira anything before she opens the memo. A subject like "Overdue accounts, 2 November 2026: Harbourline hold for Rosa's approval" says what matters straight away.

**Facts I re-checked (not opinion):** every figure matches `figures.csv`. The new 7,214.63 equals 17,765.64 minus Harbourline's 10,211.79 and Pocket Espresso's 339.22. It is also the sum of 8 invoices from 6 other customers, none more than 19 days overdue. No customer's balance is more than 10 percent over its limit in `customers.csv` (the highest is The Lantern Room, at 6,484.91 of 7,000), so "none triggers a hold" (4.1) is right.

> A grade is an opinion, not a check. A failed check always outweighs a grade.
