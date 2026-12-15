---
title: "Return premium: how it runs today, and what automating it depends on"
subtitle: "Bridgeline Premium Finance · XT IPF, LLC · Workflow map (rev. 2)"
---

This memo maps what happens when return premium reaches XT IPF, for whoever writes the spec to automate it.

*Rev. 3 (2026-12-15).* BR-0078 replaced BR-0062 and BR-0075 with one formula for every reduction in what we financed, return premium and our own overcharges alike; a credit that leaves nothing owed now pays the loan off by the same formula, not a Rule of 78s payoff (TD-0044). Installments paid at the old amount go to the next payments (BR-0076). Autopay must be fixed first (TD-0043). Where this memo says BR-0062 or BR-0075, read BR-0078.

*Rev. 2 (2026-12-14).* The crediting method is now BR-0062, which superseded BR-0053, BR-0058 and BR-0059: every remaining installment is lowered and the finance charge recalculated at the PFA's APR. The NLS posting is in `procedures/nls-return-premium.md`. Q2 is answered, and a surplus is refunded down to $1 (BR-0063, DEC-0017). The evidence is unchanged.

- **Grades.** Every step carries an evidence grade, and every fact traces to the evidence ledger in Appendix A.
- **Window.** Evidence dated 2026-01-01 to 2026-12-13.
- **Sources searched:**
  - this corpus;
  - all 24 Bridgeline mailboxes in both domains (2026-03-01 on);
  - Dropbox, Granola, Slack, Linear and Notion;
  - ipf-portal, ipf-borrower, ipf-servicing and bridgeline-close;
  - production Supabase and Modern Treasury, read-only.
- **Not reached:**
  - NLS production transaction history (only the daily snapshots in Supabase);
  - the Susser operating account feed;
  - email attachments.
- **Handling.** Internal. Counsel is cited by issue ID or by date and firm only.

**Defined terms.**

- **Parties:**
  - **"XT IPF"** is the lender.
  - **"The insured"** is the borrower.
  - **"The agency"** is the retail agent on the PFA.
  - **"The wholesaler"** is the wholesale broker or MGA that placed the policy (QuoteWell in the case traced).
  - **"The insurer"** is the carrier bearing the risk.
- **Money terms:**
  - **"Return premium"** is premium an insurer gives back on a financed policy, whatever the reason: an audit, a reduction, a cancellation.
  - **"Mid-term"** return premium arrives while the loan is live and some financed coverage remains.
  - **"Surplus"** is return premium beyond what the insured owes.
  - **"Shortfall"** is what the insured still owes after the last expected return.
  - **"Posted"** means entered on the loan in NLS.
- **Systems:** **"MT"** is Modern Treasury.
- **Grades:**
  - **VERIFIED:** seen in a system of record and re-opened by the verifier.
  - **REPORTED:** stated in mail, a meeting or a document.
  - **INFERRED:** our own reading, with its inputs shown.
  - **REQUIRED:** no case shows it; a corpus rule says it must happen.
  - **UNKNOWN:** looked for, not found.

# 1. Executive summary

**What happens today.** XT IPF has never received return premium from an insurer or wholesaler [E1, E2].

There is one pending case, BPF-7410346:

- The insured cancelled their only policy on 11/24, with $3,933.38 gross to return [E8].
- As of the 12/12 sync, nothing had arrived. The loan is still performing, and autopay is set to debit again on 12/23 [E3, E4].

There is one near-case, BPF-2090044:

- An agency returned $31.47 of overfunded premium by ACH on 7/29 [E14].
- It has never been posted to the loan [E16].

No system supports any step: no intake, no matching, no posting, no notice to the insured, no surplus refund, no tracking of what is still owed [E20–E24]. Tripp does every step by email.

**Basis.**

- **The two cases** were traced across mail, Dropbox, Granola, Supabase and MT.
- **The absence of other cases** comes from data, not silence:
  - one inbound non-borrower payment in MT's whole history [E2];
  - no NLS principal drop outside an installment across 3,660 daily snapshots [E1].
