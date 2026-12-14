---
title: "Voluntary cancellation: the proposed process, with an early payoff offer, to run by hand on BPF-7410346"
subtitle: "Bridgeline Premium Finance · XT IPF, LLC · Workflow map (rev. 2)"
---

This memo maps a proposed workflow, not one as practiced. It covers what XT IPF does when an insured cancels every policy on a loan of their own accord, and we learn of it from the agency or the wholesaler. Tripp designed it on 2026-12-14. It runs by hand on BPF-7410346 (Mac and Tac) first; whoever specs the automation works from what that case shows.

- **Grades.** Every fact traces to the evidence ledger in Appendix A. The steps are proposed and have never run, so they carry no practice grade. The flow draws them dashed.
- **Window.** Evidence dated 2026-10-23 to 2026-12-14.
- **Sources:**
  - the cancellation endorsement, the insured's signed cancellation request and QuoteWell's credit, supplied by Tripp;
  - QuoteWell's mail of 12/07;
  - production Supabase, read-only;
  - this corpus, and the code in ipf-borrower, ipf-servicing and bridgeline-close.
- **Not reached:** NLS production (no credentials) and MT.
- **Handling.** Internal. Counsel is cited by date only, never by what was said.

**Defined terms.**

- **Parties:**
  - **"XT IPF"** is the lender.
  - **"The insured"** is the borrower.
  - **"The agency"** is the retail agent on the PFA (here Insurance Partner Group, "IPG").
  - **"The wholesaler"** placed the policy and collects from the insurer (here QuoteWell, also the surplus lines agent).
  - **"The insurer"** bears the risk (here LIO Specialty).
- **Money terms:**
  - **"Voluntary cancellation"** means the insured cancels every financed policy on the loan at their own request. One policy of several, or a reduction, is an endorsement and is not this workflow.
  - **"The refund"** is the gross return premium the endorsement and credit show: premium, taxes and fees, before any commission netted out.
  - **"Payoff"** is what pays the loan in full today under §342.351: principal, any late charges, and the finance charge of the current installment period, which the Rule of 78s earns in full on the period's first day.[^r351]
  - **"The offer"** is the payoff less the refund.
  - **"Shortfall"** and **"surplus"** are what is owed or due back once the refund is applied.
- **Systems:** **"MT"** is Modern Treasury. **"NLS"** is the loan servicing system.

# 1. Executive summary

**The process.** When an insured cancels every policy, the loan does not end: the PFA makes only a missed payment a default, and finance charge accrues "notwithstanding any cancellation of coverage" [E12]. The refund the insurer owes us covers most, not all, of what the insured owes. So on receiving the endorsement we:

1. confirm the refund comes to us and log it with its deadlines;
2. send the insured one email, the agency copied, saying the loan continues until the refund arrives and offering to end it now: pay the payoff less the expected refund, and when the refund arrives we close the loan and write off the finance charge accrued in between.

If the insured takes the offer, the only money left to come is the refund, which the law makes the insurer owe us. If they don't, nothing changes: the schedule runs, a missed payment goes through the standard notices (counsel's advice, even after a third party has told us of a cancellation [E10]), and the refund is credited when it lands.

**Why the offer.** The part of the debt the refund doesn't cover is unsecured once the policy is gone. The offer collects exactly that part first, and prices waiting: the figure rises every installment date and with any late charge. It gives up only the finance charge between the insured's payment and the refund's arrival, which the Rule of 78s puts at $33 to $42 a month on this loan [E11]. No published lender practice offers a figure net of an expected refund: the norm is to keep billing, apply the refund when it lands, then collect the shortfall or refund the surplus [E16]. The offer is our addition, made because the shortfall is hardest to collect once the insured stops paying attention.

**What it depends on, and what is open.**

