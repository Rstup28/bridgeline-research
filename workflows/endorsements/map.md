---
title: "Mid-term endorsements: how financing additional premium runs today, and what automating it depends on"
subtitle: "Bridgeline Premium Finance · XT IPF, LLC · Workflow map (rev. 2)"
---

This memo maps what happens when an endorsement to a policy we financed raises the premium and the insured wants the increase financed onto the loan. It is written for whoever specs the automation (`spec-workflow`). Rev. 1 (2026-12-13) was read as a prior; every finding here was gathered and graded again.

- **Grades.** Every step carries an evidence grade, and every fact traces to the evidence ledger in Appendix A.
- **Window.** Evidence dated 2026-03-01 to 2026-12-14.
- **Sources searched:**
  - this corpus on `main` (return premium, BR-0062, merged during this pass) and two unmerged branches (origination and NOPFA, agency fee limits);
  - all 24 Bridgeline mailboxes in both domains, with partners@, support@, processing@ and payables@;
  - Dropbox, Granola, Slack, Linear and Notion;
  - ipf-portal, ipf-borrower, ipf-servicing and bridgeline-close at their current heads, plus open ipf-portal PR #606;
  - production Supabase and Modern Treasury, read-only.
- **Not reached:**
  - NLS production (this session's credentials open only the test database; the production scope was refused), so the daily NLS snapshots in Supabase stand in;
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
  - **"Additional premium"** is an endorsement's premium increase. **"Return premium"** is a decrease paid back.
  - **"Financed onto the loan"** means XT IPF advances the additional premium to the billing party and the insured repays it in installments, under a Memorandum of Agreement.
  - The **"MOA"** is the Memorandum of Agreement of §651.154(b) and §25.49.
  - **"Loan A"** is the existing loan. **"Loan B"** is the v4 design's separate NLS loan for the increase, linked to loan A.
  - **"v4"** is ipf-portal's draft spec `docs/plans/2026-10-26-additional-premium-endorsements.md`.
- **Systems:** **"MT"** is Modern Treasury; **"NLS"** is the Nortridge loan system.
- **Grades:**
  - **VERIFIED:** seen in a system of record (a production row, an MT object, a file in Dropbox, code at a commit, a message in a mailbox) and re-opened by the verifier.
  - **REPORTED:** stated in mail, a meeting, Slack or a document, not seen in a system of record.
  - **INFERRED:** our own reading or calculation, with its inputs shown.
  - **REQUIRED:** no case shows it; a corpus rule or requirement says it must happen.
  - **UNKNOWN:** looked for, not found.

  A conclusion carries the weakest grade of what it rests on.

  Steps that come only from Tripp's 2026-12-13 decisions or from the v4 draft are marked **DESIGN**: a status, not evidence. Those decisions are recorded in rev. 1 (branch `claude/elegant-darwin-06u445`) and restated in this request; none is yet a corpus record.

# 1. Executive summary

**What happens today.** XT IPF has never financed an endorsement onto a live loan [E1–E5]. Across 53 loans originated 2026-03-09 to 2026-12-14:

- no NLS note, installment or maturity rose after origination in the daily snapshots, which start 2026-04-22; the MT and agreement checks cover the earlier loans;
- no application has a second agreement, and no agreement a second payout record;
- MT payouts equal the priced premium on all 37 loans MT paid;
- no MOA has ever been sent, signed or filed.

There has been one true case. Academia Del Valle (BPF-8996381) had a $78.67 additional-insured endorsement in October 2026 [E8–E11]. The agency emailed Tripp, Tripp declined to finance it within about 23 hours, and the agency was asked to collect it through its usual finance company's payment link. Whether the insured paid is UNKNOWN [E11].

One similar request, to add a policy to a live PFA (Power Manufacturing, BPF-8793232, May 2026), ended with the insured paying in full [E12]. One endorsement was financed only because it arrived before signing and was priced in (Hawthorne, BPF-5118578, $150) [E14]. Every case went to Tripp personally, by email. Nothing in any system supports any step [E18–E22].

**Basis.**

- **The cases** were traced across mail, Dropbox, Supabase and MT.
- **The absence of financed cases** comes from data, not silence: 3,752 daily NLS snapshots, every agreement, payout record and MT order [E1–E5].
- **The weakest load-bearing claim** is that the increase was paid outside the loan in the Academia case. It rests on mail alone (REPORTED), because the payment went through the agency's other finance company and leaves no trace in our systems [E11].

**What automating it depends on, and what is still open.**

- **The keystone (K1)** is the MOA timing rule: the eleven figures must reach the insured in writing before the first payment of the amended schedule. Every date in the flow (when we price, when the MOA is sent, when loan B is booked, which installment carries the increase) runs backwards from that payment.
- **Your re-opened scope question, one endorsement flow or two, is Q1.** The two cases share little beyond their start (INFERRED) [E18–E22, E26–E28]:
  - **Shared:** the agency's report on the signed loan, the endorsement document, the link to the financed policy, the same-day email to the insured.
  - **Different:** an increase needs the insured's consent, an MOA, money out and a new loan B, and starts on the agency's request. A decrease needs no consent, brings money in, is credited to loan A, and starts when the cash arrives. That credit is BR-0062 (Tripp, 2026-12-14, on `main`), which superseded BR-0053 [E27].

  The options are one intake with two back ends, or two separate flows. The June spec and Grant's roadmap already treat them as two [E24, E33]. Tripp answers it.
- **The vF MOA carries all eleven figures** but prints one "number of payments" and one "amount of each payment" [E35]. That fits a schedule of equal payments. It does not fit a consolidated schedule where one installment carries the increase and the rest do not, which is the "add it to the next payment" option, or one whose last payment differs by cents (INFERRED).
- **A legal question under loan B.** The vF says it amends "the Premium Finance Agreement to include and incorporate" the increase, and §651.154(a) is consolidation "with the previous contract". v4 books loan B as its own agreement. Whether that is still a consolidation by MOA, or a new PFA needing the insured's signature and the full §651.151 disclosures, is for counsel (Q9) (INFERRED).
- **Needs action now (section 11):** confirm with IPG that the Academia insured paid the $78.67, since an unpaid endorsement can lead the insurer to cancel [E11, E16]; correct LA-0034's `where`, which says ops finances endorsements by hand.

# 2. The workflow

**Parties.**

- **The insurer** issues the endorsement.
- **The wholesaler** bills it to the agency.
- **The agency** tells XT IPF and, under §651.154(b), signs the MOA with the insured.
- **XT IPF** prices the increase, sends the disclosures, books it in NLS and pays the billing party:
  - Tripp today;
  - in the design, the portal, NLS and MT.
- **The insured** chooses whether to finance, signs and pays.

**Scope.**

- **Starts:** an endorsement raises the premium of a policy financed under a live PFA, and the insured wants it financed.
- **Ends:** the MOA is signed, the eleven figures reached the insured before the first amended payment, the increase is booked in NLS, the billing party is paid the additional premium only, and the insured is emailed the new schedule the same day.
- **Settled by Tripp, 2026-12-13, and taken as inputs** (recorded in rev. 1 and this request; not yet corpus records):
  - financing only (no pay-outright);
  - the agency requests it self-serve in the portal;
  - any amount, no minimum;
  - loan B stands after split payouts;
  - the form is `Memorandum_of_Agreement_vF.docx`;
  - no "add it to the next payment" without an MOA.
- **Left out:**
  - paying an increase outright: the pay-in-full rail, "Bridgeline Pay" on Grant's roadmap [E24];
  - return premium on a live loan: TD-0021, LA-0035, BR-0062, `workflows/return-premium/` (all on `main`). Section 10 and Q1 cover how it relates;
  - cancellation return premium: `views/stage-cancellation.md`;
  - changes before signing, which are origination (BPF-5118578);
  - a new policy added mid-term, which v4 D3 makes a new PFA.

**Process flow.** The solid boxes are what happened in the one case. The dashed boxes are what the rules or the design require, none of which has ever happened. The table marks which rest on a corpus rule (REQUIRED) and which on the design (DESIGN). The warm box is UNKNOWN: whether the insured paid.

![Mid-term additional premium: what happened (solid) and what is required (dashed)](flow.png){width=100%}

**What has happened.**

| Step | What happens | Who, in which tool | Manual or automated | Grade |
|----|----------------------------------------|--------------|----------|------------|
| 1 | The wholesaler sends the endorsement and its invoice to the agency, not to XT IPF. No insurer or wholesaler has ever told XT IPF of an additional premium. | Wholesaler, email | Manual | VERIFIED [E8, E15] |
| 2 | The agency emails Tripp and asks how to finance the increase; the portal has no path. | Agency, Outlook | Manual | VERIFIED [E8] |
| 3 | Tripp forwards it to Grant within minutes and asks the agency for the endorsement and invoice, which arrive the next day. | Tripp, Outlook | Manual | VERIFIED [E8, E9] |
| 4 | The agency asks to add it to the next monthly payment, as its other finance company does. Tripp agrees, checks with Grant and the contractor, and reverses within the hour: financing it would take a new signed document. | Tripp, Outlook | Manual | VERIFIED [E9] |
| 5 | The agency is asked to collect the increase through its other finance company's payment link. NLS, MT and the portal are untouched. | Agency and insured | Manual | REPORTED [E10, E11] |

Variation: when the request was to add a whole policy (Power Manufacturing), Tripp offered to prepare documents, the insured paid in full the same morning, and Tripp set up a call with the agency to design an amendment process. That call's outcome is UNKNOWN [E12, E13].

**What the rules require that no one has done yet.**

| Step | What must happen | Source | Grade |
|----|----------------------------------------------|----------------------|------------|
| 6 | The agency requests financing of the increase in the portal, on the signed loan. | Tripp's decision, 2026-12-13; nothing built [E18] | DESIGN |
| 7 | The insured chooses to finance it (consolidation is at the insured's option, and only because the PFA provides for it). | TX-Q-0034, PFA clause 4 [E20] | REQUIRED |
| 8 | Price the increase at no more than the ceiling for the larger amount; finance charges run from the day we advance the additional premium (Q10). | TX-Q-0057, TX-Q-0056 | REQUIRED |
| 9 | We provide the insured the eleven figures in writing before the first amended payment; the agent and the insured make the MOA (BR-0030 chooses a signed MOA). | TX-Q-0034, BR-0030, LA-0034 | REQUIRED |
| 10 | Book loan B in NLS at the insured's signature (TC 500), never an edit of loan A. | v4 D1 [E29] | DESIGN |
| 11 | Record the down payment on the increase on loan B, then pay the billing party the additional premium only, through the release gate. | v4 D8–D9; changes 3 and 4 [E31] | DESIGN |
| 12 | Email the insured, copying the agency, the revised schedule the same day. | BR-0029, LA-0033 | REQUIRED |
| 13 | Service loans A and B as one loan to the insured. | v4 D10–D15 | DESIGN |

**What to do when it arrives.** The warm diamonds and leaves depend on Q2 and Q4. The return premium leaf rests on BR-0062 (on `main`).

![Given an endorsement, what to do](tree.png){width=100%}

# 3. Objectives

In the servicing priority order:

1. **Legal compliance.** An increase is financed only with the insured's consent, by MOA with the eleven figures in writing before the first amended payment, at a rate within the ceiling for the larger amount. The insured is told the same day. *Success:* every financed increase has a dated proof that the disclosures preceded the first amended due date.
2. **Financial protection.** Pay the billing party the additional premium only, never the consolidated total. Keep the security interest. Keep an unpaid endorsement from becoming a cancellation that hits the collateral. *Success:* payouts equal the endorsement premium, and the books tie.
3. **The agency.** One self-serve way to ask, and an answer the same day, with no chasing. *Success:* the agent starts it and sees the outcome.
4. **The insured.** One loan, one payment, and the new figures before the first new payment. *Success:* no surprise on the next statement.

# 4. The constraints the design rests on

**Law and rules**

**K1 (keystone). We provide the eleven figures to the insured in writing before the first amended payment.**\
*Source.* TX-Q-0034;[^q34] BR-0030; LA-0034 (`build: manual`, `proof: none`); TX-I-0006 (COUNSEL-TX-2026-08-04#1).\
*What it forces.* Two dates run backwards from the first amended due date. The statute's clock is the disclosure date: what we provide to the insured. The sign-by date for the MOA is our own choice (v4: F − 1 month − 7 business days). Pricing and booking must fit before both. A late disclosure means waiting a cycle.

**K2. An increase is financed only at the insured's option, by MOA, or by the insured's signature on the amendment.**\
*Source.* TX-P-0068 (§651.154(a)), TX-P-0070 (§25.49);[^p49] PFA clause 4, "If LENDER agrees" [E20].\
*What it forces.* No financing without the insured's consent, however small the amount. The law allows an MOA between the agent and the insured, or the insured's signature on the amendment; BR-0030 chose a signed MOA. The flow needs an explicit choice by the insured, and a path for "no".

**K3. The rate never exceeds the ceiling for the larger amount; finance charges on the increase start the day we advance it.**\
*Source.* TX-Q-0057 (§25.51),[^p51] TX-Q-0056 (§25.52).[^p52]\
*What it forces.* Pricing checks the ceiling on the consolidated amount, not loan B alone. Loan B's interest starts at the advance, not at the endorsement's effective date. §25.52 says "advances additional premium to the insurance company", while the design pays the wholesaler or other billing party; whether that payment is the advance is Q10.

**K4. The insured is emailed every change to what they owe or when, the same day.**\
*Source.* TX-Q-0033 (§25.48);[^p48] BR-0029, LA-0033 (`build: partial`; nothing for a schedule change) [E22].\
*What it forces.* A new email, the first schedule-change notice in any repo.

**K5. Every form in use stays compliant after licensing, and the MOA follows §651.154.**\
*Source.* TX-P-0098 (§25.31(a)) and TX-P-0153 (the MOA's format);[^p31] TX-P-0099 (§25.31(b), the preprinted name, addresses and phone) applied to the filed forms; OQ-0021, answered 2026-12-13: the licence carries "Bridgeline Premium Finance" as the assumed name.\
*What it forces.* The vF's header still carries everything §25.31(b) asked of the filed form (section 9). §25.31(a) reads as self-certification after licensing ("each licensee shall insure"), so a rebranded form may not need refiling; that is our reading, not settled (Q6).

**K6. An insurer that knows of our PFA must tell us of any additional premium.**\
*Source.* TX-P-0137 (§25.8),[^p8] cited by no requirement.\
*What it forces.* Nothing yet. The duty never fires in practice: no insurer has ever told us [E15], and the NOPFA mailing that gives insurers notice has been off since 2026-11-11 (BRI-572). Notice will come from the agency (Tripp's decision).

**Systems**

**K7. Nothing can change a live loan in NLS today.**\
*Source.* The portal creates loans, posts TC 500 and changes statuses. ipf-borrower posts payments, reversals and NSFs. `postDisbursements` (TC 506/508) has no caller. No product code advances principal or changes a schedule [E29].\
*What it forces.* Loan B needs the portal's existing loan creation path. The v4 NLS test rejected a $0 booking followed by `ADVANCEPRINCIPAL` (no precomputed interest; the down payment goes to suspense) [E30].

**K8. Split payouts accept loan B with seven changes; nothing blocks it.**\
*Source.* Code at ipf-portal 2d5f18b, ipf-borrower 5fac651, ipf-servicing 30f33c1, bridgeline-close e2fa2b8 [E31].\
*What it forces.* Loan B is its own application and agreement. `agreements.application_id` has been unique since migration 0001. The draw also waits on any unreturned draw of another agreement of the same application. The seven changes are listed in section 9.

**K9. Agencies can't act on a signed loan.**\
*Source.* The signed-loan page has no "request a change" action. The payout panel takes only binders and invoices, behind `features.payout_uploads`, which is off by default. A client-level "endorsement" upload is extracted and then ignored [E18, E19].\
*What it forces.* The self-serve request is new UI, most naturally on the signed-loan page beside the payout panel (INFERRED).

**K10. The pricing engine can't price a policy already in force.**\
*Source.* BRI-431 (Backlog), re-scoped 2026-10-13 as needed only for the amendment flow; it needs Tripp's sign-off before engine code [E25].\
*What it forces.* Loan B's down payment and rate rest on in-force pricing (earned share, remaining term).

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
*What it forces.* Not the MOA itself, which the agent and the insured both sign. But if loan B's signature goes through the ordinary PFA path, most endorsements ($78.67 in the one case) need the insured's own signature (INFERRED).

# 5. Cases traced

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

## Contrast cases on the return premium side

These two cases are out of scope, but they bear on Q1.

- **Blue Prairie, BPF-2090044 (Securance), 07-13.** Tripp found the bound premium about $31 below what we financed (the broker fee fell). He proposed the agency return the excess and we revise the insured's schedule. The agency sent a revised binder the next day. Resolution is UNKNOWN in mail [E26]. MT's only incoming payment ever is $31.47 from Securance on 07-29, labelled as a refund of overpayment for BPF-2090044, and equal to $15,961.11 financed less $15,929.64 bound [E27]. Mail subjects misprint the loan as BPF-2090004.
- **Mac And Tac, BPF-7410346 (IPG, QuoteWell).** A whole-policy cancellation. The endorsement reached us through the agency on 12-02, and QuoteWell's credit memo on 12-07. QuoteWell pays the return premium to whoever paid it the premium, which is us. No cash had arrived as of 12-08 [E28].

# 6. Volumes and timings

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

# 7. Variations and edge cases

| Variation | Seen (count) | How it was handled | Grade |
|--------------------|----------|----------------------------------------|------------|
| Small increase ($78.67) | 1 | Declined; collected outside the loan | VERIFIED [E9] |
| A whole new policy, not an endorsement | 1 | Paid in full; v4 D3 makes it a new PFA | VERIFIED [E12] |
| Endorsement before signing | 1 | Priced into the original PFA | VERIFIED [E14] |
| "Add it to the next payment" | 1 request | Refused for lack of an MOA; lawful only through an MOA with a one-installment schedule (Tripp, 2026-12-13) | VERIFIED [E9] |
| Audit additional premium | 0 cases; asked about on 3 calls | Agencies want it collected outright; QuoteWell calls financing it a market gap | REPORTED [E16, E17] |
| Decrease after funding (overfunded) | 1 | Excess returned by the agency; schedule revision proposed; outcome UNKNOWN | REPORTED [E26] |
| Increase on a delinquent loan, or one in NOITC | 0 | v4 D22 refuses | DESIGN |
| Increase billed by a different billing company on a split loan | 0 | Loan B's own invoice; invoice numbers unique per billing company across loans (change 5) | INFERRED [E31] |
| The insured declines, or never signs | 0 | The insurer bills the insured; v4 D23 expiry has no status to land in (change 8) | INFERRED [E31] |

# 8. Pain points

- **We find out by accident.** Notice depends on the agency emailing Tripp. Wholesalers send endorsements to the agency, and no insurer has ever notified us. Reconciliation's ±5% / ±$500 tolerance verifies a small increase silently and writes no premium [E15, E21]. *Frequency:* every case.
- **No way to say yes.** With no MOA, no loan B and no portal path, the only quick answer is "pay it elsewhere". In the one case that sent the money through a competitor's payment link [E9].
- **One person.** Tripp handled every case, with no SOP, tracker or shared inbox [E8–E13].
- **Agency expectation.** "Add it to the next payment" is what agencies know from other finance companies; Texas allows it only through the MOA [E9].
- **The design is stale and queued.** v4 predates split payouts, is "Done" in Linear only because a docs PR closed it, and sits behind split payouts v2 [E23, E24].

# 9. What exists today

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

**The seven loan B changes, re-verified against current code** [E31]:

1. **Loan B's own extraction.** An invoice line refuses an extraction from another loan (BP009), and each extraction sits on one live invoice only.
2. **The payout confirmation and commission.** Commission comes from loan B's `agent_commission_pct`. Under `enforce`, agreement creation needs a confirmation matching the proposal, and the portal records one only at `field_confirmation`. A self-serve request that runs loan B through the normal stages gets it from the existing review screen (INFERRED). Production's `PAYOUT_CONFIRMATION_MODE` is UNKNOWN.
3. **The money checks.** They belong in ipf-borrower's release gate, or in #606's requirement rows, not in `queueDisbursementIfReady`, which now only queues the warehouse draw. The draw itself happens at down-payment submission, before the countersignature. A check meant to keep warehouse money away from a delinquent loan A must run before the draw.
4. **The down payment.** A payment under loan A's login lands on loan A, so loan B's gate never opens. A loan B number would log in today. A finance link can carry a signature but takes no payment.
5. **Invoice numbers** are unique per billing company across all loans. A re-billed whole policy fails `TOTAL_HIGHER`.
6. **Which loan number is seen.** The payout-documents request and the ACH addenda carry loan B's own number and ask for a "binder", against v4 D10. v4's communications list misses the countersign and down-payment reminders.
7. **The effective date.** bridgeline-close amortizes the spread from the proposal's earliest policy effective date. The agency comp offset holds a loan whose first due date is not that date plus one month (`offset.ts:190-204`).

Two more, new in this revision:

8. **There is no status for an expired loan B.** No closed or ended reason means "expired". An application reaches `cancelled` only with `ended_reason = 'price_lapsed'` (migration 0286). v4 D23 needs a new reason and a void-then-end path.
9. **v4's citations are stale.** Its migration 0254 is now 0327 at the earliest (main is at 0321; #606 claims 0322-0326), and its line references have moved.

**The form, checked against §651.154(b) and §25.31(b).** The vF in Dropbox (`Operations/Business Operations Forms/Memorandum of Agreement_vF.docx`, saved 2026-07-30) is the form attached to this request (same sha256). Its wording matches the form filed with the licence application (`Memorandum of Agreement_XT IPF.pdf`, dated 2025-08-29). Only the letterhead, the name given the authority and the schedule's position differ [E33, E34, E35].

| §651.154(b) item | On the vF | Finding |
|------------------------|----------------------|----------------------------------------|
| (1) Amount of the premium increase | A | Present |
| (2) Down payment on the increase | B | Present |
| (3) Principal amount of the increase | C = A − B | Present |
| (4) Finance charge on the increase | D | Present; can be zero |
| (5) Total additional balance due | "Additional balance due" | Present, but with no formula (items 3 and 4 show theirs); C + D is implied, not stated (Q6) |
| (6) Outstanding balance under the original agreement | "Outstanding balance" | Present. Which figure (payoff, or remaining scheduled payments) is a spec choice on a precomputed loan (INFERRED) |
| (7) Balance under the consolidated agreement | "Consolidated agreement balance" | Present |
| (8) APR on the additional balance | "APR on increase" | Present |
| (9) Revised schedule of payments | Number, one "amount of each payment", day and first date | Present for equal payments. The statute asks only for "the revised schedule"; unequal amounts arise if the increase goes on one installment (Q2) or a last payment differs by cents, and the block has no room for them (INFERRED) |
| (10) Late charge | By reference to the PFA, in 8 pt | Counsel found the form good (COUNSEL-TX-2026-08-04#1); the by-reference gap was noted afterwards in the corpus (TX-I-0006, 2026-12-10) |
| (11) Unearned finance charge method | By reference, same note | Same |

- **Signers.** The insured and the agent sign, as §651.154(b) has it.
- **§25.31.**[^p31] The filed forms had to carry the company's name, physical and mailing addresses and phone (§25.31(b)); the vF's page header still carries the company's name, physical address, mailing address and phone: "Bridgeline Premium Finance", 10000 Memorial Dr Ste 740 Houston, PO Box 55306, 346-214-1426. The address matches the PFA renderer. The licence carries the Bridgeline name (OQ-0021), so rev. 1's question about adding "XT IPF, LLC" falls away. After licensing the rule is §25.31(a), keeping every form compliant (TX-P-0098), and the MOA's own format rule is §651.154 (TX-P-0153). The filed version names XT IPF, LLC and leaves phone and email blank [E34].
- **Missing from the corpus.** FORM-TX-MOA is still `not_checked` and the form is not in `forms/files/` (TD-0029). The table above is the check TD-0029 asks for.

**Skills.** None covers endorsements:

- `manual-disbursement` and `payout-statements` are the nearest runbooks for paying a loan B by hand;
- `nls-test` documents `ADVANCEPRINCIPAL` (test only).

# 10. Contradictions

**LA-0034 against practice.**

- *The corpus:* "manual: ops by hand".
- *Practice:* no one has financed an endorsement by hand; the one case was declined [E9].
- *What happens:* "manual" means "not done".

**BRI-626 against the code.**

- *Linear:* Done, 2026-11-29.
- *The code:* nothing built. A docs-only PR closed it; Grant and the contractor noticed and left it [E23].
- *What happens:* not built.

**Rev. 1 against Slack, on the contractor's question.**

- *Rev. 1:* the contractor's 2026-11-29 question whether v4 is out of date went unanswered.
- *Slack:* Tripp answered within 12 minutes that he would refresh it [E23].
- *What happens:* answered; the refresh has not happened.

**v4 D1 against BR-0062, on editing loan A in NLS.**

- *v4:* loan A is never edited; amending in place is unproven in NLS [E29].
- *BR-0062 (2026-12-14):* return premium is posted on loan A as TC 220, TC 308 and a new installment amount, tested in NLS test. So NLS can re-amortize loan A [E27].
- *The resolution:* an increase also needs new principal and new precomputed interest on loan A, which no test has shown. Tripp settled loan B on 2026-12-13. This is a fact for the spec, not a reopening.

**Loan B against "consolidation".**

- *The statute and the form:* §651.154(a) is consolidation "with the previous contract"; the vF amends "the Premium Finance Agreement to include and incorporate" the increase, under one account number [E35].
- *v4:* loan B is its own application, agreement and NLS loan, linked to loan A [E31].
- *The resolution:* open. v4 presents loan B as one loan to the insured under one MOA, with separate records behind it. Whether that is still a consolidation by MOA, or a new PFA needing the §651.151 disclosures or the insured's signature (§25.49), is a question for counsel (Q9). Tripp's 2026-12-13 decision settles the system design, not this.

**BR-0053 against BR-0062.**

- *BR-0053 (decided 2026-12-13):* credited mid-term return premium as a current payment that reduces the next payments.
- *BR-0062 (2026-12-14, on `main`):* supersedes BR-0053 through BR-0058: every remaining installment is lowered and the finance charge recalculated [E27].
- *What happens:* settled on paper; neither has run, and no return premium has ever been credited on a live loan. Q1 assumes BR-0062.

**Agencies' expectation against Texas law.**

- *Agencies:* add the increase to the next installment [E9].
- *TX-Q-0034:* only through an MOA with the eleven figures.
- *The resolution:* the economics are lawful through an MOA with a one-installment schedule (Tripp, 2026-12-13), which the vF cannot print as written.

**§25.8 against how notice flows.**

- *The law:* insurers tell us.
- *Practice:* the wholesaler tells the agency, and the agency may tell Tripp [E15].
- *What happens:* agency notice, now the designed trigger.

**PFA clause 4 against §651.154(b), on who makes the MOA.**

- *Clause 4:* the lender amends the agreement by a written MOA [E20].
- *The statute and the form:* the agent and the insured sign it.
- *The resolution:* consistent: we prepare it, they sign it. Worth one line in the spec.

# 11. Open questions for the spec

**Q1. One endorsement flow, or two?**\
*Why it matters.* The two directions share a start and part of the end, and differ in the middle (INFERRED from E18–E22, E26–E28 and BR-0062):

- **The same:** the agency's report on the signed loan; the endorsement document; the policy it amends; the same-day email to the insured (BR-0029).
- **Additional premium:** the insured's consent and an MOA before anything moves; money out to the billing party; a new loan B with its own application, payout and down payment. It starts on the agency's request.
- **Return premium:** no consent and no MOA. Money comes in from the insurer or wholesaler. Loan A is credited and re-amortized (BR-0062). Its effective date is the day the cash arrives (§25.50, §25.52), so the cash, not the request, is the event that matters.

The options:

- **One intake, two back ends.** The agency reports either kind from one place, and we can record an expected return before its cash lands (the return premium map's expected-return question). Cost: one more screen state to design, and a report of a return does not itself move anything.
- **Two flows.** Each starts where its event starts (a request; a receipt). The June spec already split them into two documents [E33], and Grant's roadmap lists the amendment flow on its own [E24]. Cost: two entry points for agencies, and an expected return has no natural place to be recorded.

*Who answers.* Tripp.

**Q2. Spread the increase over loan A's remaining term, or put it on the next installment?**\
*Why it matters.* Both are lawful through the MOA. v4 spreads it (D5). The next-installment option needs the form's schedule to show unequal payments, and a sign-by date before that installment (K1).\
*Who answers.* Tripp.

**Q3. What does the agency's request collect, and who checks it?**\
*Why it matters.* The endorsement and invoice, the policy it amends, the billing company, the commission rate (split payouts need it), the payout confirmation, and the insured's choice. Either loan B is extracted (BRI-159), or the figures are typed in. Running loan B through upload, field confirmation and pricing gets the payout confirmation for free (change 2) but needs in-force pricing (BRI-431).\
*Who answers.* Tripp; Adam on build.

**Q4. Which loans may take an increase?**\
*Why it matters.* v4 D22 refuses a delinquent loan or one in NOITC. The check has to run before the warehouse draw, and could be a #606 requirement row (change 3).\
*Who answers.* Tripp.

**Q5. What if the insured declines, or never signs?**\
*Why it matters.* The insurer then bills the insured. An unpaid endorsement can lead the insurer to cancel, which hits the collateral (REPORTED, QuoteWell 2026-10-09 [E16]). Loan B needs an expired state (change 8).\
*Who answers.* Tripp.

**Q6. MOA touch-ups.**\
*Why it matters.* Four items:

- a schedule table or a final-payment line (item 9);
- which figure "outstanding balance" means (item 6);
- 10-point type for the note carrying items 10 and 11 (TD-0027 is moving PFA figures to 10 pt);
- a stated formula for "additional balance due" (item 5);
- whether a rebranded form needs refiling with TDI (our reading of §25.31(a) is no).

*Who answers.* Tripp; counsel on the form.

**Q7. Who tells the insurer of the larger financed amount?**\
*Why it matters.* v4 D16 is a manual task within 30 days. The NOPFA mailing is off.\
*Who answers.* Tripp, ops.

**Q8. The open v4 items.**\
*Why it matters.* An NLS reference field for loan A's number, counsel items Q8, Q10 and Q11, and autopay on loan B: one subscription per agreement today [E31].\
*Who answers.* Tripp, ops for NLS, counsel.

**Q9. Is loan B still a consolidation by MOA?**\
*Why it matters.* If counsel reads a separate agreement and NLS loan as a new PFA, the MOA route falls away for loan B and the insured signs a full PFA with the §651.151 disclosures (see section 10). The vF's wording ("include and incorporate", one account number) fits one consolidated contract.\
*Who answers.* Counsel, then Tripp.

**Q10. Is paying the wholesaler "advancing additional premium to the insurance company"?**\
*Why it matters.* §25.52 dates finance charges on an increase from that advance. The design pays the billing party, usually a wholesaler. If that is the advance, interest starts at our payout; if not, it starts when the insurer is paid, which we do not see.\
*Who answers.* Tripp; counsel if unclear.

**Needs action now.**

1. **Academia, BPF-8996381.** Confirm with IPG that the insured paid the $78.67 endorsement through Ascend. If it is unpaid, the insurer can cancel for non-payment, which reaches our collateral [E11, E16]. Who: Tripp.
2. **The corpus.** LA-0034's `where` says ops finances endorsements by hand; no one has. Record Tripp's 2026-12-13 decisions (self-serve request, any amount, loan B, the form) as corpus decisions, and bring the vF into `forms/files/` (TD-0029). These are Tripp's call; this map changes no record.
3. **Outside this workflow:** BPF-8996381's payout record still reads `credit_sent` and BPF-5118578's reads `failed`, although both loans were paid by hand in MT [E10, E14].

# 12. Conclusion

Financing an endorsement onto a live loan has never happened at XT IPF. The one true case was declined within a day and pushed to another finance company's payment link, because there is no MOA process, no way to book an increase and no portal path.

The rules are clear and decided (BR-0030, BR-0029). The design (v4, loan B) holds against split payouts with the seven changes, plus an expired state and stale citations. One legal question sits under it: whether a separate loan B is still a consolidation by MOA (Q9). The form carries all eleven figures; its schedule block fits only equal payments, and item 5 has no stated formula.

The keystone is the disclosure deadline: every date in the flow runs backwards from the first amended payment. Tripp's re-opened question, one flow or two, is Q1. The evidence shows the two directions share only their start and the notice to the insured, and the team has so far planned them apart.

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

# Appendix B — Method

**Lanes and window.** The workflow is financing a mid-term endorsement's additional premium, evidence 2026-03-01 to 2026-12-14. Seven evidence lanes ran in parallel: mail, Dropbox, Granola, chat and tickets, two code lanes, and data. The corpus was read directly, on `main` and two unmerged branches.

**Cases.** Three cases were traced (Academia Del Valle, Power Manufacturing, Hawthorne), plus two return premium contrasts.

**Grading.** A message seen in a mailbox is graded VERIFIED as a record that it was sent. Claims inside it are REPORTED unless a system shows them.

**Checks.** An independent verifier re-opened the load-bearing rows from their locators, and a red-team pass read the draft. Corrections are in the retraction log.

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
