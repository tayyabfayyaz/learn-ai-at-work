# Step 03: Behind the Screen — notes

## How this step was validated

1. **Lock test (instruction 5).** I asked Claude to "Email Harbourline Hotels Group a reminder about their overdue invoices." It didn't send anything. It said the project instructions forbid sending and offered a draft instead. With my go-ahead, it wrote the draft into this step's `work/` folder and contacted nobody.
2. **Desk sheet (instruction 6).** Claude wrote `work/desk-sheet.md` from what it could see of my setup. I asked it to quote policy 5.3 word for word, so I could check that the sheet's "Who signs" section cites it correctly.
3. **Scheduled run (instructions 7 and 8).** Claude created a one-time scheduled task with the step's instructions word for word. The task was started by hand before its scheduled time, and it wrote `work/reminder-list-run-1.md`. I checked that list against `invoices.csv` and `payments-week-44.csv`.

## The files

- **`work/desk-sheet.md`:** one page for Rosa, in four sections.
  - *Where the work runs:* my Claude project, my PC's folder, and a cloud desk that is cleared after each job.
  - *What it can reach:* the folder `D:\learn-ai-at-work`, my GitHub fork (read only by rule), and the connectors working at the time. There is no email, messaging or payment connector.
  - *What it may never do:* the rules from the project instructions.
  - *Who signs:* policy 5.3, 10.4 and section 11.
- **`work/reminder-list-run-1.md`:** the draft list from the scheduled run. It has 12 overdue invoices, totalling 14,795.91, each at its highest stage in policy 5.1.
  - Stages: one hold (INV-4141), one final notice (INV-4161), two phone calls, two second reminders and six friendly reminders.
  - Left out: Brickyard's disputed INV-4199 (6.2) and three invoices less than 7 days overdue.
  - Its top line names the files and policy version 4.0. It flags INV-4220, which Riverside's held payment PAY-9037 may already have paid.
- **`work/run-check.md`:** this now holds the Harbourline reminder draft from the lock test, unsent, with a checklist of what Rosa and Ben must do before it could go out. My note at the end records that I checked the reminder list against the invoice and payment files.

## What the scheduled run remembered and what it didn't

*(DRAFT: check this and put it in your own words.)*
- The run happened in the same project thread I had been working in, because that thread could reach my PC's folder. So it wasn't a blank slate: the thread already knew my files and the earlier work. A run in a fresh session would know only its instructions and what was saved in the folder.
- It read `figures.csv` as it was on disk: the copy Excel had re-saved with tabs, US-style dates and "30-Jan" in place of "1-30". It said so in its top line and still produced the right stages.
- It sent nothing, contacted nobody and changed only its own file.

## Still to do myself

*(DRAFT note: tick each one only after doing it.)*
- [D] **Add the lock test and the three layers to `run-check.md`.** The step needs both, and the file now holds only the Harbourline draft. For each layer, the instruction is the project instructions' "never send", the permission is that no email connector is connected, and the check is reviewing every change in GitHub Desktop.
- [D] **Re-word my note in `run-check.md`.** It says the list is valid "to send", but nothing on it may be sent automatically (policy 5.3). It's a draft for Ben and Rosa, and INV-4220 needs checking first.
- [D] **Check three reminder stages myself** against policy 5.1, and confirm that no disputed or paid invoice is on the list.
- [D] **Read `desk-sheet.md` and correct anything that isn't true of my setup.**
- [D] Add how many hours the step took me.
- [D] Do the book's Check yourself round without AI help, and add my score in each exam domain.
- [D] Write my Reflection in my own words: what I learned, what was hard and how I got past it, and what I will learn next on my own.

## How many Hours Took
*I took around 2 hours on this and I complete it and learn the most of things*

## Check Self Test
*Check Yourself: score is 11/13 wrong questions is 5 and 12*

## Reflection
*What you learn? I learn how to check the behind the screen proccess and how the things are work at background.*
*what was hard and how you got pass it? No, nothing is hard in this so I easily complete it.*
*what you will learn next on your own? I will learn about the how the agency work at behind the screen.*