- **The keystone (K1):** we cannot accelerate the loan because the policy is cancelled. The schedule stays live until the money is in, so a missed payment can still lead to our own notice of cancellation, which settles the policy's status whatever has happened behind the scenes.
- **Answered (Q2):** if the insured pays the offer and the refund is late, the schedule continues and a missed installment goes through the standard notices (Tripp, 2026-12-14).
- **Before the offer goes out on Mac and Tac:** fix TD-0037, the autopay fault that would post a portal payment to NLS twice; work the offer figure from the statute, not NLS's daily balance; and test the write-off posting in NLS test.

# 2. The workflow

**Parties.**

| Party | Role in this workflow |
|---|---|
| The insured | Asks the agency to cancel; chooses whether to take the offer. |
| The agency | Submits the cancellation request and forwards the paperwork; owes us any commission netted out of the refund. |
| The wholesaler | Collects the refund from the insurer and pays whoever remitted the premium, which is us [E4]. |
| The insurer | Owes us the refund within 60 days of the cancellation date.[^r162] |
| XT IPF | Logs the refund, makes the offer, posts in NLS, settles any difference. |

**Scope.**

- **Starts** when XT IPF learns that the insured has cancelled every financed policy on the loan.
- **Ends** when the loan is closed at zero, or, if the offer is not taken, when the refund has been credited and the loan runs on under the existing rules.
- **Out of scope:**
  - cancellation for non-payment, which is our own notice process (`views/stage-cancellation.md`);
  - a mid-term endorsement or a cancellation of one policy of several, credited under BR-0062 (`workflows/return-premium/`);
  - our own errors in the insured's favour (BR-0061).

**The proposed process.**

![Voluntary cancellation with an early payoff offer. Dashed steps are proposed and have never run. Gold is the money path.](flow.png){width=100%}

| Step | What happens | Who, in which tool | Rule or source |
|---|---|---|---|
| 1 | The agency or wholesaler sends the cancellation endorsement and the return premium invoice or credit. | Agency or wholesaler, email | Practice [E1–E3] |
| 2 | Confirm in writing that the payer sends the refund to us. Log the gross refund, who pays each part, the cancellation date and the deadlines (K3). | Ops | §651.162; LA-0011 and LA-0012, widened |
| 3 | Work out the offer: principal, plus late charges, plus the current period's finance charge, less the gross refund. It holds until the day before the next installment date. | Ops, by hand (Q1) | §342.351 [E11] |
| 4 | Email the insured, agency copied (K6). | Ops | BR-0029 |
| 5 | If the insured takes it: they pay by ACH or a payment link, and it is posted to NLS effective the day received. | Insured; ops in NLS | BR-0008 |
| 6 | The insured turns autopay off after paying. Ops checks the day before the next debit and cancels that debit if autopay is still on. | Insured in the portal; ops | Tripp, 2026-12-14 |
| 7 | The refund arrives and is posted effective the day received. If the offer was paid, the finance charge accrued since that payment is written off and the loan closes at zero (Q3). | Ops in NLS | §25.53; BR-0008 |
| 8 | Settle any difference: refund a surplus of $1 or more within 20 days, or bill a shortfall. Once the refund arrives and confirms the cancellation and the amount, ask the agency to remit a netted commission; the statute's day 90 (agency) and day 120 (insurer) are the backstop (Tripp, 2026-12-14). | Ops | BR-0063, DEC-0017; §651.162(c) |

If the insured does not take the offer, steps 5 to 7 are replaced by the existing rules: installments continue; a missed one starts the reminders and the notice of intent to cancel (LA-0022), then the notice of cancellation (LA-0004, LA-0005) and acceleration at the PFA rate (BR-0011); the refund is credited when it lands (BR-0062 on a live loan, against the accelerated balance otherwise); and a shortfall is closed out and demanded (BR-0010, LA-0015).

**What to do once the offer date passes.** The tree applies the rules to each outcome.

**The fallback is the industry norm.** Whether or not the offer is taken, the day the refund is credited we send the insured the exact remaining balance. It will be higher than the offer by the finance charge and any late charges accrued since, so the offer email says so without a number [E16].

