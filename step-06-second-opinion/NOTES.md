# Step 04: A Second Opinion — notes

## What I did

I worked the Dr. Gilsdorf method in full on a one-page summary of what Copperleaf's customers owe, for its bank, as of Monday 2 November 2026:
1. **Goal first.** I wrote the goal and a five-criterion grading guide before any drafting.
2. **Draft.** Claude drafted the summary from figures.csv and the policy.
3. **Reviewer rounds.** A separate Claude reviewer thread graded the draft, and I chose which of its changes to make.
4. **Second opinion.** ChatGPT reviewed the summary independently.
5. **Fact check.** Every claim was traced to its source.
6. **Bank copy.** The summary was turned into a doc and a PDF.

## The files

- **`work/goal.md`:** the goal and five criteria, each graded 1 (not yet), 2 (meets) or 3 (exceeds): true to the sources; total and overdue by age band; largest single exposure; what the policy does about late accounts; and fit for a bank, on one page. A wrong figure makes criterion 1 a 1, whatever the other grades are. The guide gives no figures and doesn't name the largest exposure.
- **`work/bank-summary.md`:** the summary.
  - Figures: 36,878.25 owed, of which 17,765.64 (48.2%) is overdue; nothing over 90 days; 1,084.06 disputed, shown separately.
  - Largest exposure: Harbourline Hotels Group, 10,211.79, all overdue.
  - Policy: the reminder schedule, holds, disputes and write-offs, with section numbers, and where today's overdue invoices sit on the schedule.
  - Ends with a signature block for Rosa and a plain-English Sources line.
- **`work/rounds.md`:** the reviewer's Round 1. It scored criteria 1 to 3 at 3, criterion 4 at 2 and criterion 5 at 1, because of folder paths in the Sources line, no currency and no sign-off.
  - I approved changes 1 (plain-English sources) and 3 (apply the policy to today's accounts, Owner told the same day, shares to one decimal place).
  - Then I added a sign-off block (part of change 2), but no currency, because no Copperleaf file names one.
  - The file holds Round 1 only. A Round 2 was written but is no longer in it.
- **`work/chatgpt-review.md`:** ChatGPT's independent review, copied word for word, with a decision under each point. It was given the summary, the goal and figures.csv, but not the policy.
  - Findings 1 to 5 (the invoice count and the stage counts): rejected as wrong numbers. All 40 invoices are unpaid, so all are open, and each overdue invoice is counted once, at its highest stage. But I accepted that the stage line can be misread, and that it would read better as bands (for example, "between 45 and 60 days").
  - Findings 6 to 11 (credit limit, schedule, holds, disputes, write-offs, human sending): checked against the policy and customers.csv, and none was a problem. ChatGPT just didn't have those files.
- **`work/fact-check.md`:** a claim-by-claim trace of all 42 figures and policy statements. Nothing was found wrong or invented. Three points are still open: the stage-line wording, no currency, and the one-page check on the PDF.
- **The doc "Bank summary" and `work/bank-summary.pdf`:** the summary copied word for word into a Claude doc, with its PDF. **The PDF runs to 2 pages on A4, but the goal asks for one page,** so criterion 5 isn't met yet.

## What each reviewer caught

*(DRAFT: check these and put them in your own words. The step asks for one thing each reviewer caught that the others didn't.)*
- **Claude (the reviewer thread):** folder paths in the Sources line, the missing sign-off, and rounded shares that didn't add up on the page.
- **ChatGPT (the second reviewer):** that the stage line can be read two ways ("passed 45 days" as "45 or more"), even though its own counts were wrong.
- **Me:** *(fill in from your own fact check, for example that the PDF runs to 2 pages, or anything you found when you re-added the totals)*

## Still to do myself

*(DRAFT note: tick each one only after doing it.)*
- [D] Bring the PDF down to one page, or decide what to cut.
- [D] Reword the stage line as bands, if I want to take up that point.
- [D] Tick the "You confirmed" boxes in `fact-check.md` as I check each line. It's signed, but the boxes are still empty. At least re-add the total owed and the overdue total in my own spreadsheet.
- [D] Answer the case's questions for discussion.
- [D] Add how many hours the step took me.
- [D] Do the book's Check yourself round without AI help, and add my score in each exam domain.
- [D] Write my Reflection in my own words: what I learned, what was hard and how I got past it, and what I will learn next on my own.



## How many Hours Took
*I took around 1.5 hours on this and I complete it and learn the Dr. Gilsdorf method*

## Check Self Test
*Check Yourself: score is 19/11 wrong questions is 5 and 9*

## Reflection
*What you learn? I learn the Dr. Gilsdorf Method.*
*what was hard and how you got pass it? No, it's easy so I complete it without stuck any where.*
*what you will learn next on your own? I will learn the CodeX for better other AI vendor validation.*