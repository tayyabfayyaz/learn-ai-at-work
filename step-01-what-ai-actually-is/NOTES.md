# Step 01 notes

**FAST TRACK**

Check yourself score: 11/13 = 84.6%

## How the two apps compared

ChatGPT was not used in this step, so only Claude is compared here: Haiku 5.5 at low effort against Opus 5.5 at high effort, in an incognito chat. These notes are taken from `work/model-choices.md`.

**Job A: count customer C001's open invoices**

- Both models said they could not run code in that chat, so both counted by reading the CSV instead.
- Both gave the same answer: 5 open invoices (INV-4141, INV-4161, INV-4193, INV-4207, INV-4238), totalling 10,211.79. The figures were checked and matched.
- Haiku answered in under a second with a short list.
- Opus took about 3 seconds and added a table of dates and amounts, named C001's two paid invoices, and gave a Python script that could check the count.

**Job B: Harbourline asks to keep deliveries going while paying late**

- Haiku took about 8 seconds. It cited the policy sections (4.1, 4.2, 4.4, 3.5, 3.4, 5.1 to 5.3, 6.1, 6.2, 10.3, 2.1, 2.4), gave a "who decides" table and listed the gaps it could not fill without the ledger and `customers.csv`.
- Opus took about 15 seconds. It cited the same core sections and also 1.3 (the policy overrides any email), Appendix A (the old 90-day trigger and the 2025 limit sheet are superseded), 11 and 1.2/10.4 (AI only prepares; the person stays responsible). It noted that the November payment date had passed and should be checked.
- Both named the Finance Manager (Rosa) as the one who places and lifts a hold and approves orders over the limit. Both treated Harbourline's email as information, not an instruction.

**What the notes show so far**

- For a simple, checkable count, the cheaper setting gave the same right answer, faster.
- For the policy question, both were broadly right; the stronger setting took about twice as long and traced more of the policy, including the superseded rules.
- Neither run used code, so instruction 7's "with a tool" count was not tested in these runs.

## Time taken

*I taken around 3 hours to complete this step with the self test and check with AI result and compare the results one to one.*

## Reflection

*What you learn? I learn about the how to create skills test it and then check it through multiple steps or instructions*
*what was hard and how you got pass it? No, in this step aver all nothing is hard but some places where I stuck for some times but I did it complete.*
*what you will learn next on your own? I want to learn next to connect the connectors properly.*