![What happens after the offer.](tree.png){width=100%}

# 3. Objectives

1. **Legal compliance.** No acceleration without a payment default. The refund credited the day it arrives. A surplus refunded within 20 days. Success means every notice and posting date is the statute's.
2. **Financial protection.** The unsecured part of the debt is collected first, and nothing is given up that the refund does not replace. Success means no loan closes with principal unpaid.
3. **The agency.** One email tells the agency what the insured has been told and what it owes us. Success means no bespoke explanation from Tripp.
4. **The insured.** One email, one number, and a clear choice. Success means an insured who has cancelled is not surprised by a debit, a reminder or a notice.

# 4. The constraints the design rests on

**Law and rules**

**K1. A voluntary cancellation is not a default, so the loan cannot be accelerated because of it (keystone).**\
*Source.* The PFA makes only a missed payment a default and ties acceleration to our own cancellation for non-payment; finance charge accrues notwithstanding a cancellation of coverage [E12]. §651.164 forbids accelerating "arbitrarily or without reasonable cause" absent default.[^r164] We cannot know what happens after the request (a reinstatement, for one), so a third party's notice is not cause (Tripp, 2026-12-14).\
*What it forces.* The schedule stays live until the money is in. The offer can stop the finance charge only from the day the insured pays.

**K2. A missed payment goes through the standard notices even after we have been told of the cancellation.**\
*Source.* Counsel's advice, reported by Tripp on 2026-12-14 [E10]; §651.161; LA-0022, LA-0004, LA-0005.[^r161]\
*What it forces.* No special path for a cancelled policy. Our notice of cancellation settles the policy's status either way.

**K3. Deadlines run from the cancellation date.**\
*Source.* TX-Q-0010 and TX-Q-0013: the insurer, and a surplus lines agent, return the unearned premium within 60 days.[^r162][^r2511] TX-Q-0011: a commission the insurer netted out comes from the agency by day 90, or the insurer by day 120. TX-Q-0012: an insurer that paid the agency stays liable only if we gave the NOPFA, which we did [E8].\
*What it forces.* Three dates logged on day one, and a chase at each.

**K4. The payoff keeps the whole current period's finance charge.**\
*Source.* TX-Q-0030 and §342.351(b): the refund credit runs from the installment date after the payoff.[^r351]\
*What it forces.* The offer is figured from the statute, not from NLS's daily accrual, which is lower mid-period (TD-0016).

**K5. Finance charge stops on returned premium the day we receive it; a surplus goes back within 20 days; a shortfall stays owed.**\
*Source.* TX-Q-0014 (§25.53), BR-0063 and DEC-0017, BR-0010.[^r2553]\
*What it forces.* The posting date is the receipt date, and the insured owes any part of the refund that does not arrive (Tripp, 2026-12-14).

**K6. Every change to what the insured owes is emailed the same day.**\
*Source.* BR-0029.\
*What it forces.* The email at step 4, and one when the loan closes or a difference is billed.

**Systems**

**K7. A portal payment on a loan with autopay on is turned into a credit, and can post to NLS twice.**\
*Source.* TD-0037: ipf-borrower records a manual payment made while autopay is active as a pending credit; when the credit covers the installment the autopay job skips the debit and posts an installment to NLS again [E14].\
*What it forces.* Fix TD-0037 before the first offer goes out (Tripp, 2026-12-14). Until then the offer is paid by ACH or a payment link, never through the portal.

**K8. Reminders and notices follow what NLS says is due; they do not read the loan's status.**\
*Source.* ipf-servicing reads the NLS status code only in nls-sync and agency comp [E13].\
*What it forces.* Setting a status cannot hold the reminders. If the next installment is billed before the refund is posted, the reminders run, and that is intended (Q2).

