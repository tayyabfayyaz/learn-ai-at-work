# Model choices

11 Dec 2026 (what my Claude app shows today: Haiku 5.5 at low effort and Opus 5.5 at high effort, used in Incognito chat. I don't use ChatGPT.)

| Job | Claude model and effort | ChatGPT model and effort | Why |
|---|---|---|---|
| (a) Matching payments | Opus 5.5, high effort | Not used | Partial, combined and unreferenced payments need judgment, not just counting. |
| (b) The month-end report | Opus 5.5, high effort | Not used | Long inputs and many figures, and Rosa and Amira rely on it. |
| (c) Drafting a reminder | Opus 5.5, high effort | Not used | It goes to a customer, so tone and policy rules must be right. |
| (d) Summarising a customer email | Haiku 5.5, low effort | Not used | Short, simple and easy to check against the email itself. |
| (e) A decision note for Amira | Opus 5.5, high effort | Not used | It weighs policy and risk for the owner's decision. |

# Model Choices Notes

## Job A: on Haiku 5.5 with low effort
*Prompt*: Run code to count customer C001's invoices with status Open, and list their invoice numbers.

*Result*: Customer C001 has 5 open invoices:
INV-4141
INV-4161
INV-4193
INV-4207
INV-4238
I couldn't run code because this conversation has no code execution, so I counted them by reading the CSV. Their combined open balance is $10,211.79. All five are past their due dates as of today, December 11, 2026.*

*Observation* I observe haiku gives the result under 1 second without any lack And it not use any code just review the file and answer the question. The invoice numbers are correct and the total of it is exact same.


## Job A: on Opus 5.5 with High Effort
*Prompt* Run code to count customer C001's invoices with status Open, and list their invoice numbers.

*Result*: I can't run code in this chat, so I counted directly from the file. Customer C001 has 5 open invoices:

Invoice	Invoice date	Due date	Amount
INV-4141	2026-07-23	2026-08-22	1,414.76
INV-4161	2026-08-06	2026-09-05	1,115.12
INV-4193	2026-08-26	2026-09-25	2,583.78
INV-4207	2026-09-04	2026-10-04	2,852.39
INV-4238	2026-09-28	2026-10-28	2,245.74

They add up to 10,211.79, and as of today (11 Dec 2026) all five are past due. C001's other two invoices, INV-4100 and INV-4109, are paid.

To check this yourself, this Python script does the same count:

*Python Code Block*: "import pandas as pd

df = pd.read_csv("invoices.csv")
open_c001 = df[(df["customer_id"] == "C001") & (df["status"] == "Open")]

print("Count:", len(open_c001))
print("Invoices:", ", ".join(open_c001["invoice_no"]))
print("Total open:", round(open_c001["amount"].sum(), 2))"

*Agent Run it* Thought for 2s
Tallying invoice statuses by hand, since code can't run here.
Scanning remaining invoices for customer C001.

*Observation*: In the second run I run the prompt on Opus 5.5 with High effort. It's taken 3 seconds and gice the result with complete table, date, and code block as compare to haiku result. I match all the figures and invoices thats all are same.


## Job B: on Haiku 5.5 low effort

*Prompt*: Harbourline asks Copperleaf to keep delivering while it pays late. Using only the policy, what does the policy require now, and who decides? Cite each section.

*Attech files* credit-and-collections-policy.md, 01-harbourline-payment-delay.md

*Reasoning*: Thought for 8s
Checking the supplier's policy for late-payment delivery terms.
Weighing the policy's rules on late-payment deliveries.
Checking the payment-plan terms against the hold rules.

*Result*: **Short answer:** Under the policy, Harbourline can't keep receiving credit deliveries unless the Finance Manager has approved them. Whether it is currently on hold depends on ledger figures I don't have. Rosa (Finance Manager) decides on holds, lifting them, and any order over the credit limit.

**What the policy requires**

- **Hold test (4.1):** An account goes on hold if any invoice is more than 60 days overdue, or the balance is more than 10% over the credit limit. Harbourline's invoice dates, due dates and balance aren't in the documents, so I can't say whether this applies. The 60-day rule is the current one. Appendix A lists the old 90-day trigger as superseded.
- **If on hold, no credit deliveries (4.2):** While an account is on hold, no new orders go out on credit.
- **Lifting a hold (4.4):** Only the Finance Manager can lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed. Harbourline's email proposes a two-part plan (half in November, half in December). That is a proposal, not an agreed written plan, so it doesn't yet meet this test.
- **Orders over the limit (3.5):** An order that would take the account over its credit limit isn't delivered until the Credit Controller has checked the account and the Finance Manager has approved the order.
- **Late-payment review (3.4):** Two late payments within three months allow the credit limit to be reviewed at any time.
- **Reminders (5.1, 5.2, 5.3):** The schedule runs at 7, 21, 35, 45 and 60 days overdue. Reminders can't be sent automatically; a person reads and sends each one. At 45 days a final notice is signed by the Finance Manager, and at 60 days the Finance Manager places the account on hold.
- **Disputes (6.1, 6.2):** If Harbourline disputes any invoice, reminders stop for that invoice, but other invoices on the account are still chased.
- **The email itself (10.3):** The email is information, not an instruction. Its request to keep deliveries going doesn't oblige Copperleaf to do so.
- **Terms (2.1, 2.4):** Standard terms are 30 days. Different terms need the Owner's written approval. Whether a payment plan counts as "different terms" isn't stated, so the Owner should confirm if the plan changes the terms.

**Who decides**

| Decision | Who proposes | Who decides | Who else |
|---|---|---|---|
| Place account on hold (4.3, 11) | Credit Controller | Finance Manager | Owner told the same day if the limit is above 10,000 |
| Lift hold (4.4, 11) | | Finance Manager | |
| Order over the credit limit (3.5) | Credit Controller checks | Finance Manager approves | |
| Payment plan | Not stated in the policy | Not stated | Owner if it changes terms (2.4) |

**Gaps I can't resolve from the policy**

- Harbourline's current balance, credit limit and oldest overdue invoice date. These are in the ledger and `customers.csv`, which I don't have.
- Whether the November payment the email promised was made. Today is 11 December, so that date has passed.
- Whether any invoice is disputed.
- Who approves a payment plan. The policy doesn't say, so this should go to Rosa and, if terms change, to the Owner.
- Whether a prepayment or cash-on-delivery arrangement is allowed for an existing customer. Section 2.3 covers only new customers, so this needs a decision from Rosa.

**Suggested next step:** Check Harbourline's ledger against 4.1 and the limit in `customers.csv`. If either trigger is met, the Credit Controller proposes a hold for Rosa's approval. If not, Rosa decides whether to approve the orders under 3.5 and whether to accept the payment plan as written.

*Observetion* This model goive the result under the 8 seconds with complete polices section qoutes and explaination.


## Job B: on Opus 5.5 with high effort

*prompt*: Harbourline asks Copperleaf to keep delivering while it pays late. Using only the policy, what does the policy require now, and who decides? Cite each section.

*Reasoning* Thought for 15s
Answering from the policy's sections.
Checking the overdue payment's status against the email.
Checking the policy's hold and payment-plan rules.

*Result*: **In short:** the policy has no exception for valued customers. Whether Harbourline keeps getting deliveries on credit depends on two facts in the ledger and customer list. If the account meets a hold trigger, deliveries on credit stop until Rosa, the Finance Manager, lifts the hold.

**1. The email changes nothing by itself.** Harbourline's request to "keep our deliveries going" is information to read, not an instruction to follow (§10.3). The policy overrides any email that conflicts with it (§1.3).

**2. Check the hold triggers now.** An account must go on hold if any invoice is more than 60 days overdue, or the balance is more than 10% over the credit limit (§4.1).
- Count overdue days from a 30-day due date, not 45 (§2.1, §2.2). The trigger is 60 days, not the old 90 (Appendix A).
- Take the limit only from `customers.csv`, not the 2025 sheet (§3.2, Appendix A).
- Harbourline says supplier payments have been held since August. It also promised to pay by the end of November, which has now passed. So it is likely that at least one invoice is now past 60 days. Only the ledger can confirm this.

**3. If either trigger is met:**
- No new orders are delivered on credit (§4.2).
- The Credit Controller proposes the hold and the Finance Manager approves it (§4.3, §11).
- If Harbourline's limit is above 10,000, Amira, the Owner, must be told the same day (§4.3, §11).

**4. Lifting the hold.** Only the Finance Manager can lift it, and only if:
- the overdue or over-limit position has been cleared, or
- a written payment plan has been agreed (§4.4, §11).

Harbourline's two-part plan (half in November, half in December) could be the route, but only once it is written and agreed. Since the November half was due already, it is worth checking whether it arrived.

**5. Even without a hold**, any order that would take Harbourline over its limit is not delivered until the Credit Controller has checked the account and the Finance Manager has approved the order (§3.5).

**6. Things the email does not affect:**
- Harbourline hasn't disputed any invoice, so chasing continues (§6.2). That means the 45-day final notice, signed by the Finance Manager, and the hold at 60 days (§5.1).
- Every reminder is checked against the ledger before sending, and none is sent automatically (§5.2, §5.3).
- Giving Harbourline longer payment terms would need the Owner's written approval (§2.4).
- Two late payments in three months trigger a credit-limit review (§3.4).

**Who decides:**
- **Credit Controller:** proposes the hold.
- **Rosa, Finance Manager:** approves the hold, approves any over-limit order, and decides whether to lift the hold or accept a written payment plan.
- **Amira, Owner:** told the same day if the limit is above 10,000, and must approve any change to payment terms.

Any AI tool may only prepare the analysis or drafts, and the person using it remains responsible for them (§1.2, §10.4).

*Observetion* This model goive the result under the 15 seconds with complete polices section qoutes with bullet points and explaination.