# Step 02: Three Deliverables — notes

## Where Claude saved each file

Claude worked in my Claude project, with my local clone added to it, and wrote every file straight into this step's folder on my PC (`step-02-three-deliverables/`). Nothing was committed or pushed.

- `work/claude/figures.csv`: the settled figures, one row per open invoice as of Monday 2 November 2026
- `work/claude/aged-receivables.xlsx`: the sheet, built only from figures.csv
- `work/claude/overdue-memo.docx`: the one-page memo to Amira
- `work/claude/monday-slides.pptx`: five slides for Amira's Monday meeting
- `work/my-checks.md`, `work/memo-rounds.md` and `work/slides-rounds.md`: my checks and the review rounds

## my-checks.md

It holds Rosa's decisions on the eight payments that needed a person in step 01:
- **Applied:** PAY-9035 as a part payment to INV-4247 (50.50 stays open); 281.05 of PAY-9036 to INV-4242, with the 120.00 extra held as unallocated (8.1); and PAY-9038 split between INV-4197 and INV-4256, as Westgate's remittance shows.
- **Held as unallocated:** PAY-9037 until Ben confirms what it pays, and PAY-9039, PAY-9040, PAY-9041 and PAY-9042 until the customer is contacted (8.2).

With those applied, the figures came to 36,878.25 still open and 2,413.22 unallocated. The overdue total is 17,765.64, the disputed invoice is 1,084.06 (Brickyard Bistro, INV-4199), and nothing is over 90 days.

## memo-rounds.md

Each round, Claude reviewed the memo as Amira would read it, graded it and listed three changes. I chose which ones to make:

| Round | Grade | What I approved |
| --- | --- | --- |
| 1 | 7.5 / 10 | Changes 2 and 3: a table with one action per line (who, when), and a "when" and "what happens next" for each decision |
| 2 | 8.5 / 10 | Changes 1 and 2: a "For you" line for Amira (Harbourline is more than half the overdue), and a line on the other 7,214.63 overdue |
| 3 | 9 / 10 | None. I got a second AI review instead (an incognito Claude chat) |

The second AI graded the memo 7/10. From its review I approved three changes:
- the hold-lift condition now matches policy 4.4;
- a line confirms that no account is more than 10 percent over its limit;
- the headline now says 48 percent of what customers owe is overdue.

I didn't take its points about the date, a currency symbol or Harbourline's revenue, because the files don't support them. Every figure was kept as it is in figures.csv.

## slides-rounds.md

| Round | Grade | What I approved |
| --- | --- | --- |
| 1 | 7.5 / 10 | Changes 1 and 2: slide 4's headline now says Harbourline is over half the overdue, and it gained an "Overdue" column |

## Still to do myself

(DRAFT note: tick each one only after doing it.)
- [D] Put the second AI's review back into `memo-rounds.md`, because the submission checklist needs it. The file now ends at Round 3.
- [D] Restore the clean `figures.csv`. Excel re-saved it with tabs and turned "1-30" into "30-Jan".
- [D] Work out the grand total and three ages by hand, and write them and every check result in `my-checks.md`.
- [D] Check that the sheet, the memo and the slides show the same total owed and overdue total.
- [D] Add how many hours the step took me.
- [D] Do the book's Check yourself round without AI help, and add my score in each exam domain.
- [D] Write my Reflection in my own words: what I learned, what was hard and how I got past it, and what I will learn next on my own.