**K9. The close refuses a loan that ends early.**\
*Source.* bridgeline-close refuses Generate when a loan ends before maturity (D127) [E15].\
*What it forces.* A rule for an early termination in the close before Mac and Tac's loan closes.

**Counterparties**

**K10. The wholesaler pays after it has collected from the insurer, and pays whoever remitted the premium.**\
*Source.* QuoteWell, 12/07 [E4].\
*What it forces.* The refund date is not ours to set. The offer must not depend on it.

**K11. The wholesaler nets the agency's commission out of the refund and bills the agency for it.**\
*Source.* QuoteWell credit #10744 [E3].\
*What it forces.* Two payers for one refund (Q4).

# 5. The case: BPF-7410346, Mac and Tac

One commercial general liability policy with LIO Specialty, placed through QuoteWell by IPG, term 10/24/2026 to 10/24/2027. The insured asked to cancel because the business had not started operating.

| Date | Source | Event | Grade |
|---|---|---|---|
| 10/28 | Supabase | Down payment $865.34 settled | VERIFIED [E7] |
| 11/24 | Signed request | Insured requests cancellation effective 11/24 | VERIFIED [E2] |
| 11/27 | Supabase | Installment 1, $470.88, settled by autopay | VERIFIED [E7] |
| 11/30 | Mail | The insured declines to pay off | VERIFIED [E9] |
| 12/02 | Credit | QuoteWell credit: gross $3,933.38, commission $375, net $3,558.38, billed to IPG | VERIFIED [E3] |
| 12/07 | Mail | QuoteWell will pay us once it collects from the insurer; asks for ACH details | VERIFIED [E4] |
| 12/13 | Supabase | Status 24, principal $4,478.74; installment 2 billed ($41.83 finance charge, $429.05 principal); autopay on, next debit 12/23 | VERIFIED [E5, E6] |

**The offer, worked** [E11]. 11 installments of $470.88 on $4,903.61 give a finance charge of $276.07, earned by the Rule of 78s at $46.01, $41.83 and $37.65 for the first three periods. Tripp expects the insured to stop paying, so the figures assume no further installment is paid.

| Paid | Principal | Finance charge earned | Late charge | Payoff | Less refund | Offer | Our net |
|---|---|---|---|---|---|---|---|
| By 12/22 | $4,478.74 | $41.83 | $0.00 | $4,520.57 | $3,933.38 | **$587.19** | $87.84 |
| 12/23 to 1/1 | $4,478.74 | $79.48 | $0.00 | $4,558.22 | $3,933.38 | **$624.84** | $125.49 |
| From 1/2 | $4,478.74 | $79.48 | $23.54 | $4,581.76 | $3,933.38 | **$648.38** | $149.03 |

"Our net" is the finance charge and late charge kept once the loan closes. If the insured pays nothing more and only the refund arrives, we are $499.35 short of what we funded, before collecting the shortfall. The late charge is the PFA's 5% of the installment at 10 days, within the statute's five cents per dollar; the table assumes NLS assesses it on 1/2. These are hand figures for Tripp to check against NLS before anything is quoted.

# 6. Variations and edge cases

| Variation | Seen | Proposed handling |
|---|---|---|
| The refund covers the payoff | 0 | No offer: the refund pays the loan off and any surplus is refunded (BR-0026, BR-0063). |
| The refund comes in less than the credit shows | 0 | The insured owes the difference (Tripp, 2026-12-14). |
| The agency keeps the netted commission | 0 | Q4. |
| The refund is late after the offer is paid | 0 | The schedule continues; a missed installment goes through the standard notices (Q2, answered). |
| The insured pays the offer and autopay also debits | 0 | Ops cancels the debit the day before; if it ran, it is refunded. |
| The insured reinstates the policy without telling us | 0 | No refund comes; the schedule is live, so the standard process applies (K1, K2). |
| One policy of several is cancelled | 0 | Not this workflow: an endorsement, credited under BR-0062. |

# 7. What exists today

