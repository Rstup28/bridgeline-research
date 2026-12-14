---
title: "The amendment flow: how financing additional premium on a live loan runs today, and what automating it depends on"
subtitle: "Bridgeline Premium Finance · XT IPF, LLC · Workflow map (rev. 3)"
---

This memo maps what happens when an endorsement to a policy we financed raises the premium and the insured wants the increase financed onto the loan. It is written for whoever specs the automation (`spec-workflow`).

**What changed from rev. 2.** Three decisions from Tripp (2026-12-14) and one new body of evidence:

- **The flow's name.** It is now the amendment flow. It covers additional premium only; return premium is its own workflow.
- **The order.** We price the increase first, and then put the MOA in front of the insured and the agency to sign. Signing cannot come before pricing.
- **No loan B if NLS can avoid it.** Rev. 2 followed the v4 design: a separate NLS loan for the increase. Tripp asked whether loan A's schedule can be amended in NLS directly. We tested it in the NLS test database on 2026-12-14, and it can: one block of three changes posts the increase onto loan A in every loan state tested (section 5). That removes loan B and most of the design work rev. 2 listed for it.
- **The new evidence.** A pressure-test skill for NLS changes (`ipf-portal/.claude/skills/nls-pressure-test/`), and its runs [E36–E39].

The rest was carried over from rev. 2 (2026-12-14), which re-gathered and graded rev. 1's evidence.

- **Grades.** Every step carries an evidence grade, and every fact traces to the evidence ledger in Appendix A.
- **Window.** Evidence dated 2026-03-01 to 2026-12-14.
- **Sources searched:**
  - this corpus on `main` and two unmerged branches (origination and NOPFA, agency fee limits);
  - all 24 Bridgeline mailboxes in both domains, with partners@, support@, processing@ and payables@;
  - Dropbox, Granola, Slack, Linear and Notion;
  - ipf-portal, ipf-borrower, ipf-servicing and bridgeline-close at their current heads, plus open ipf-portal PR #606;
  - production Supabase and Modern Treasury, read-only;
  - the NLS **test** database (XT_IPF_Test), written to for the tests in section 5 and nowhere else.