- **The weakest load-bearing claim** is the wholesaler's routing rule: it pays whoever remitted the premium, which is us. It rests on QuoteWell's own words, so it is REPORTED [E10].

**What automating it depends on, and what is still open.**

- **The keystone (K1)** is knowing about a return, and the cash, on the day they arrive. Every legal deadline in the workflow runs from the day of receipt.
- **The single most important open question (Q1)** is what a loan becomes when every financed policy is cancelled:
  - keep billing and credit the return (today's practice);
  - or accelerate it into status 26 (the Credit Loss Policy).

  Tripp answers it.
- **Two live items need action before any spec:**
  - confirm QuoteWell has the remittance instructions before the 12/23 debit on BPF-7410346;
  - post BPF-2090044's $31.47.

# 2. The workflow

**Parties.**

| Party | Role in this workflow |
|---|---|
| The insurer | Computes the return. It also owes XT IPF notice of any return premium.[^p137] |
| The wholesaler | Collects from the insurer and pays whoever remitted the premium [E10]. |
| The agency | Learns first and forwards the paperwork [E6, E8]. |
| XT IPF | Receives the cash into MT, posts in NLS, and notifies and refunds the insured. |

**Scope.**

- **Starts** when XT IPF learns of, or receives, premium returned on a policy it financed.
- **Ends** when:
  - the return is posted effective the day received;
  - the insured and the agency are told the new figures;
  - any surplus is refunded;
  - any shortfall is billed or closed out.
- **Out of scope:**
  - sending the notices of intent and of cancellation (`views/stage-cancellation.md`);
  - additional premium (workstream 3);
  - borrower overpayments (BR-0064);
  - chasing a late insurer after a non-payment cancellation (LA-0011, LA-0012), which is touched only where it shares a step.

**How it runs, and what the rules add.** Solid boxes are what people do today. Dashed boxes are steps the rules require that no case shows.

![Return premium as practiced and as required. Gold is the money path.](flow.png){width=100%}

| Step | What happens | Who, in which tool | Manual or automated | Grade |
|---|---|---|---|---|
| 1 | The insurer reduces or cancels the policy. The wholesaler issues an endorsement and sends a return premium invoice to the agency. | Wholesaler | Manual | VERIFIED [E8] |
| 2 | The agency forwards the paperwork to XT IPF. | Agency, email | Manual | VERIFIED [E6, E8] |
| 3 | Tripp tells the agency what to do and estimates the shortfall. | Tripp, email | Manual | VERIFIED [E6, E9] |
| 4 | The wholesaler collects from the insurer, asks where to pay, and pays by ACH. | Wholesaler | Manual | REPORTED [E10, E11] |
| 5 | The cash lands in MT. No system picks it up. | MT | Manual | VERIFIED [E14, E20] |
| 6 | It is posted to the loan. | Nobody yet | None | VERIFIED as not done [E16] |

**What the rules require that no one has done yet:**

| Step | What happens | Rule | Grade |
|---|---|---|---|
| 7 | Record the expected return on the day we learn of it, with the amount, the policy and the payer. | LA-0011 | REQUIRED |
| 8 | Match the cash to the loan on the day it lands. | BR-0062, BR-0008 | REQUIRED |
| 9 | Post in NLS effective the receipt date: the return off principal, the finance charge credit, and every remaining installment lowered. | BR-0062, BR-0008 | REQUIRED |
| 10 | Email the insured and the agency the revised schedule the same day. | BR-0029, BR-0062 | REQUIRED |
| 11 | Refund any surplus of $1 or more by ACH within 20 days. | BR-0063, DEC-0005, DEC-0017 | REQUIRED |
| 12 | Recover the agent's unearned commission. | LA-0012 | REQUIRED |
| 13 | Bill or close out the shortfall, and set the NLS status. | LA-0015, DEC-0006 | REQUIRED |
| 14 | Book it in the close (accounts 1220, 1230 and 2030). | none in the close yet | REQUIRED |

**What to do when it arrives.** The decision tree below is the rules applied to each receipt. The two warm boxes depend on Q1.

![Deciding what to do with a receipt of return premium.](tree.png){width=100%}

# 3. Objectives

1. **Legal compliance.**
   - Credit the return the day it arrives, effective that day.[^q56]
   - Tell the insured promptly.[^q33]
   - Refund a surplus within 20 days.[^q15]

   Success means every receipt is posted with its receipt date and the email goes out the same day.
2. **Financial protection.**
   - Every return owed reaches XT IPF, including the agent's unearned commission.
   - Nothing sits unapplied.

   Success means no receipt is unapplied past the day it lands, and no expected return is forgotten.
3. **The agency.** Agents know what to do when an insured cancels or is audited, and where to send money, without a bespoke email from Tripp.
4. **The insured.**
   - They see the balance fall and understand why.
   - They stop being billed once the loan is satisfied.
   - Any surplus comes back to the account they pay from.

# 4. The constraints the design rests on

**Law and rules**

**K1. A return is effective, and must be credited, the day XT IPF receives it (keystone).**\
*Source.* TX-Q-0056 and TX-Q-0014.[^q56] BR-0062 (2026-12-14) lowers every remaining installment to PMT(APR/12, k, scheduled balance less the return), k being the installments due after the day received. BR-0008 requires the NLS effective date to equal the receipt date.\
*What it forces.* Same-day visibility of the cash and of which loan it belongs to. Every other deadline runs from this date.

**K2. The insured is told the same day.**\
*Source.* TX-Q-0033;[^q33] BR-0029 and BR-0062. §25.50(3) requires notice of the decrease, its effective date and the method.\
*What it forces.* An automatic email carrying the revised schedule, whose content comes from the new NLS schedule.

**K3. A surplus goes back within 20 days, none under $1.**\
*Source.* TX-Q-0015;[^q15] BR-0063, DEC-0005 and DEC-0017. The statute would allow keeping a surplus under $5; we refund down to $1. Failing to return it is a licence ground.\
*What it forces.* A refund rail to the insured's account on file, with a clock. None exists today [E22].

**K4. Payment through an agent's account current is not payment by the insurer.**\
*Source.* TX-P-0035.[^p35] The insurer owes notice of any return premium.[^p137]\
*What it forces.* The workflow must track money held by the agency and chase it, not treat the agency's paperwork as the end of the insurer's duty.

**K5. After a cancellation, the insurer has 60 days and a surplus lines agent 60 days. Account current does not count.**\
*Source.* TX-Q-0010, TX-Q-0013; BR-0006 and DEC-0004 (chase at day 45).\
*What it forces.* An expected-return receivable with clocks, shared with the cancellation stage.

**Systems**

**K6. Nothing ingests inbound third-party cash.**\
*Source.* `ipf-borrower/src/app/api/webhooks/mt/route.ts`, which handles payment-order events only [E20].\
*What it forces.* A new MT incoming-payment path, or a person watching for it.

**K7. NLS has the statuses but no posting recipe.**\
*Source.* `ipf-portal/src/lib/services/nls/nls-client/rest-client.ts`: 26 CARRIER REFUND PEND and 27 BORROWER REFUND PEND exist, and no code sets them [E21]. BRI-444 is in Backlog.\
*What it forces.* A status sequence. The codes are settled by BR-0062: TC 220, TC 308 and a new installment amount in one commit block (`procedures/nls-return-premium.md`).

**K8. The close has no rule for it.**\
*Source.* `bridgeline-close`: accounts 1220, 1230 and 2030 are unused, and early termination is refused at Generate (D127) [E23].\
*What it forces.* The first loan paid off by return premium blocks the month-end close until that rule is built.

**K9. The borrower portal mislabels it.**\
*Source.* `ipf-borrower/src/lib/nls/fetchPayments.ts` labels any non-502 row with no payment record, such as a carrier refund, "monthly", and statuses 27–29 read "Unknown" [E24].\
*What it forces.* A label and a status mapping for the insured's dashboard.

**Counterparties**

**K10. The wholesaler pays whoever remitted the premium, after it collects from the insurer, and invoices the agency rather than XT IPF.**\
*Source.* QuoteWell, meeting 11/16 and email 12/07 [E10, E11]. Up to 120 days to process (Notion advisory, 2026-05-15) [E26].\
*What it forces.* We hear of the return through the agency, and wait on the wholesaler for the cash.

**People and time**

**K11. Tripp is the only person who does any step. No one owns payables@ or inbound cash.**\
*Source.* Every case [E6–E16].\
*What it forces.* Same-day posting depends on one person reading mail.

# 5. Cases traced

## BPF-7410346, Mac And Tac Industrial (pending)

The only true return premium XT IPF has faced. It shows that we hear of a return through the agency, wait on the wholesaler, and keep billing in the meantime.

- **Parties:** agency IPG, wholesaler QuoteWell, carrier LIO Specialty; one GL policy.
- **Loan:** $4,903.61 financed, 25% minimum earned premium.

| Date | Source | Event | Grade |
|---|---|---|---|
| 10/23 | Supabase | Down payment $865.34, settled 10/28 | VERIFIED [E3] |
| 11/16 | Granola | QuoteWell explains it returns premium to whoever remitted it | REPORTED [E10] |
| 11/23 | Supabase | First installment $470.88 by autopay, settled 11/27 | VERIFIED [E3] |
| 11/24 | Endorsement | Policy cancelled at the insured's request, pro rata | VERIFIED [E8] |
| 11/25 | Mail, Slack | Tripp's guidance to IPG; internal discussion of a loss under $1k | VERIFIED [E6, E7] |
| 11/30 | Mail | The insured declines to pay off; the return is to go against the loan | VERIFIED [E9] |
| 12/02 | Mail | IPG forwards the endorsement; counsel contacted | VERIFIED [E8] |
| 12/07 | Mail | QuoteWell sends its credit #10744 with the return premium invoice | VERIFIED [E8, E11] |
| 12/07 | Mail | QuoteWell has not collected from the carrier; asks for ACH details | VERIFIED [E11] |
| 12/08 | Dropbox | ACH remittance instructions created | VERIFIED [E12] |
| 12/12 | Supabase | Principal $4,478.74, status 24, 0 days past due; autopay active, next debit 12/23 | VERIFIED [E4] |

- **Elapsed:** 19 days from cancellation, and no cash yet.
- **Where it left the documented path:** the nearest written procedure, the Credit Loss Policy, would move the loan to status 26 and accelerate it [E25]. That policy is written for a cancellation after a borrower default, not one the insured asked for, so this loan was left performing and no rule says otherwise.
- **The shortfall** is about $920 if XT IPF receives the $3,558.38 net credit, or about $545 if IPG also returns its $375 commission. Both are before interest (INFERRED from E4, E8).

## BPF-2090044, Blue Prairie (received, never posted)

A premium reduction under §25.50: the broker fee fell at binding, so XT IPF overfunded the premium by about $31. It shows that money can sit for months with nothing to flag it.

| Date | Source | Event | Grade |
|---|---|---|---|
| 7/13–14 | Mail | Tripp notices the overfunding and asks Securance to return it | VERIFIED [E13] |
| 7/28 | Mail | Securance asks how to send it; Tripp sends an MT payment link | VERIFIED [E13] |
| 7/29 | MT | $31.47 ACH in from Securance, "Refund Overpayment for Loan# BPF-2090044" | VERIFIED [E14] |
| 7/31 | Mail | Tripp: apply it to future installments, and re-amortize when an amount is substantial | VERIFIED [E15] |
| 7/17–11/17 | Supabase | Each principal drop equals that month's billed principal; no $31.47 credit | VERIFIED [E16] |

- **Elapsed:** 4.5 months unposted, and counting.

# 6. Volumes and timings

| Measure | Value | Period | Source | Grade |
|---|---|---|---|---|
| Return premium received from an insurer or wholesaler | 0 | all history | MT, NLS snapshots | VERIFIED [E1, E2] |
| Premium returned by an agency | 1 ($31.47) | all history | MT | VERIFIED [E14] |
| Pending returns | 1 ($3,558.38 net to $3,933.38 gross) | as of 12/12 | Mail, Supabase | VERIFIED [E4, E8] |
| Cancellations by XT IPF | 0 (no Notice of Cancellation ever created) | all history | Supabase mail tables | VERIFIED [E5] |
| Executed agreements | 45 | all history | Supabase | VERIFIED [E5] |
| Receipt to posting | 4.5 months and open (one case) | 7/29 to 12/12 | MT, NLS snapshots | VERIFIED [E16] |
| Wholesaler processing time | up to 120 days | advisory | Notion | REPORTED [E26] |

# 7. Variations and edge cases

| Variation | Seen | How it was handled | Grade |
|---|---|---|---|
| Every policy on the loan cancelled at the insured's request | 1 | Loan left performing; return to be credited; shortfall to be collected | VERIFIED [E4, E9] |
| One policy of several cancelled, an audit, or a reduction | 0 | No case | UNKNOWN |
| Return net of commission, with the commission billed to the agency | 1 | Not yet resolved | VERIFIED [E8] |
| Taxes and fees in the return ($181.88 surplus lines tax, $1.50 stamping fee) | 1 | Not addressed | VERIFIED [E8] |
| Short rate and minimum earned premium shrink the return | 1 | Shortfall expected | REPORTED [E6, E27] |
| Return sent to the agency, not to us | 0 here | The wholesaler returns premium to whoever paid it; agencies apply returns to the balance | REPORTED [E10, E27] |
| Overfunding at binding returned by the agency | 1 | Received; not posted | VERIFIED [E14, E16] |
| Insured pays off before the return arrives | 0 | Tripp's preferred route; the return would then be a surplus | REPORTED [E6] |
| Risk retention group or captive | 0 | Whether they return premium at all is open | REPORTED [E28] |

# 8. Pain points

- **The insurer never tells us.** In every case we heard through the agency [E6, E8], although the insurer owes notice.[^p137]
- **No standing remittance instructions** existed until a wholesaler asked, on 12/07 [E11, E12].
- **Received money is not applied.** BPF-2090044's $31.47 has been held for 4.5 months [E16].
- **One person.** Tripp gives the guidance, does the maths and talks to counsel. A Claude artifact served as the procedure [E7].
- **Billing continues on a cancelled policy** while the return is pending. That is correct until the cash arrives (BR-0062 lowers the installments from then), but the insured has not been told why [E4].

# 9. What exists today

- **Automated:** nothing.
- **Built but unused:**
  - NLS statuses 26 and 27, captured by nls-sync [E21];
  - the notice of cancellation and NOPFA wording that tells insurers return premium belongs to XT IPF;
  - accounts 1220, 1230 and 2030 in the close's chart [E23].
- **Not built:**
  - LA-0035 (manual);
  - LA-0011, LA-0012, LA-0014 and LA-0015;
  - TD-0021 (the development item);
  - BRI-444 (Backlog).
- **Plans:**
  - `ipf-portal/docs/plans/2026-10-26-additional-premium-endorsements.md` (draft v4) excludes decreases (D3);
  - the email copy deck holds a placeholder, "#27 Borrower Refund Notification (v2)";
  - no return premium spec exists.
- **Documents:**
  - Collection Policy (2026-03-04);
  - Credit Loss Policy FIN-CL-001 (2026-01-28) [E25];
  - ACH Remittance Instructions (2026-12-08) [E12];
  - `procedures/nls-return-premium.md` and its script (2026-12-14), the NLS posting for BR-0062.
- **Skills:**
  - none covers receiving or posting return premium;
  - `bridgeline-agency-comp` says a voluntary cancel repaid by return premium ends in status 30, which triggers the commission offset.

# 10. Contradictions

**Credit or accelerate a loan whose policies are all cancelled.**

- *The corpus:* LA-0035 includes "a policy cancelled by the insured mid-term", and BR-0062 credits it and lowers the remaining installments.
- *The Credit Loss Policy:* status 26, accelerated maturity, unearned interest written off [E25]. It is written for a cancellation after a borrower default; an insured-request cancellation is outside its scope.
- *What happens:* status 24, autopay running [E4].

**Crediting method (resolved).**

- *Before:* BR-0053, method 1, which rejected re-amortizing.
- *Practice:* on 7/31 Tripp chose to re-amortize when an amount is substantial [E15].
- *Now:* BR-0062 re-amortizes every return, whatever its size.

**Same-day posting.**

- *BR-0062 and BR-0008:* post on the day of receipt.
- *What happens:* the one receipt is unposted after 4.5 months [E16].

**Who tells us.**

- *The rule:* the insurer owes notice.[^p137]
- *What happens:* the agency forwards the wholesaler's paperwork, and the wholesaler invoices the agency [E8, E11].

**Credit forward or refund.**

- *BR-0054's note:* money owed to an insured is refunded, not credited forward (replaced 2026-12-15 by BR-0079: credited while the loan is live).
- *The overfunding:* it was to be credited forward [E15].
- *The resolution:* §25.50 treats an overfunding as a premium reduction (TX-I-0013), so BR-0078 applies: the remaining installments fall.

# 11. Open questions for the spec

**Q1. What does a loan become when every financed policy is cancelled?**\
*Why it matters.* It sets the NLS status, whether billing and interest continue, when the agency comp offset runs, and the close. The options are to credit and keep billing (LA-0035, today's practice), or to accelerate into status 26 (the Credit Loss Policy).\
*Who answers.* Tripp.

**Q2. Answered.** BR-0062 (2026-12-14): every return lowers every remaining installment, with no threshold. The NLS posting and a script that computes it are in `procedures/nls-return-premium.md` and `procedures/scripts/return_premium.py`.

**Q3. Where is return premium paid, and how do payers reference the loan?**\
*Why it matters.* Matching cash to loans depends on it. The options:

- the 12/08 instructions printed on every NOPFA and remittance;
- a per-loan reference;
- MT virtual accounts.

*Who answers.* Tripp and ops.

**Q4. Are taxes and fees credited to the loan, and do we expect the gross return or the net, with the commission collected from the agency?**\
*Why it matters.* It sets the expected amount, the receivable and the shortfall.\
*Who answers.* Tripp. Counsel only if the statute is unclear.

**Q5. What is recorded before the money comes, and by whom?**\
*Why it matters.* Without an expected return, nothing can be late. The options are an entry by ops from the endorsement, or extending LA-0011's tracker to mid-term returns.\
*Who answers.* Tripp.

**Q6. Who sees inbound cash the day it lands, and what alerts if it stays unapplied?**\
*Why it matters.* K1 is a legal deadline. The options:

- an MT incoming-payment webhook plus a Slack alert;
- a daily match in the close;
- a named person on payables@.

*Who answers.* Tripp.

**Q7. How is a surplus refunded?**\
*Why it matters.* It has a 20-day limit, and there is no MT credit to a borrower today. The options are an ipf-borrower MT credit, or a manual payment in the MT dashboard.\
*Who answers.* Tripp and development.

**Q8. What does the notice to the insured say, and in whose voice?**\
*Why it matters.* It has a same-day deadline and required content (K2). A balance reduction is not a delinquency notice, so it could be co-branded.\
*Who answers.* Tripp.

**Q9. How is a shortfall collected after a voluntary cancellation?**\
*Why it matters.* It happens on every cancellation, because of minimum earned premium and short rate. The options are to keep the schedule, send a demand letter (LA-0015), or write off below a floor.\
*Who answers.* Tripp; counsel was consulted on 12/04.

**Needs action now.**

1. **BPF-7410346.** Confirm QuoteWell has the 12/08 instructions, and decide whether the 12/23 autopay debit runs.
2. **BPF-2090044.** Post the $31.47 effective 7/29 under BR-0078 (an overcharge in the amount financed, paid out and returned by the agency), credit the $18.35 on installments already paid to the next payments (BR-0076), and send the insured one notice with the revised schedule. Waits for TD-0039's NLS pressure test, the close's posting rules (TD-0045) and, if the loan is on autopay, TD-0043.

# 12. Conclusion

Return premium is a handful of manual emails around one person.

- **What has happened:** it has happened once in full, and once in small form. Neither has been posted.
- **The keystone:** knowing about the return and the cash on the day they arrive. Every deadline runs from that date.
- **The decision that shapes the rest:** Q1, credit or accelerate.
- **Next stage:** an audit adds little with two cases. The next stage is `spec-workflow`.

# Appendix A — Evidence ledger (post-verification)

| # | Fact | Source | Locator | Grade |
|---|---|---|---|---|
| E1 | No NLS principal drop outside an installment that could be return premium | Supabase `nls_loan_history` | 3,660 rows, 2026-04-22 to 12-12; queried 12/13 | VERIFIED |
| E2 | One inbound payment from a non-borrower in MT's history | MT incoming payment details | Listed 12/13 | VERIFIED |
| E3 | BPF-7410346: down payment settled 10/28; installment settled 11/27 | Supabase `payments` | Agreement for BPF-7410346; queried 12/13 | VERIFIED |
| E4 | BPF-7410346: status 24, principal $4,478.74; autopay active, next debit 12/23 | Supabase `nls_loan_sync`, `subscriptions` | Sync 12/12 15:46 UTC | VERIFIED |
| E5 | No Notice of Cancellation rows; 45 executed agreements | Supabase `mail_outbox`, `agreements` | Queried 12/13 | VERIFIED |
| E6 | Tripp's 11/25 guidance to the agency on cancellation, refund routing, shortfall and the 10-day forwarding duty | Mail | bridgelinepf.com to the agency domain, 11/25 | VERIFIED |
| E7 | Internal discussion: unsure of our role, loss under $1k, a Claude artifact as the procedure | Slack DM | 11/25 | VERIFIED |
| E8 | Endorsement effective 11/24, insured request, pro rata, return premium $3,750. QuoteWell credit #10744 dated 12/02, billed to the agency: premium $3,750, commission $375, surplus lines tax $181.88, stamping $1.50; gross $3,933.38, net $3,558.38 | Mail, Dropbox | Endorsement: agency to Tripp 12/02, Dropbox upload 12/07. Credit memo: QuoteWell to Tripp 12/07, attached invoice PDF (not in Dropbox) | VERIFIED |
| E9 | The insured will not pay off; the return goes against the loan; about $500 expected to remain | Mail | Agency thread, 11/30 and 12/03 | VERIFIED |
| E10 | QuoteWell returns premium to whoever remitted it | Granola | Meeting 11/16 | REPORTED |
| E11 | QuoteWell has not collected from the carrier, sends its invoice to the agent, asks for ACH details | Mail | Wholesaler domain to Tripp, 12/07 | VERIFIED |
| E12 | ACH remittance instructions to XT IPF at Cross River Bank, advice to payables@ | Dropbox | Operations/ACH Authorization, 12/08 | VERIFIED |
| E13 | Overfunding found ($15,961.11 financed against $15,929.64 final); Securance asks how to refund; MT payment link sent | Mail | Agency thread, 7/13–7/28 (subject lines say BPF-2090004, a typo for BPF-2090044) | VERIFIED |
| E14 | $31.47 ACH in from Securance referencing BPF-2090044 | MT | Incoming payment detail, 2026-07-29 | VERIFIED |
| E15 | Decision to credit forward, and re-amortize when substantial | Mail | Tripp to the agency, 7/31 | VERIFIED |
| E16 | BPF-2090044 principal drops equal billed principal every month; no extra credit | Supabase `nls_loan_history` | 6/18 to 11/17; queried 12/13 | VERIFIED |
| E20 | The MT webhook handles payment orders only; incoming payments are unhandled | Code | `ipf-borrower/src/app/api/webhooks/mt/route.ts:123-193` | VERIFIED |
| E21 | NLS statuses 26 and 27 defined, set by no code | Code | `ipf-portal/src/lib/services/nls/nls-client/rest-client.ts:392-405` | VERIFIED |
| E22 | No MT credit to a borrower exists | Code, MT | Grep of all repos; 89 credit orders, none to a borrower | VERIFIED |
| E23 | No return premium rule in the close; refund accounts unused; early termination refused | Code | `bridgeline-close` chart; `engine/generate_journal_entries.py:1566` | VERIFIED |
| E24 | Portal labels non-502 rows with no Supabase payment record (a carrier refund, for one) "monthly"; statuses 27–29 read "Unknown" | Code | `ipf-borrower/src/lib/nls/fetchPayments.ts`; `route.ts:18-27` | VERIFIED |
| E25 | Credit Loss Policy §4: Carrier Refund Pend (status 26) accelerates maturity and writes off unearned interest; written for cancellation after a borrower default | Dropbox | FIN-CL-001, 2026-01-28 | VERIFIED |
| E26 | Wholesalers may take up to 120 days to process cancellation refunds | Notion | Advisory note, 2026-05-15 | REPORTED |
| E27 | Agents misquote minimum earned premium and short rate, so returns come back short; agencies apply returns to the balance | Granola, mail | Premium finance company president, meeting 9/30; Securance 7/28 | REPORTED |
| E28 | Whether risk retention groups and captives return premium is open | Granola | Meetings 10/29, 11/23 | REPORTED |

**Retraction log.**

- *"QuoteWell's credit is $3,933.38 gross including commission"* was corrected. The gross is premium plus tax and fee; the $375 commission is netted out of it [E8].
- *"Mac And Tac money arrived"* was removed. No MT record exists through 12/12 [E2].
- *"The agency forwarded QuoteWell's credit memo on 12/02"* was corrected by the verifier. The agency forwarded only the endorsement; QuoteWell sent the credit memo on 12/07, and it is not in Dropbox [E8].
- *"An agency partner said returns are hard to track"* was corrected by the verifier. The speaker runs a premium finance company, and said returns come back short because agents misquote minimum earned premium and short rate [E27].
- *"The Credit Loss Policy sets the path for a cancelled loan"* was narrowed by the verifier. It covers cancellation after a borrower default only [E25].
- *"Every non-502 row reads 'monthly'"* was narrowed by the verifier. That is the fallback for rows with no payment record [E24].
- E25 was regraded from REPORTED to VERIFIED: the policy is a file of record.

# Appendix B — Method

1. The workflow was framed from the corpus's workstream 4.
2. Four parallel evidence lanes swept the sources: mail; code and plans; data; and files, meetings, chat and skills. Each returned facts with locators.
3. Two cases were traced across sources.
4. The data facts were re-checked directly against Supabase on 12/13.
5. An independent verifier re-opened the primary source for rows E6–E15 and E20–E28 without seeing the draft's conclusions. Of those 19 rows it confirmed 14, corrected 2 (E8, E27) and narrowed 3 (E13, E24, E25); every change is in the retraction log.
6. Raw mail, transcripts and query results stayed in scratch.
7. Counsel material is cited by date and firm only.

[^p137]: 28 Tex. Admin. Code §25.8, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.8> (TX-P-0137).
[^q56]: 28 Tex. Admin. Code §25.50, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.50>, and §25.52, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.52> (TX-Q-0056, TX-P-0132, TX-P-0134). Finance charge stops on returned premium the day received, §25.53, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.53> (TX-Q-0014).
[^q33]: 28 Tex. Admin. Code §25.48, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.48> (TX-Q-0033, TX-P-0067).
[^q15]: Tex. Ins. Code §651.162, <https://tcss.legis.texas.gov/resources/IN/htm/IN.651.htm#651.162>, and 28 Tex. Admin. Code §25.10, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.10> (TX-Q-0015).
[^p35]: 28 Tex. Admin. Code §25.64, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.64> (TX-P-0035).