- **Built:** NLS posting by hand; the reminders and the notice of intent to cancel (LA-0022, ipf-servicing); the BR-0062 procedure (`procedures/nls-return-premium.md`).
- **Not built:** logging an expected refund and its deadlines (LA-0011 and LA-0012 cover only our own cancellations); any offer; refunding a surplus (LA-0014); closing out a shortfall (LA-0015); an early termination in the close.
- **Plans:** none. The return premium map (`workflows/return-premium/map.md`) covers the money that arrives, not the offer.

# 8. Open questions for the spec

**Q1. Who works out the offer, and from what?**\
*Why it matters.* NLS shows finance charge accrued day by day; the offer needs the whole period (K4). TD-0016 already tracks checking the portal's payoff against §342.351.\
*Who answers.* Tripp, by hand for Mac and Tac; development for the spec.

**Q2. What happens if the insured pays the offer and the refund has not been posted by the next installment date?**\
*Why it matters.* After the payment NLS still bills the next installment, and the reminders follow NLS (K8).\
*Answer.* Let them run. Non-payment proceeds as normal even after the offer is paid (Tripp, 2026-12-14): the reminders, the notice of intent to cancel and the notice of cancellation follow, as for any missed installment. The payer is chased in parallel.

**Q3. Which NLS posting writes off the finance charge accrued between the offer payment and the refund?**\
*Why it matters.* It is earned finance charge, not unearned, so the TC 308 used for BR-0062 may not apply. It must be tested in NLS test before the refund arrives.\
*Who answers.* Development, in NLS test.

**Q4. Is the offer figured on the gross refund, and who carries a commission the agency keeps?**\
*Why it matters.* Figuring on the gross keeps the insured's number simple and leaves the agency and insurer to us under §651.162(c). Figuring on the net makes the insured carry the agency's debt.\
*Who answers.* Tripp.

**Q5. Does counsel need to see the offer's wording?**\
*Why it matters.* It is a new offer to insureds. Taking less finance charge than the PFA allows is lawful, and the offer asks the insured to give up no right (§651.164(c)(1)), so the risk is low. No other lender publishes such an offer [E16], so there is no precedent to lean on, which is the reason to have counsel read it.\
*Who answers.* Tripp; recommended for counsel before the Mac and Tac email goes out.

**Needs action now.**

1. **TD-0037.** Fix before the offer goes out (Tripp).
2. **The figure.** $587.19 confirmed against the 12/13 sync (principal $4,478.74, period finance charge $41.83, no late charges); recheck the morning it is sent, pay-by date 12/22.
3. **Counsel.** Have the offer email read before it goes out (Q5).
4. **Q3.** Test the write-off posting in NLS test before the refund arrives (QuoteWell owes it by 1/23).
5. **IPG.** When QuoteWell's refund arrives, ask IPG to remit the $375 commission (not before: the refund confirms the cancellation and the amount).
6. **The close.** A rule for an early termination before the loan closes (K9).

# 9. Conclusion

A voluntary cancellation leaves a live loan with most of its balance coming back from the insurer. The proposal keeps the loan live, says so plainly, and offers to end it for the part the refund does not cover. The keystone is that nothing is accelerated without a missed payment. Mac and Tac runs it by hand; the rules and the spec follow from what it shows.

# Appendix A — Evidence ledger