- **Not reached:**
  - NLS production (this session's credentials open only the test database), so the daily NLS snapshots in Supabase stand in;
  - email attachments, Teams, phone calls, and a contractor's personal mailbox;
  - Modern Treasury's returns endpoint, and bank accounts outside Modern Treasury.
- **Handling.** Internal. Counsel is cited by issue ID, or by date and firm only.

**Defined terms.**

- **Parties:**
  - **"XT IPF"** is the lender, doing business as Bridgeline Premium Finance.
  - **"The insured"** is the borrower.
  - **"The agency"** is the retail agent on the PFA.
  - **"The wholesaler"** is the wholesale broker or MGA that placed the policy and bills it.
  - **"The insurer"** is the carrier.
- **Workflow terms:**
  - An **"endorsement"** is a mid-term change to a financed policy, issued by the insurer.
  - **"Additional premium"** is an endorsement's premium increase.
  - **"Financed onto the loan"** means XT IPF advances the additional premium to the billing party and the insured repays it in installments, under a Memorandum of Agreement.
  - The **"MOA"** is the Memorandum of Agreement of §651.154(b) and §25.49.
  - **"Loan A"** is the existing loan. **"Loan B"** was the v4 design's separate NLS loan for the increase; this revision replaces it.
  - **"The amendment block"** is the one NLS posting that amends loan A: a principal advance of the increase (TC 100), the precomputed finance charge on it (TC 110), and a new installment amount.
  - **X** is the amount financed, **k** the number of loan A's installments NLS has not yet billed, **dP** the rise in each of those installments, and **C** the finance charge on the increase (C = k × dP − X).
  - **"v4"** is ipf-portal's draft spec `docs/plans/2026-10-26-additional-premium-endorsements.md`.
- **Systems:** **"MT"** is Modern Treasury; **"NLS"** is the Nortridge loan system. **"NLS test"** is its test database.
- **Grades:**
  - **VERIFIED:** seen in a system of record (a production row, an MT object, a file in Dropbox, code at a commit, a message in a mailbox, a posting read back from NLS test) and re-opened.
  - **REPORTED:** stated in mail, a meeting, Slack or a document, not seen in a system of record.
  - **INFERRED:** our own reading or calculation, with its inputs shown.
  - **REQUIRED:** no case shows it; a corpus rule or requirement says it must happen.
  - **UNKNOWN:** looked for, not found.

  A conclusion carries the weakest grade of what it rests on. A result from NLS test is VERIFIED **for the test database**: it shows what NLS does, not that production has done it.

  Steps that come only from Tripp's decisions or from the v4 draft are marked **DESIGN**: a status, not evidence. None of those decisions is yet a corpus record.

# 1. Executive summary

**What happens today.** XT IPF has never financed an endorsement onto a live loan [E1–E5]. Across 53 loans originated 2026-03-09 to 2026-12-14:

- no NLS note, installment or maturity rose after origination in the daily snapshots, which start 2026-04-22; the MT and agreement checks cover the earlier loans;
- no application has a second agreement, and no agreement a second payout record;
- MT payouts equal the priced premium on all 37 loans MT paid;
- no MOA has ever been sent, signed or filed.

There has been one true case. Academia Del Valle (BPF-8996381) had a $78.67 additional-insured endorsement in October 2026 [E8–E11]. The agency emailed Tripp, Tripp declined to finance it within about 23 hours, and the agency was asked to collect it through its usual finance company's payment link. Whether the insured paid is UNKNOWN [E11].

One similar request, to add a policy to a live PFA (Power Manufacturing, BPF-8793232, May 2026), ended with the insured paying in full [E12]. One endorsement was financed only because it arrived before signing and was priced in (Hawthorne, BPF-5118578, $150) [E14]. Every case went to Tripp personally, by email. Nothing in any system supports any step [E18–E22].

**NLS can amend loan A in place (VERIFIED in NLS test).** One block posts the increase onto loan A:

- a principal advance of X (TC 100);
- the finance charge C as precomputed interest (TC 110);
- the installment raised by dP.

dP spreads X over the k installments NLS has not yet billed, at the loan's rate. NLS then re-spreads the loan's whole finance charge by the Rule of 78s, keeps the due dates and the maturity, and collects exactly the old total plus X + C. The postings carry GL entries (1200/1022 and 1250/2120). On the $10,000 test loan, $1,500 over 9 installments raised the installment from $1,046.36 to $1,220.04, with C = $63.12 [E36].

Three things NLS does not do, which the code must:

- **It cannot undo the block.** NLS has no reversal for TC 100 or TC 110. The best correction found leaves the finance charge's earning pattern changed and shows a payment the insured did not make [E37]. So a wrong posting has to be made impossible, not fixed afterwards.
- **It checks almost nothing.** The same block posted twice posts twice. An installment of 0, or of "abc", is accepted [E38]. The code checks every figure, and looks for the block's references on the loan, before it posts.
- **It cannot post in the future, and the date matters.** No effective date can be after today, so production posts a block on or after the day it takes effect. Between the two, NLS processes the loan every night: it can issue a bill or apply a payment in that gap. In NLS test it handled every such gap tried (effective 1, 6 and 14 days back, across a bill already issued, a payment already applied, and a payment dated before the block but posted after it) exactly as on the day. One rule follows: the bill NLS has already issued is never re-issued, so the posting day, not the effective date, decides which installments change. [E39]

**Basis.**

- **The cases** were traced across mail, Dropbox, Supabase and MT.
- **The absence of financed cases** comes from data, not silence: 3,752 daily NLS snapshots, every agreement, payout record and MT order [E1–E5].
- **The NLS behaviour** comes from loans built and amended in NLS test, each beside an untouched twin, and read back field by field [E36–E39]. Production NLS has never received the block.
- **The weakest load-bearing claim** is that the block behaves in production as in test. The test database runs the same IPF loan template, but no production loan has been amended (INFERRED). The skill's rule is that the first production posting is done by hand, with NLS production read before and after.

**What automating it depends on, and what is still open.**

- **The keystone (K1)** is still the MOA timing rule: the eleven figures must reach the insured in writing before the first payment of the amended schedule. With the block, that payment is loan A's first unbilled installment. NLS bills 10 days before each due date, so the block must post, and the MOA be signed, before that bill goes out. Otherwise the increase moves a month (INFERRED from E36).
- **The order is settled:** the agency requests, we price, the insured and the agency sign the MOA, the block posts, we pay the billing party, and the insured is emailed the new schedule the same day.
- **Loan B's design problems mostly fall away** (section 10): no second application, agreement, login, autopay subscription or loan number. Four remain: the payout to the billing party and its commission; the money checks before paying; invoice numbers; and the dates that the close and agency comp read.
- **Consolidation is now literal.** The vF says it amends "the Premium Finance Agreement to include and incorporate" the increase. One loan, one account number, one schedule matches that. Rev. 2's question for counsel about loan B (Q9) is withdrawn.
- **New open questions (section 12):**
  - Is there a down payment on the increase, and where does it go?
  - "Add it to the next payment" cannot be done with the block: NLS sets every unbilled installment at once.
  - The payoff and refund figures after NLS re-spreads the finance charge.
  - Which effective date the block takes, and what the code does when NLS bills or applies a payment between that date and the posting.
- **Needs action now (section 12):** confirm with IPG that the Academia insured paid the $78.67, since an unpaid endorsement can lead the insurer to cancel [E11, E16]; correct LA-0034's `where`, which says ops finances endorsements by hand.

# 2. The workflow

**Parties.**

- **The insurer** issues the endorsement.
- **The wholesaler** bills it to the agency.
- **The agency** tells XT IPF and, under §651.154(b), signs the MOA with the insured.
- **XT IPF** prices the increase, prepares the MOA, amends loan A in NLS and pays the billing party:
  - Tripp today;
  - in the design, the portal, NLS and MT.
- **The insured** chooses whether to finance, and signs.

**Scope.**

- **Starts:** an endorsement raises the premium of a policy financed under a live PFA, and the insured wants it financed.
- **Ends:** the MOA is signed; the eleven figures reached the insured before the first amended payment; loan A carries the increase in NLS; the billing party is paid the additional premium only; and the insured is emailed the new schedule the same day.
- **Settled by Tripp and taken as inputs** (not yet corpus records):
  - 2026-12-13: financing only (no pay-outright); the agency requests it self-serve in the portal; any amount, no minimum; the form is `Memorandum_of_Agreement_vF.docx`; no "add it to the next payment" without an MOA.
  - 2026-12-14: price first, then the MOA to the insured and the agency for signature; amend loan A in NLS rather than book loan B, if NLS holds up; additional premium only, named the amendment flow.
- **Left out:**
  - return premium on a live loan, its own workflow: TD-0021, LA-0035, BR-0062, `workflows/return-premium/` (all on `main`);
  - paying an increase outright: the pay-in-full rail, "Bridgeline Pay" on Grant's roadmap [E24];
  - cancellation return premium: `views/stage-cancellation.md`;
  - changes before signing, which are origination (BPF-5118578);
  - a new policy added mid-term, which v4 D3 makes a new PFA.

**Process flow.** The solid boxes are what happened in the one case. The dashed boxes are what the rules or the design require; none has happened on a real loan. The amendment box is dashed because no production loan has been amended, though it is tested. The warm box is UNKNOWN: whether the insured paid.

![The amendment flow: what happened (solid) and what is required (dashed)](flow.png){width=100%}

**What has happened.**

| Step | What happens | Who, in which tool | Manual or automated | Grade |
|----|----------------------------------------|--------------|----------|------------|
| 1 | The wholesaler sends the endorsement and its invoice to the agency, not to XT IPF. No insurer or wholesaler has ever told XT IPF of an additional premium. | Wholesaler, email | Manual | VERIFIED [E8, E15] |
| 2 | The agency emails Tripp and asks how to finance the increase; the portal has no path. | Agency, Outlook | Manual | VERIFIED [E8] |
| 3 | Tripp forwards it to Grant within minutes and asks the agency for the endorsement and invoice, which arrive the next day. | Tripp, Outlook | Manual | VERIFIED [E8, E9] |
| 4 | The agency asks to add it to the next monthly payment, as its other finance company does. Tripp agrees, checks with Grant and the contractor, and reverses within the hour: financing it would take a new signed document. | Tripp, Outlook | Manual | VERIFIED [E9] |
| 5 | The agency is asked to collect the increase through its other finance company's payment link. NLS, MT and the portal are untouched. | Agency and insured | Manual | REPORTED [E10, E11] |

Variation: when the request was to add a whole policy (Power Manufacturing), Tripp offered to prepare documents, the insured paid in full the same morning, and Tripp set up a call with the agency to design an amendment process. That call's outcome is UNKNOWN [E12, E13].

**What the rules and the design require, which no one has done yet.**

| Step | What must happen | Source | Grade |
|----|----------------------------------------------|----------------------|------------|
| 6 | The agency requests financing of the increase in the portal, on the signed loan, with the endorsement and its invoice. | Tripp's decision, 2026-12-13; nothing built [E18] | DESIGN |
| 7 | We price the increase: no more than the ceiling for the larger amount, over loan A's unbilled installments; finance charges run from the day we advance the additional premium (Q8). | TX-Q-0057, TX-Q-0056; Tripp, 2026-12-14 | REQUIRED |
| 8 | The MOA, with the eleven figures from that price, goes to the insured and the agency to sign. The insured chooses to finance (consolidation is at the insured's option). | TX-Q-0034, BR-0030, LA-0034; PFA clause 4 [E20]; Tripp, 2026-12-14 | REQUIRED |
| 9 | Once both have signed, and before NLS bills the first amended installment, the amendment block posts on loan A: TC 100 of X, TC 110 of C, and the installment raised by dP. | Tripp, 2026-12-14; tested [E36, E39] | DESIGN (VERIFIED in NLS test) |
| 10 | Pay the billing party the additional premium only, through the release gate. | v4 D8–D9; section 10 | DESIGN |
| 11 | Email the insured, copying the agency, the revised schedule the same day. | BR-0029, LA-0033 | REQUIRED |

Steps 9 and 10 can run in either order; which comes first decides the block's effective date (Q8, K15).

**What to do when it arrives.** The warm diamonds and leaves depend on open questions.

![Given an additional premium, what to do](tree.png){width=100%}

# 3. Objectives

In the servicing priority order:

1. **Legal compliance.** An increase is financed only with the insured's consent, by MOA with the eleven figures in writing before the first amended payment, at a rate within the ceiling for the larger amount. The insured is told the same day. *Success:* every financed increase has a dated proof that the disclosures preceded the first amended due date.
2. **Financial protection.** Pay the billing party the additional premium only. Keep the security interest. Keep an unpaid endorsement from becoming a cancellation that hits the collateral. Never post a block to NLS that cannot be taken back cleanly unless it is right. *Success:* payouts equal the endorsement premium, NLS holds exactly old + X + C, and the books tie.
3. **The agency.** One self-serve way to ask, and an answer the same day, with no chasing. *Success:* the agent starts it and sees the outcome.
4. **The insured.** One loan, one payment, and the new figures before the first new payment. *Success:* no surprise on the next statement.

# 4. The constraints the design rests on

**Law and rules**

**K1 (keystone). We provide the eleven figures to the insured in writing before the first amended payment.**\
*Source.* TX-Q-0034;[^q34] BR-0030; LA-0034 (`build: manual`, `proof: none`); TX-I-0006 (COUNSEL-TX-2026-08-04#1).\
*What it forces.* Dates run backwards from the first amended due date, which with the amendment block is loan A's first installment NLS has not billed. The statute's clock is the disclosure date: what we provide to the insured. The sign-by date for the MOA is our own choice (v4: F − 1 month − 7 business days). The block must post before NLS bills that installment, 10 days before it is due; posted later, the installment already billed keeps its old amount and the increase starts a month later [E36]. Pricing, signing and posting must all fit before the bill date. A late signature means re-pricing over one fewer installment and a new MOA (INFERRED).

**K2. An increase is financed only at the insured's option, by MOA, or by the insured's signature on the amendment.**\
*Source.* TX-P-0068 (§651.154(a)), TX-P-0070 (§25.49);[^p49] PFA clause 4, "If LENDER agrees" [E20].\
*What it forces.* No financing without the insured's consent, however small the amount. The law allows an MOA between the agent and the insured, or the insured's signature on the amendment; BR-0030 chose a signed MOA. The flow needs an explicit choice by the insured, and a path for "no".

**K3. The rate never exceeds the ceiling for the larger amount; finance charges on the increase start the day we advance it.**\
*Source.* TX-Q-0057 (§25.51),[^p51] TX-Q-0056 (§25.52).[^p52]\
*What it forces.* Pricing checks the ceiling on the consolidated amount. The finance charge on the increase starts at the advance, not at the endorsement's effective date. The block's C assumes a first period of one month to the first unbilled due date; an advance made earlier or later than that makes C slightly wrong for §25.52 (INFERRED). §25.52 says "advances additional premium to the insurance company", while the design pays the wholesaler or other billing party; whether that payment is the advance is Q8.

**K4. The insured is emailed every change to what they owe or when, the same day.**\
*Source.* TX-Q-0033 (§25.48);[^p48] BR-0029, LA-0033 (`build: partial`; nothing for a schedule change) [E22].\
*What it forces.* A new email, the first schedule-change notice in any repo.

**K5. Every form in use stays compliant after licensing, and the MOA follows §651.154.**\
*Source.* TX-P-0098 (§25.31(a)) and TX-P-0153 (the MOA's format);[^p31] TX-P-0099 (§25.31(b), the preprinted name, addresses and phone) applied to the filed forms; OQ-0021, answered 2026-12-13: the licence carries "Bridgeline Premium Finance" as the assumed name.\
*What it forces.* The vF's header still carries everything §25.31(b) asked of the filed form (section 10). §25.31(a) reads as self-certification after licensing ("each licensee shall insure"), so a rebranded form may not need refiling; that is our reading, not settled (Q5).

**K6. An insurer that knows of our PFA must tell us of any additional premium.**\
*Source.* TX-P-0137 (§25.8),[^p8] cited by no requirement.\
*What it forces.* Nothing yet. The duty never fires in practice: no insurer has ever told us [E15], and the NOPFA mailing that gives insurers notice has been off since 2026-11-11 (BRI-572). Notice will come from the agency (Tripp's decision).

**Systems**

**K7. NLS can amend a live loan in place, and nothing in the product does it yet.**\
*Source.* The amendment block, tested in NLS test on 2026-12-14 across six loan states and seven dating cases [E36, E39]. In the product, the portal creates loans, posts TC 500 and changes statuses; ipf-borrower posts payments, reversals and NSFs; `postDisbursements` (TC 506/508) has no caller. No product code advances principal or changes a schedule [E29].\
*What it forces.* A new NLS writer, in the portal beside loan creation (INFERRED). It inherits the guards of K16. v4's reason for loan B, "amending in place is unproven" (D1), no longer holds; v4's own test of a $0 booking followed by an advance [E30] tested a different thing (a new loan, not an amendment).

**K8. Split payouts take the increase with four changes, not seven.**\
*Source.* Code at ipf-portal 2d5f18b, ipf-borrower 5fac651, ipf-servicing 30f33c1, bridgeline-close e2fa2b8 [E31]; rev. 2's list of seven changes for loan B.\
*What it forces.* The increase is paid out under loan A's agreement, which already has a closed payout record. One live payout record per agreement means a second record, or a payout added to the first, for the same agreement: the one structural change left (section 10).

**K9. Agencies can't act on a signed loan.**\
*Source.* The signed-loan page has no "request a change" action. The payout panel takes only binders and invoices, behind `features.payout_uploads`, which is off by default. A client-level "endorsement" upload is extracted and then ignored [E18, E19].\
*What it forces.* The self-serve request is new UI, most naturally on the signed-loan page beside the payout panel (INFERRED).

**K10. The pricing engine can't price a policy already in force.**\
*Source.* BRI-431 (Backlog), re-scoped 2026-10-13 as needed only for the amendment flow; it needs Tripp's sign-off before engine code [E25].\
*What it forces.* The increase's rate and any down payment rest on in-force pricing (earned share, remaining term). With the block, pricing is a short calculation over loan A's unbilled installments (section 5); whether that needs the engine is for the spec (INFERRED).

**Counterparties**

**K11. Wholesalers send endorsements and invoices to the agency.**\
*Source.* QuoteWell, by mail, 2026-12-07; the Academia endorsement came from the agency [E8, E15].\
*What it forces.* The agency is the only practical trigger, which matches Tripp's decision.

**K12. Agencies from other finance companies expect "add it to the next payment", and see additional premium as something to collect outright.**\
*Source.* The Academia agency, 2026-10-27 [E9]; agency calls 2026-09-11 and 2026-11-11 (audits, late fees and endorsements as one-time payments) [E17]; QuoteWell, 2026-10-09 (financing audit premium as a market gap) [E16].\
*What it forces.* The request screen has to explain the MOA. Many agencies will choose pay-outright once it exists.

**People and time**

**K13. One person handles every case, and the work is queued.**\
*Source.* Every case went to Tripp, by email [E8–E13]. Grant's 2026-12-01 instruction puts amendments after split payouts v2 [E24]. Tripp told the contractor on 2026-11-29 that he would refresh v4 [E23].\
*What it forces.* The spec refresh is the next step, and it is not started.

**K14. The agent can sign a PFA for the insured only above $1,000 of premium.**\
*Source.* §651.151(b),[^p151] `agent-signing.ts:23-27` [E32].\
*What it forces.* Nothing now. Rev. 2 noted that a loan B signed through the ordinary PFA path would need the insured's own signature for most endorsements. With no new PFA, only the MOA is signed, by the agent and the insured, as §651.154(b) has it (INFERRED).

**K15. NLS cannot post a date after today, so every block posts on or after its effective date.**\
*Source.* NLS refuses any effective date after today and before origination [E38]. Production loans are processed nightly. Tripp, 2026-12-14: be aware of how NLS handles transactions posted on different dates.\
*What it forces.* The block's effective date is a choice the spec must make: the day we pay the billing party, the day the MOA is signed, or the day it posts. Whatever is chosen, NLS may have billed the next installment, applied a payment or assessed a late fee in between. In NLS test none of these broke the block: posted up to 14 days after its effective date, across a bill already issued and a payment already applied, it gave the same result as on the day. But NLS never re-issues a bill already out, so k, dP and C must be computed from NLS's schedule on the posting day, not the effective date. [E39]

**K16. NLS checks almost nothing on the block and cannot undo it.**\
*Source.* NLS accepts the same block twice, an installment of 0 or of "abc", and a principal advance of 0. It refuses negative amounts, misspelled fields, unknown loans and the dates above. A refused block posts nothing. There is no reversal of TC 100 or TC 110 [E37, E38].\
*What it forces.* The code is the only check. Before posting it must compute k from NLS's own schedule on the day, check X, C and dP to the cent, refuse zero or malformed amounts, and search the loan's transactions for the block's references; it must not retry a commit without that search. A wrong posting would need Nortridge's help to clear.

# 5. Amending loan A in NLS (tested)

Tripp asked whether loan A's schedule can be amended in NLS directly. It was tested in NLS test on 2026-12-14 in two passes:

- first, by hand, on loans built for each question (tags `AMTEST-20261214-*`) [E36, E37];
- then by the new `nls-pressure-test` skill. It builds identical twin loans in each loan state, posts the block to one twin, and checks the treated loan against the untouched twin field by field: every balance, schedule line, GL entry and payment-history row. Then it attacks the block [E38, E39].

**The block.** With X the increase and k the installments NLS has not yet billed:

- dP = PMT(APR ÷ 12, k, X), rounded to the cent;
- C = k × dP − X.

| XML element (one block, `CommitBlock="1"`) | Amount | NLS code |
|------------------------------|----------------|----------|
| `ADVANCEPRINCIPAL` | X | TC 100 |
| `TRANSACTIONCODE TransactionCode="110"` | C | TC 110 |
| `LOAN UpdateFlag="1" PaymentAmount` | old installment + dP | none (sets the unbilled installments) |

Both transactions carry the same effective date and a `PaymentMethodReference` the code can search for later.

**Worked example (the test loan).** $10,000 financed at 9.99% over 10 installments of $1,046.36, with $463.60 of precomputed finance charge. One installment paid, so k = 9. The increase is X = $1,500. Then:

- dP = $173.68;
- C = $63.12;
- the new installment is $1,220.04.

NLS then shows:

- principal up $1,500;
- the finance charge total up to $526.72;
- nine installments of $1,220.04 collecting $10,980.36, which is exactly the old $9,417.24 + X + C;
- the same due dates and maturity;
- no new payment-history rows;
- TC 100 booked to GL 1200/1022 and TC 110 to 1250/2120 [E36].

**What each piece does, and what fails without it** [E36]:

| Tried | What NLS did | Verdict |
|------------------------------|------------------------------------------------------|-----------|
| TC 100 + TC 110 + new installment | Exactly old + X + C over the unbilled installments; finance charge re-spread by the Rule of 78s | Works |
| TC 100 + TC 310 + new installment | Unearned balance up, but the finance charge total not: the schedule falls short by exactly C, and TC 310 posts no GL entry | Fails |
| TC 100 alone, or without the new installment | The installment stays; the whole increase lands on the final payment as a balloon ($2,546.36) | Fails |
| On a loan whose next installment is already billed | The billed installment keeps the old amount; the rest carry the increase, the last absorbing the difference | Works, with a rule |
| With one installment left | That installment becomes old + X + C | Works |
| Two amendments on one loan | They stack exactly | Works |

**What NLS does not check, or cannot undo** [E37, E38]:

- **Validation.** NLS refuses negative amounts, misspelled fields, unknown loans, and dates after today or before origination. A refused block posts nothing. It accepts the same block twice (it posts twice), an installment of 0 or "abc" (stored as 0.00), and an advance of 0.
- **Loan numbers.** NLS cuts a loan number to 25 characters without a word. Production numbers are 11, so this only bit the test harness, but it is the kind of silent behaviour the skill exists to find.
- **Undo.** NLS has no reversal for TC 100 or TC 110; TC 101 and 111 cannot be posted. The best correction found is TC 220 of X, TC 308 of C, and the old installment. It restores principal, the unearned balance, the payoff and what the schedule collects. But the finance charge total stays raised, so interest earns in a different pattern, and the TC 220 shows in payment history as a payment. Two other combinations (220 + 222, 220 + 504) leave the schedule wrong.

**Dates** [E39]. NLS cannot post a date after today, so production posts a block on or after its effective date. Tripp asked how NLS handles transactions posted on different dates. The skill runs the same block with its effective date behind the posting date:

| Case | Effective | Posted | What NLS did | Result |
|--------------------|----------|----------|----------------------------------------------|----------|
| One day back (current, billed and delinquent loans) | 12-13 | 12-14 | The same as effective today | Pass |
| Back across a bill already issued (bill out 12-10, due 12-20) | 12-08 | 12-14 | The issued bill stays at $1,046.36; the 9 installments unbilled on 12-14 rise to $1,220.04 | Pass |
| Back across a payment already applied (paid 12-01) | 11-30 | 12-14 | The payment stays applied as on the twin; the loan is the twin plus X and C | Pass |
| Back across an early payment (paid 12-14) | 12-13 | 12-14 | The same, over the 8 installments still unbilled | Pass |
| A payment dated before the block, posted after it | 12-13 | 12-14 | The billed installment is paid at the old amount, as on the twin | Pass |

What this means for the spec: compute k, dP and C from NLS's schedule on the day the block posts, whatever its effective date. The effective date still sets the date of the two transactions, and so the accounting month they fall in: a back date into a month already closed is a question for the close (Q10), not for NLS.

**The full matrix** [E39]. Thirteen scenarios, each against an untouched twin: the six loan states (current; next bill already issued; two installments past due with a late fee; one installment left; paid ahead; booked with nothing yet due) and seven dating cases. All 266 gating checks passed, so the verdict is PASS pending watch (run AME12141721, 2026-12-14). In every scenario the past-due balance, late charges, suspense, rate, payments made and maturity matched the twin. The new installment was $1,220.04 with 9 unbilled installments, $1,240.95 with 8 (past due or paid ahead), $1,203.31 with 10 (nothing yet due), and $6,575.01 with one left. A first run (AME12141634) failed only on test-harness faults, which were fixed before the final run.

**Guards the code must enforce, because NLS does not** (from the runs):

- Read loan A's schedule in NLS on the posting day; count k as the installments NLS has not billed; refuse to post if k, dP or C differs from the figures on the signed MOA (re-price and re-sign instead).
- Check X, C and the new installment to the cent before posting; refuse zero, negative or malformed amounts. NLS accepted an advance of 0 and an installment of 0 or "abc".
- Search the loan's transactions for the block's references before posting, and before any retry. NLS posted the same block twice.
- Post TC 100 and TC 110 in one block, with the same effective date, never after today. Use TC 110 for the finance charge, never TC 310.
- Retry a refused commit (an SQL deadlock posts nothing) only after that reference search.

**What is still not proven.**

- No production loan has received the block. The skill's last step is a by-hand first posting, with NLS production read before and after.
- NLS bills about 10 days ahead, and no test can move the clock forward. The first amended bill on each test loan can only be checked on its date: the watch list, from 2026-12-22 [E39].
- The payoff after an amendment leaves a little principal open, but so does the untouched twin. That is NLS behaviour (TD-0032), not the block [E36].

# 6. Cases traced

## Academia Del Valle, BPF-8996381: the one true case, not financed

The agency is IPG, the wholesaler QuoteWell, and the agency's usual finance company Ascend. The case shows the reflex: the increase was pushed off platform within a day.

| Date | Source | Event | Grade |
|---------|----------|--------------------------------------------------|-------------|
| 10-16 to 10-19 | Supabase | PFA sent; the insured signs; executed. Priced $14,899.62, financed $12,664.68 | VERIFIED [E10] |
| 10-22 | Mail, MT | Thread opens on a binder effective-date mismatch; the loan is paid out by hand in MT ($13,198.37 + $1,701.25 = priced) | VERIFIED [E8, E10] |
| 10-26 | Mail | The agency says an additional-insured endorsement will raise the premium and asks how to set it up; Tripp forwards to Grant two minutes later and says there is no self-serve option | VERIFIED [E8] |
| 10-26 | Granola | Aspen weekly sync: Tripp mentions the endorsement in passing; no decision | REPORTED [E8] |
| 10-27 | Mail | The agency sends the endorsement and invoice, then asks to add it to the next monthly payment | VERIFIED [E9] |
| 10-27 | Mail | Tripp agrees, asks Grant and the contractor whether a one-time NLS charge is allowed, withdraws the question, and asks the agency to collect $78.67 ($75 plus $3.67 surplus-lines tax) through Ascend | VERIFIED [E9] |
| 10-20 to 12-14 | Supabase | NLS note, installment ($1,212.66) and maturity unchanged; nothing uploaded after 10-22; no activity after the NOPFA | VERIFIED [E10] |
| after 10-27 | Mail | No reply from the agency; whether the insured paid is UNKNOWN | UNKNOWN [E11] |

About 23 hours from notice to resolution (INFERRED from the message times). The case left the documented path entirely: LA-0034 assumes ops finances an endorsement by hand, and here it was declined.

## Power Manufacturing, BPF-8793232: add a policy to a live PFA

The agency is Securance. The case shows the same reflex, and the only attempt to design a process with an agency.

| Date | Source | Event | Grade |
|---------|----------|--------------------------------------------------|-------------|
| 05-15 | Mail | The agency asks to add a general liability policy to the existing agreement | VERIFIED [E12] |
| 05-15 | Mail | Tripp offers to prepare the documents; about 3.5 hours later the insured pays in full | VERIFIED [E12] |
| 05-15 | Mail | Tripp asks the agency for a call to design an amendment process; it is set for 05-18 | VERIFIED [E13] |
| 05-18 | none | What the call decided is UNKNOWN: no note, mail or Granola record | UNKNOWN [E13] |

## Hawthorne Property Services, BPF-5118578: an endorsement caught before signing

Rev. 1 put this loan under Power Manufacturing; it is Hawthorne. It shows the only way an endorsement has been financed: priced in at origination.

| Date | Source | Event | Grade |
|---------|----------|--------------------------------------------------|-------------|
| 11-18 | Supabase | A binder (typed binder, not endorsement) carrying a $150 endorsement premium is uploaded; repriced 14 minutes later; PFA sent 3 minutes after that | VERIFIED [E14] |
| 11-21 | Supabase | The insured signs; countersigned and executed 11-23 | VERIFIED [E14] |
| 11-30 | MT | Paid by hand: $3,608.12 + $686.88 = $4,295.00, the priced premium | VERIFIED [E14] |

## Return premium cases, for reference

Return premium is now its own workflow (`workflows/return-premium/`). Two cases from rev. 2 stay in the ledger because they show the same reflexes in the other direction: Blue Prairie, BPF-2090044, where about $31 of overfunding came back from the agency [E26, E27], and Mac And Tac, BPF-7410346, a cancellation whose return premium comes to us from QuoteWell [E28].

# 7. Volumes and timings

| Measure | Value | Period | Source | Grade |
|----------------------|--------------------|--------------|--------------|------------|
| Loans originated | 53 (45 executed live agreements; 40 performing) | 2026-03-09 to 2026-12-14 | Supabase | VERIFIED [E1] |
| Endorsements financed onto a live loan | 0 | all history | NLS snapshots, agreements, payouts, MT | VERIFIED [E1–E5] |
| Additional premium after signing, raised with us | 1 (BPF-8996381) | 2026-10 | Mail, Supabase | VERIFIED [E8–E10] |
| Add-a-policy requests on a live PFA | 1 (BPF-8793232) | 2026-05 | Mail | VERIFIED [E12] |
| Additional premium folded in before signing | 1 (BPF-5118578) | 2026-11 | Supabase | VERIFIED [E14] |
| Documents typed "endorsement" | 0 | all history | `documents` | VERIFIED [E6] |
| Executed loans with a policy flagged auditable | 25 | all history | `extractions` | VERIFIED [E7] |
| Notice to resolution, true case | about 23 hours | 10-26 to 10-27 | Mail | INFERRED [E8, E9] |
| Rate of post-signing additional premium raised with us | about 1 in 53 loans | 2026-03 to 2026-12 | 1 case / 53 loans | INFERRED |

The payout counts reconcile as follows: 45 executed live agreements; 42 have a payout record, all matching the priced premium; 37 of those loans were paid through MT, all matching; 8 executed loans show no completed MT credit (paid outside MT or not yet, cause UNKNOWN) [E1, E3, E4].

The rate is a floor. An endorsement the insured paid the insurer directly, without telling the agency or us, leaves no trace anywhere we can see. The 25 executed loans with an auditable policy are where audit additional premium could arise. Nothing acts on that flag after origination [E7].

# 8. Variations and edge cases

| Variation | Seen (count) | How it was handled | Grade |
|--------------------|----------|----------------------------------------|------------|
| Small increase ($78.67) | 1 | Declined; collected outside the loan | VERIFIED [E9] |
| A whole new policy, not an endorsement | 1 | Paid in full; v4 D3 makes it a new PFA | VERIFIED [E12] |
| Endorsement before signing | 1 | Priced into the original PFA | VERIFIED [E14] |
| "Add it to the next payment" | 1 request | Refused for lack of an MOA; lawful only through an MOA with a one-installment schedule (Tripp, 2026-12-13). The block cannot do it: NLS sets every unbilled installment at once (Q1) | VERIFIED [E9, E36] |
| Audit additional premium | 0 cases; asked about on 3 calls | Agencies want it collected outright; QuoteWell calls financing it a market gap | REPORTED [E16, E17] |
| Increase on a delinquent loan, or one in NOITC | 0 | v4 D22 refuses | DESIGN |
| Increase billed by a different billing company on a split loan | 0 | Its own invoice; invoice numbers unique per billing company across loans (section 10) | INFERRED [E31] |
| The insured declines, or never signs | 0 | The insurer bills the insured; nothing is booked, so nothing needs undoing in NLS | INFERRED |
| Increase when one installment is left | 0 (tested) | The block puts the whole increase on the last installment: old + X + C | VERIFIED in NLS test [E36] |
| Increase after the next installment was billed | 0 (tested) | The billed installment keeps its old amount; the increase spreads over the rest | VERIFIED in NLS test [E36] |
| Two increases on one loan | 0 (tested) | Two blocks stack exactly | VERIFIED in NLS test [E36] |

# 9. Pain points

- **We find out by accident.** Notice depends on the agency emailing Tripp. Wholesalers send endorsements to the agency, and no insurer has ever notified us. Reconciliation's ±5% / ±$500 tolerance verifies a small increase silently and writes no premium [E15, E21]. *Frequency:* every case.
- **No way to say yes.** With no MOA process, no NLS writer and no portal path, the only quick answer is "pay it elsewhere". In the one case that sent the money through a competitor's payment link [E9].
- **One person.** Tripp handled every case, with no SOP, tracker or shared inbox [E8–E13].
- **Agency expectation.** "Add it to the next payment" is what agencies know from other finance companies; Texas allows it only through the MOA [E9].
- **The design is stale and queued.** v4 predates split payouts, is "Done" in Linear only because a docs PR closed it, and sits behind split payouts v2 [E23, E24].

# 10. What exists today

**Automated.** Nothing.

**Built, related.**

- PFA clause 4 provides for amendment by MOA "if LENDER agrees" (`ipfa-pdf/templates/pfa-2026-08-03.ts:126-129`) [E20].
- `documents.type = 'endorsement'` is allowed. Extraction keeps the type but reads endorsements only for MEP, and intake prices an endorsement as a fresh line [E19].
- Post-signing reconciliation runs, with its tolerance [E21].
- `is_auditable` is set at origination [E7].

**Built but would refuse it.**

- One live payout record per agreement.
- `TOTAL_HIGHER` on the Payouts card.
- `postDisbursements`, which has no caller [E29, E31].

**Not built.**

- LA-0034 (MOA financing) and the schedule-change part of LA-0033.
- TD-0020 (the endorsement flow) and TD-0029 (bring the MOA into the corpus).

**Plans and specs.**

- **v4 itself:** `ipf-portal/docs/plans/2026-10-26-additional-premium-endorsements.md`, draft dated 2026-10-28 and last touched 2026-12-06. It was merged as docs only in PR #508 on 2026-11-29, which closed BRI-626 two seconds later. None of its schema, flag or functions exist [E23, E31].
- **Superseded:** Dropbox `Operations/Code/Additional_Premium_Spec.md` (2026-06-08). It names a separate "Return Premium Amendment Spec", which is not in Dropbox [E33].
- **Backlog:**
  - BRI-221, closed as a duplicate;
  - BRI-159, endorsement extraction, empty;
  - BRI-431, in-force pricing, needing Tripp's sign-off [E25].
- **Open PR #606** (2026-12-14) would move the money release rule into the database. If it merges, v4's loan A check and payout deadline become requirement rows [E31].
- **Linear holds no November spec.** BRI-221 "Create PFA amendment flow" (Tripp, 2026-06-08) carries the June spec and the vF; Grant closed it as a duplicate on 2026-11-24. BRI-626 (Grant, 2026-11-24) points to v4 and closed when PR #508 merged. No Linear document matches [E40].

**Rev. 2's seven loan B changes, against the amendment block** [E31]. Amending loan A removes loan B's application, agreement, login, down payment rail, autopay subscription and loan number. Four changes survive, because the increase is still a new payout on an agreement already paid out:

1. **The payout confirmation and commission: survives, changed.** The increase's commission and payout split need a confirmation under `enforce`, which the portal records only at `field_confirmation`. Loan A is long past that stage. The request screen has to collect and record it (INFERRED). Production's `PAYOUT_CONFIRMATION_MODE` is UNKNOWN.
2. **The money checks: survive.** They belong in ipf-borrower's release gate, or in #606's requirement rows. The draw happens at down-payment submission today, before the countersignature, so the check that keeps warehouse money away from a delinquent loan must run before the draw. With no down payment on the increase there is no submission to trigger it; the spec has to say what triggers the draw (Q2).
3. **Invoice numbers: survive.** They are unique per billing company across all loans, and a re-billed whole policy fails `TOTAL_HIGHER`. The second payout on loan A needs its own invoice rows and a rule for that check.
4. **The effective date: survives, sharpened.** bridgeline-close amortizes the agency spread from the earliest policy effective date to the final payment, and the agency comp offset reads the first due date (`offset.ts:190-204`). Both need the increase's own date, and its spread from the block's date to loan A's maturity (Q10).

Gone with loan B: loan B's own extraction (BP009), the loan number shown in the payout request and ACH addenda, the missing expired state (nothing is booked until both sign), and the separate down payment that landed on the wrong loan. v4's stale citations (migration 0254, now 0327 at the earliest) still need refreshing when v4 is rewritten.

**The form, checked against §651.154(b) and §25.31(b).** The vF in Dropbox (`Operations/Business Operations Forms/Memorandum of Agreement_vF.docx`, saved 2026-07-30) is the form attached to this request (same sha256). Its wording matches the form filed with the licence application (`Memorandum of Agreement_XT IPF.pdf`, dated 2025-08-29). Only the letterhead, the name given the authority and the schedule's position differ [E33, E34, E35].

| §651.154(b) item | On the vF | Finding |
|------------------------|----------------------|----------------------------------------|
| (1) Amount of the premium increase | A | Present |
| (2) Down payment on the increase | B | Present |
| (3) Principal amount of the increase | C = A − B | Present |
| (4) Finance charge on the increase | D | Present; can be zero |
| (5) Total additional balance due | "Additional balance due" | Present, but with no formula (items 3 and 4 show theirs); C + D is implied, not stated (Q5) |
| (6) Outstanding balance under the original agreement | "Outstanding balance" | Present. Which figure (payoff, or remaining scheduled payments) is a spec choice on a precomputed loan (INFERRED) |
| (7) Balance under the consolidated agreement | "Consolidated agreement balance" | Present |
| (8) APR on the additional balance | "APR on increase" | Present |
| (9) Revised schedule of payments | Number, one "amount of each payment", day and first date | Present for equal payments. The statute asks only for "the revised schedule"; unequal amounts arise if an installment was already billed (the block leaves it at the old amount), if one installment is left, or if the last payment differs by cents [E36], and the block has no room for them (INFERRED) |
| (10) Late charge | By reference to the PFA, in 8 pt | Counsel found the form good (COUNSEL-TX-2026-08-04#1); the by-reference gap was noted afterwards in the corpus (TX-I-0006, 2026-12-10) |
| (11) Unearned finance charge method | By reference, same note | Same |

- **Signers.** The insured and the agent sign, as §651.154(b) has it.
- **§25.31.**[^p31] The filed forms had to carry the company's name, physical and mailing addresses and phone (§25.31(b)); the vF's page header still carries the company's name, physical address, mailing address and phone: "Bridgeline Premium Finance", 10000 Memorial Dr Ste 740 Houston, PO Box 55306, 346-214-1426. The address matches the PFA renderer. The licence carries the Bridgeline name (OQ-0021), so rev. 1's question about adding "XT IPF, LLC" falls away. After licensing the rule is §25.31(a), keeping every form compliant (TX-P-0098), and the MOA's own format rule is §651.154 (TX-P-0153). The filed version names XT IPF, LLC and leaves phone and email blank [E34].
- **Missing from the corpus.** FORM-TX-MOA is still `not_checked` and the form is not in `forms/files/` (TD-0029). The table above is the check TD-0029 asks for.

**Skills.** None covers endorsements:

- `manual-disbursement` and `payout-statements` are the nearest runbooks for paying the increase by hand;
- `nls-test` documents `ADVANCEPRINCIPAL` (test only);
- `nls-pressure-test` (new, ipf-portal, this pass) runs any proposed NLS change against twin loans in every loan state and dating case, and is how the block was proven [E39].

# 11. Contradictions

**LA-0034 against practice.**

- *The corpus:* "manual: ops by hand".
- *Practice:* no one has financed an endorsement by hand; the one case was declined [E9].
- *What happens:* "manual" means "not done".

**BRI-626 against the code.**

- *Linear:* Done, 2026-11-29.
- *The code:* nothing built. A docs-only PR closed it; Grant and the contractor noticed and left it [E23].
- *What happens:* not built. Tripp's recollection of a November spec is not borne out in Linear: the last amendment spec there is June's, on BRI-221 [E40].

**v4 D1 against NLS test, on editing loan A.**

- *v4:* loan A is never edited; amending in place is unproven in NLS [E29].
- *NLS test, 2026-12-14:* the amendment block amends loan A in place in every state tested, with GL entries and the schedule collecting exactly old + X + C [E36, E39].
- *The resolution:* Tripp's 2026-12-14 direction (amend in place if NLS holds up) supersedes v4 D1 and his 2026-12-13 choice of loan B. Proven in test only; the first production posting is by hand.

**v4's NLS test against this one.**

- *v4 §11:* a $0 booking followed by `ADVANCEPRINCIPAL` gave no precomputed interest and sent the down payment to suspense [E30].
- *This pass:* an advance on its own also adds no finance charge, and puts the whole increase on the final payment [E36]. The finance charge has to be posted as TC 110; TC 310 (unearned add-on addition) looks right but is never collected and posts no GL entry.
- *The resolution:* consistent. v4 tested the wrong combination and drew the right conclusion from it.

**Loan B against "consolidation" (rev. 2's Q9).**

- *The statute and the form:* §651.154(a) is consolidation "with the previous contract"; the vF amends "the Premium Finance Agreement to include and incorporate" the increase, under one account number [E35].
- *v4:* loan B was its own application, agreement and NLS loan.
- *The resolution:* with the block there is one contract, one loan and one schedule. The question for counsel falls away.

**Agencies' expectation against Texas law and NLS.**

- *Agencies:* add the increase to the next installment [E9].
- *TX-Q-0034:* only through an MOA with the eleven figures.
- *NLS:* the installment change applies to every unbilled installment at once; NLS has no way to raise one installment alone [E36].
- *The resolution:* open (Q1). Lawful through an MOA with a one-installment schedule, which the vF cannot print as written and NLS cannot book with the block.

**§25.8 against how notice flows.**

- *The law:* insurers tell us.
- *Practice:* the wholesaler tells the agency, and the agency may tell Tripp [E15].
- *What happens:* agency notice, now the designed trigger.

**PFA clause 4 against §651.154(b), on who makes the MOA.**

- *Clause 4:* the lender amends the agreement by a written MOA [E20].
- *The statute and the form:* the agent and the insured sign it.
- *The resolution:* consistent: we prepare it, they sign it. Worth one line in the spec.

# 12. Open questions for the spec

**Q1. Spread the increase over the unbilled installments, or put it on the next one?**\
*Why it matters.* The block spreads it: NLS raises every unbilled installment together [E36]. The only NLS-native alternative tested puts the increase on the *last* installment (an advance without the installment change), which agencies do not ask for. "Next payment" would need a way to raise one installment that has not been found in NLS, plus a schedule line on the form (K1, section 10).\
*Who answers.* Tripp. Recommendation: spread, the only option tested end to end.

**Q2. Is there a down payment on the increase, and what starts the warehouse draw?**\
*Why it matters.* v4 took a down payment on loan B. With the block there is no rail for one: a payment under loan A's login lands as an ordinary payment on loan A. Without a down payment, nothing like today's down-payment submission triggers the draw, so the spec must name the trigger (section 10, change 2).\
*Who answers.* Tripp.

**Q3. What does the agency's request collect, and who checks it?**\
*Why it matters.* The endorsement and invoice, the policy it amends, the billing company, the commission rate and payout confirmation (section 10, change 1), and the insured's choice. Either the endorsement is extracted (BRI-159), or the figures are typed in and checked.\
*Who answers.* Tripp; Adam on build.

**Q4. Which loans may take an increase?**\
*Why it matters.* v4 D22 refuses a delinquent loan or one in NOITC. The block was tested on a delinquent loan in NLS test and behaved correctly (past due and late fee unchanged, the increase on the 8 unbilled installments), so the limit is a policy choice, not an NLS one. A loan inside its billing window (the next installment billed) can take it, but the billed installment stays at the old amount [E36].\
*Who answers.* Tripp.

**Q5. MOA touch-ups.**\
*Why it matters.* Five items:

- a schedule table or a final-payment line (item 9), now also for a billed installment left at the old amount;
- which figure "outstanding balance" means (item 6);
- 10-point type for the note carrying items 10 and 11 (TD-0027 is moving PFA figures to 10 pt);
- a stated formula for "additional balance due" (item 5);
- whether a rebranded form needs refiling with TDI (our reading of §25.31(a) is no).

*Who answers.* Tripp; counsel on the form.

**Q6. Who tells the insurer of the larger financed amount?**\
*Why it matters.* v4 D16 is a manual task within 30 days. The NOPFA mailing is off.\
*Who answers.* Tripp, ops.

**Q7. What if the insured declines, or signs late?**\
*Why it matters.* The insurer then bills the insured, and an unpaid endorsement can lead it to cancel (REPORTED, QuoteWell 2026-10-09 [E16]). Nothing is booked until both sign, so a decline needs no NLS action. A signature after the first unbilled installment is billed means fewer installments, a new price and a new MOA (K1).\
*Who answers.* Tripp.

**Q8. Which effective date does the block take?**\
*Why it matters.* §25.52 starts the finance charge on the day we advance the additional premium; whether paying the wholesaler is that advance is unsettled. NLS cannot post ahead (K15), so the block posts on or after its date, and in NLS test a gap of up to 14 days, across a bill or a payment, did not change the result; only the posting day decides which installments change [E39]. C is computed for a one-month first period; an advance at another point in the cycle shifts the true charge by days (K3).\
*Who answers.* Tripp; counsel if the advance question is unclear.

**Q9. The payoff and refund figures after an amendment.**\
*Why it matters.* After TC 110, NLS re-spreads the whole finance charge (old plus C) by the Rule of 78s over the full term [E36]. That changes how much is earned at each date, and so the unearned refund on an early payoff or cancellation. NLS's quoted payoff already leaves a little principal open on an untouched loan (TD-0032), and does the same after an amendment [E36, E39]. Whether NLS's re-spread matches the refund the statute requires on a consolidated contract has not been checked (INFERRED).\
*Who answers.* Tripp, with the payoff and refund workstream.

**Q10. How the close and agency comp see the increase.**\
*Why it matters.* The block posts TC 100 to 1200/1022 and TC 110 to 1250/2120 in NLS [E36]. bridgeline-close books from the feeds, not from NLS's GL, and has no rule for a second advance on a live loan. The agency's spread on the increase needs its own start date (section 10, change 4).\
*Who answers.* Tripp (close); Grant (agency comp).

**Q11. A wrong posting.**\
*Why it matters.* No clean undo exists [E37]. The spec needs the guards of K16, a by-hand first production posting, and a named route to Nortridge for a correction.\
*Who answers.* Tripp, ops.

**Needs action now.**

1. **Academia, BPF-8996381.** Confirm with IPG that the insured paid the $78.67 endorsement through Ascend. If it is unpaid, the insurer can cancel for non-payment, which reaches our collateral [E11, E16]. Who: Tripp.
2. **The corpus.** LA-0034's `where` says ops finances endorsements by hand; no one has. Record Tripp's 2026-12-13 and 2026-12-14 decisions (self-serve request, any amount, the form, price-then-MOA, amend loan A in place, additional premium only) as corpus decisions, and bring the vF into `forms/files/` (TD-0029). These are Tripp's call; this map changes no record.
3. **Watch NLS test.** The forward bill on each amended test loan can only be checked on its date (K15). Run `watch.py` on the matrix's watch list after 2026-12-22; the verdict stays "PASS pending watch" until then [E39].
4. **Outside this workflow:** BPF-8996381's payout record still reads `credit_sent` and BPF-5118578's reads `failed`, although both loans were paid by hand in MT [E10, E14].

# 13. Conclusion

Financing an endorsement onto a live loan has never happened at XT IPF. The one true case was declined within a day and pushed to another finance company's payment link, because there was no MOA process, no way to book an increase and no portal path.

The rules are clear and decided (BR-0030, BR-0029). The design is now simpler than v4's. NLS can amend loan A in place with one block, tested in every loan state that matters, and that removes loan B, its second login, its down payment rail and the consolidation question for counsel. What remains is the payout of the increase on an agreement already paid out, and four questions NLS raises: the effective date against nightly processing, no clean undo, no validation, and the payoff and refund after the finance charge is re-spread.

The keystone is still the disclosure deadline, now tied to NLS's billing: price, sign and post before loan A's next bill goes out.

The audit stage is not warranted: there are three cases and no money to reconcile. The next stage is `spec-workflow`.

# Appendix A — Evidence ledger (post-verification)

| # | Fact | Source | Locator | Grade |
|------|----------------------------------------|----------|---------------------|-----------|
| E1 | 53 loans originated 2026-03-09 to 2026-12-14; 45 executed live agreements; 40 performing; 3,752 NLS snapshots on 53 loans, 2026-04-22 to 2026-12-14 | Supabase | `agreements`, `nls_loan_sync`, `nls_loan_history`; queried 2026-12-14 | VERIFIED |
| E2 | No NLS note, maturity or billed installment rose after origination. The one principal rise (BPF-4232738, 12-09) is an R29 return; re-payment submitted 12-11 and posted to NLS, not yet settled in MT | Supabase, MT | `nls_loan_history` lag query; `payments`; MT order, 2026-12-14 | VERIFIED |
| E3 | 0 applications with more than one signed or executed agreement; 0 agreements with more than one payout record; gross premium equals priced premium on 42/42 records | Supabase | `agreements`, `disbursement_outbox`, `pricing_proposals`; 2026-12-14 | VERIFIED |
| E4 | MT: 274 orders, 2026-03-19 to 2026-12-14; on 37 loans the completed credits equal the priced premium, one payout date each; no second payout | MT | `payment_orders`, `mt_client.py`, 2026-12-14 | VERIFIED |
| E5 | No MOA sent, signed or filed: none in mail beyond counsel, none in 301 loan files, no email template or log row | Mail, Dropbox, Supabase | Mail sweep 2026-03-01 to 12-14; Dropbox `Loans/` listing; `application_emails`, `communication_outbox`, `activities` | VERIFIED |
| E6 | `documents.type` allows "endorsement"; 0 rows carry it | Supabase, code | `documents`; ipf-portal `0001_core_schema.sql:111` | VERIFIED |
| E7 | 72 extractions on 66 applications are auditable, 25 on applications with an executed live agreement; nothing acts on the flag after origination | Supabase, code | `extractions`; `per-policy-uep.ts:82-84` | VERIFIED |
| E8 | Academia: thread opens 10-22; on 10-26 the agency raises an additional-insured endorsement; Tripp forwards to Grant within 2 minutes; no self-serve option. Passing mention at the Aspen sync the same day | Mail, Granola | tripp@bridgelinepf.com, 10-22 to 10-26, ipg.team; Granola 2026-10-26 | VERIFIED (mail), REPORTED (meeting) |
| E9 | Academia, 10-27: endorsement and invoice arrive; the agency asks for the next payment; Tripp agrees, checks internally, reverses, asks for $78.67 via Ascend | Mail | tripp@bridgelinepf.com, 2026-10-27, ipg.team | VERIFIED |
| E10 | BPF-8996381 executed 10-19; paid by hand in MT 10-22 (net plus commission = priced); NLS unchanged to 12-14; payout record still `credit_sent` | Supabase, MT | `agreements`, `nls_loan_history`, `disbursement_outbox`; MT orders | VERIFIED |
| E11 | Whether the Academia insured paid the $78.67 is unknown; no reply after 10-27 | Mail | as E9 | UNKNOWN |
| E12 | Power Manufacturing is BPF-8793232; on 05-15 the agency asked to add a GL policy; the insured paid in full about 3.5 hours later (verifier: subject lines name the loan) | Mail | tripp@, 2026-05-15, Securance | VERIFIED |
| E13 | Tripp asked Securance for a call to design an amendment process; set for 05-18; outcome unrecorded | Mail | tripp@, 2026-05-15, Securance | VERIFIED (set up), UNKNOWN (outcome) |
| E14 | BPF-5118578 is Hawthorne Property Services; $150 endorsement on a binder uploaded 11-18, priced in; insured signed 11-21, executed 11-23; paid by hand 11-30, $4,295.00; payout record `failed` | Supabase, MT, Mail | `documents`, `extractions`, `agreements`, MT | VERIFIED |
| E15 | No insurer or wholesaler has told XT IPF of an additional premium; QuoteWell routes endorsements and invoices to the agency (12-07) | Mail | All mailboxes; QuoteWell, 2026-12-07 | VERIFIED (absence by sweep) |
| E16 | QuoteWell: financing audit premium is a market gap; an unpaid audit usually leads the carrier to cancel | Granola | 2026-10-09, QuoteWell with Grant | REPORTED |
| E17 | Agencies asked for one-time payments for audits, late fees, endorsements (09-11, 11-11); Tripp named money-transmission licensing as the blocker | Granola | 2026-09-11; 2026-11-11 IPG | REPORTED |
| E18 | No action on the signed-loan page to request a change; payout panel takes only binders and invoices, behind `features.payout_uploads` | Code | ipf-portal `AgreementCompleteView.tsx:5-15,47-56`; `model.ts:9,130-133` at 2d5f18b | VERIFIED |
| E19 | An endorsement document is extracted but nothing acts on it; intake prices it as a fresh line | Code | `schema-mapper.ts:100`; `compute-intake-pricing.ts:230`; clients documents route | VERIFIED |
| E20 | PFA clause 4 "ADDITIONAL PREMIUM": amendment by written MOA before the first amended payment, "if LENDER agrees" | Code | `ipfa-pdf/templates/pfa-2026-08-03.ts:126-129` at 2d5f18b | VERIFIED |
| E21 | Reconciliation verifies within the larger of 5% or $500 and writes no premium; 0 records show a binder above the financed premium | Code, Supabase | `reconciliation/comparison.ts:118-131`; `reconciliation_records` | VERIFIED |
| E22 | No email or template for a schedule change or an MOA in any repo | Code | template folders in all three product repos | VERIFIED |
| E23 | PR #508 (docs only) merged 2026-11-29 19:36:08Z; BRI-626 completed 2 s later; nobody reopened it. Tripp replied to the contractor's 13:47 CST flag at 13:59 CST (19:59Z, after the merge): "I'll refresh this" | GitHub, Linear, Slack | PR #508; BRI-626; DM 2026-11-29 | VERIFIED |
| E24 | 2026-12-01: Grant puts amendments after split payouts v2; 2026-12-12 roadmap lists the amendment flow apart from Bridgeline Pay | Slack | #bridgeline-tactical, DMs | REPORTED |
| E25 | BRI-431 (in-force pricing) Backlog, re-scoped 2026-10-13 for the amendment flow, needs Tripp's sign-off; BRI-159 empty; BRI-221 duplicate | Linear | BRI-431, BRI-159, BRI-221 | VERIFIED |
| E26 | Blue Prairie, BPF-2090044 (mail subjects misprint 2090004): financed $15,961.11, bound $15,929.64 (broker fee $392 to $362); Tripp proposed a refund and a revised schedule; outcome unknown | Mail | tripp@, 2026-07-13 to 07-14, Securance | VERIFIED; outcome UNKNOWN |
| E27 | BR-0062 (Tripp, 2026-12-14): return premium posts on loan A as TC 220 + TC 308 + new installment, tested in NLS test; on `main` (51d98cb, c83af22). MT's one incoming payment: $31.47 Securance, 07-29, equal to financed less bound | Corpus, MT | `rules/servicing.md` and `procedures/nls-return-premium.md` on `main`; MT `incoming_payment_details` | VERIFIED |
| E28 | Mac And Tac, BPF-7410346: cancellation endorsement 12-02; QuoteWell credit memo 12-07; QuoteWell pays RP to whoever paid it the premium | Mail, Dropbox, Granola | tripp@ 12-02 to 12-08; Dropbox loan folder 12-14; Granola 2026-11-16 | VERIFIED |
| E29 | No product code advances principal or changes a live schedule; `postDisbursements` has no caller; v4 D1 "amending in place is unproven" | Code | ipf-portal `xml-builder.ts`; ipf-borrower `nls/client.ts:500`; v4 line 79 | VERIFIED |
| E30 | v4's NLS test: a $0 booking then `ADVANCEPRINCIPAL` gives no precomputed interest and sends the down payment to suspense (verifier: plan states a test result; test DB not re-run) | Plan | v4 §11, line 382 | REPORTED |
| E31 | The seven loan B changes, the missing expired state, the release gate, PR #606, stale v4 citations | Code | code-a notes: ipf-portal 2d5f18b, ipf-borrower 5fac651, ipf-servicing 30f33c1, bridgeline-close e2fa2b8, PR #606 794eb80 | VERIFIED |
| E32 | The agent may sign a PFA for the insured only above $1,000 of premium before taxes and fees | Code | `agreement/agent-signing.ts:23-27` | VERIFIED |
| E33 | Dropbox `Operations/Code/Additional_Premium_Spec.md`, 2026-06-08, draft; names a separate return premium spec, not found | Dropbox | as named | VERIFIED |
| E34 | Filed MOA PDF (Licensing/TX, client date 2025-08-29) has the same wording as the vF; letterhead XT IPF, LLC with phone and email blank; schedule first (verifier: rev. 1's 2026-06-16 is the copy date) | Dropbox | `Licensing/TX/Application/Sample Business Operations Forms/` | VERIFIED |
| E35 | The vF (sha256 8f268443…5e74b668, saved 2026-07-30, 32 revisions) carries items 1–9, items 10–11 by reference in an 8 pt note, one "amount of each payment", insured and agent signatures, and a Bridgeline header with both addresses and phone | Form | attached file; `Operations/Business Operations Forms/` | VERIFIED |
| E36 | NLS test, by hand: TC 100 + TC 110 + installment amends a loan exactly (old + X + C, same dates and maturity, no payment-history rows, GL 1200/1022 and 1250/2120); TC 310 falls short by C with no GL; no installment change gives a balloon; a billed installment keeps its old amount; two amendments stack; one installment left takes old + X + C; quoted payoff leaves principal open on the twin too | NLS test | tags `AMTEST-20261214-BV1–BV10`, `-CC1–CC9`, `-DD8`, `-DP`; harness `nls-amend/suite*.py`, runs B–D | VERIFIED (NLS test) |
| E37 | No reversal of TC 100 or 110 (101/111 refused; no REVERSE element); best undo TC 220 + TC 308 + old installment restores balances and schedule total but not the finance charge total, and shows a payment; 220 + 222 and 220 + 504 leave the schedule at $9,480.36 | NLS test | `AMTEST-20261214-CC9`, `-DD9`, `-EE5–EE7` | VERIFIED (NLS test) |
| E38 | NLS refuses negative amounts, misspelled fields, unknown loans and dates after today or before origination, posting nothing; accepts a repeat block, an installment of 0 or "abc", and an advance of 0; truncates loan numbers to 25 characters | NLS test | `AMTEST-20261214-BV7–BV9`; matrix probes; `AMENDM12141633` | VERIFIED (NLS test) |
| E39 | `nls-pressure-test` matrix on the amendment block: 13 scenarios (6 loan states, 7 dating cases: one day back on 3 states, back across an issued bill, back across an applied payment on 2 states, a payment dated before the block posted after it), each against an untouched twin; 266/266 gating checks passed, PASS pending watch; the issued bill is never re-issued; NLS accepted a repeat block, a zero advance, an installment of 0 or "abc"; the first run (AME12141634) failed only on harness faults | NLS test | skill `ipf-portal/.claude/skills/nls-pressure-test/`; report and log `workflows/endorsements/notes/nls-amendment-2026-12-14/`, tag AME12141721 | VERIFIED (NLS test) |
| E40 | Linear has no November amendment spec; BRI-221 (Tripp, 2026-06-08) holds the June spec and the vF, closed as a duplicate 2026-11-24; BRI-626 (Grant, 2026-11-24) points to v4, closed by PR #508; no Linear document matches | Linear | BRI-221, BRI-626; document search "amendment", "endorsement", 2026-12-14 | VERIFIED |


**Retraction log.**

- *BPF-5118578 is Power Manufacturing* (files lane): retracted; mail subject lines make Power BPF-8793232, and BPF-5118578 is Hawthorne [E12, E14].
- *BPF-5118578 "signed 2026-11-23"* (rev. 1): corrected; the insured signed 11-21, executed 11-23.
- *The filed MOA dated 2026-06-16* (rev. 1): corrected to a 2025-08-29 file copied on 2026-06-16.
- *`agreements.application_id` unique by migration 0245* (rev. 1): corrected to 0001.
- *The contractor's question went unanswered* (rev. 1): overturned [E23].
- *Academia thread opens 10-26* (rev. 1): it opens 10-22 on another subject.
- *Blue Prairie's loan number:* mail subjects give BPF-2090004, which does not exist; the loan is BPF-2090044 (Supabase and MT). Corrected [E26].
- *BR-0062 "not on `main`"* (draft): it is on `main` (51d98cb, c83af22). Corrected [E27].
- *71 auditable extractions on 65 applications, 23 on executed loans* (draft): re-counted as 72 on 66, 25 on executed live loans. Corrected [E7].
- *BPF-4232738 "re-paid 12-11"* (draft): the re-payment was submitted 12-11 and posted to NLS but has not settled in MT. Corrected [E2].
- *The letterhead may need "XT IPF, LLC"* (rev. 1): withdrawn; OQ-0021 answered 2026-12-13.
- *Loan B is needed because NLS cannot amend in place* (v4 D1, rev. 2's K7): overturned in NLS test [E36, E39].
- *A November amendment spec in Linear* (recollection): not found; the last is June's, on BRI-221 [E40].

# Appendix B — Method

**Lanes and window.** The workflow is financing a mid-term endorsement's additional premium, evidence 2026-03-01 to 2026-12-14. Seven evidence lanes ran in parallel for rev. 2: mail, Dropbox, Granola, chat and tickets, two code lanes, and data. The corpus was read directly, on `main` and two unmerged branches. Rev. 3 added the NLS test work and a Linear search.

**Cases.** Three cases were traced (Academia Del Valle, Power Manufacturing, Hawthorne), plus two return premium contrasts.

**Grading.** A message seen in a mailbox is graded VERIFIED as a record that it was sent. Claims inside it are REPORTED unless a system shows them.

**NLS test.** Loans were built in XT_IPF_Test only. Every result was read back from NLS, never taken from a dry run. The skill compares each treated loan with an untouched twin booked the same way. Expected figures are computed by hand in the proposal file (`proposals/amendment.py`), not read from NLS.

**Checks.** For rev. 2, an independent verifier re-opened the load-bearing rows from their locators, and a red-team pass read the draft. Rev. 3's new rows (E36–E40) were re-read from NLS and Linear in this pass. Corrections are in the retraction log.

**Not reached.** NLS production, attachments, Teams, phone calls, a personal mailbox, MT returns, and non-MT bank accounts.

**Handling.** Raw mail, transcripts and query results stayed in the session scratchpad. Counsel is cited by issue ID or by date and firm.

[^q34]: TX-Q-0034, `requirements/TX/servicing.md`; Tex. Ins. Code §651.154, <https://tcss.legis.texas.gov/resources/IN/htm/IN.651.htm#651.154>.
[^p49]: TX-P-0070; 28 Tex. Admin. Code §25.49, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.49>.
[^p51]: TX-P-0133; 28 Tex. Admin. Code §25.51, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.51>.
[^p52]: TX-P-0134; 28 Tex. Admin. Code §25.52, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.52>.
[^p48]: TX-P-0067; 28 Tex. Admin. Code §25.48, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.48>.
[^p31]: TX-P-0098, TX-P-0099; 28 Tex. Admin. Code §25.31, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.31>.
[^p8]: TX-P-0137; 28 Tex. Admin. Code §25.8, <https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-25.8>.
[^p151]: Tex. Ins. Code §651.151, <https://tcss.legis.texas.gov/resources/IN/htm/IN.651.htm#651.151>.