| # | Fact | Source | Locator | Grade |
|---|---|---|---|---|
| E1 | Cancellation endorsement: policy cancelled 11/24/2026, insured request, pro rata, return premium $3,750 | Document | LIO Specialty endorsement, supplied by Tripp 12/14 | VERIFIED |
| E2 | Insured's signed cancellation request dated 11/24, effective 11/24 12:01 am; reason: business operations not started | Document | ACORD 35 via IPG, supplied by Tripp 12/14 | VERIFIED |
| E3 | QuoteWell credit #10744 dated 12/02, billed to IPG: premium $3,750 less $375 commission, surplus lines tax $181.88, stamping fee $1.50; gross $3,933.38, net $3,558.38 | Document | Supplied by Tripp 12/14 | VERIFIED |
| E4 | QuoteWell collects from the insurer first, then pays whoever remitted the premium (us); asks for ACH details | Mail | Wholesaler to Tripp, 12/07 | VERIFIED |
| E5 | Loan: financed $4,903.61; principal $4,478.74; status 24; installment 2 billed $41.83 finance charge and $429.05 principal; maturity 9/23/2027 | Supabase `nls_loan_sync` | Sync 2026-12-13; queried 12/14 | VERIFIED |
| E6 | Autopay active, $470.88, next debit 12/23, no pending credit | Supabase `subscriptions` | Queried 12/14 | VERIFIED |
| E7 | Down payment $865.34 settled 10/28; installment $470.88 settled 11/27 | Supabase `payments` | Queried 12/14 | VERIFIED |
| E8 | NOPFA mailed by hand (the pipeline's row was abandoned) | Tripp; Supabase `mail_outbox` | 12/14 | REPORTED |
| E9 | The insured declined to pay off | Mail | Agency thread, 11/30 (`workflows/return-premium/map.md` E9) | VERIFIED |
| E10 | Counsel advised sending the NOITC and NOC even when a third party has told us of a cancellation | Tripp | Reported 12/14 | REPORTED |
| E11 | Rule of 78s schedule: 11 × $470.88; finance charge $276.07; periods 1 to 3 earn $46.01, $41.83, $37.65 | Calculation from E5 | Matches NLS's installment 2 billing | INFERRED |
| E12 | PFA: default only for a missed payment; finance charge accrues notwithstanding cancellation of coverage; late charge 5% at 10 days; acceleration with our cancellation | Corpus form | `forms/files/TX-pfa-2026-08-03.ts` lines 105, 124, 132, 136 | VERIFIED |
| E13 | ipf-servicing reads the NLS status code only in nls-sync and agency comp | Code | grep of `supabase/functions`, 12/14 | VERIFIED |
| E14 | The autopay credit path skips the debit and posts an installment to NLS again | Code | TD-0037 | VERIFIED |
| E15 | The close refuses a loan that ends early | Code | bridgeline-close D127 (`workflows/return-premium/map.md` E23) | VERIFIED |
| E16 | No published premium finance practice of a payoff net of an expected refund; the documented norm is to keep billing until the refund is applied, then collect the shortfall or refund the surplus | Web research: Ascend help center (cancellations, return premium), Cover Whale help, Fla. Admin. Code 69O-196.010, N.C.G.S. 58-35-85 | 12/14; large lenders' procedures sit behind logins | INFERRED |

# Appendix B — Method

Designed with Tripp on 2026-12-14 for one live case. The figures were worked from the production loan data and the Rule of 78s and checked against NLS's own billing for installment 2. No independent verifier or red-team pass was run, because this is a proposal to be tested by hand. The map for the automation follows the case.

[^r351]: Tex. Fin. Code §342.351, <https://tcss.legis.texas.gov/resources/FI/htm/FI.342.htm#342.351> (TX-Q-0030).
[^r162]: Tex. Ins. Code §651.162, <https://tcss.legis.texas.gov/resources/IN/htm/IN.651.htm#651.162> (TX-Q-0010, TX-Q-0011, TX-Q-0012).
[^r2511]: 28 Tex. Admin. Code §25.11, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.11> (TX-Q-0013).
[^r164]: Tex. Ins. Code §651.164, <https://tcss.legis.texas.gov/resources/IN/htm/IN.651.htm#651.164>.
[^r161]: Tex. Ins. Code §651.161, <https://tcss.legis.texas.gov/resources/IN/htm/IN.651.htm#651.161>.
[^r2553]: 28 Tex. Admin. Code §25.53, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.53> (TX-Q-0014).
