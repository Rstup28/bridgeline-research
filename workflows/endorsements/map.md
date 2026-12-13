# Workflow map: mid-term endorsements (additional premium on a financed policy)

Mapped 2026-12-13 from evidence dated 2026-03-01 to 2026-12-13. Sources searched: this corpus; every
Bridgeline Outlook mailbox in both domains plus partners@, support@, processing@ and payables@; Dropbox;
Granola; Slack; Linear; Notion; ipf-portal, ipf-borrower, ipf-servicing and bridgeline-close (code, plans,
git and GitHub history); production Supabase (read only); Modern Treasury (read only); installed skills.
Not reached: NLS production (this session's NLS credentials are the test database's; the daily NLS
snapshots in Supabase stood in), Teams chats and phone calls, the mailbox of the contractor who works on
a personal address, and the attachments on the mail threads.

## In short

An endorsement that raises premium mid-term on a policy we financed has to be either financed onto the
loan (Texas allows it only at the insured's option, by Memorandum of Agreement with eleven written
disclosures before the first amended payment) or paid outside the loan. **Bridgeline has never financed
one.** Every system says so: no NLS note or installment has ever gone up after origination, no second
agreement or second payout exists, Modern Treasury payouts equal the priced premium on every loan, and no
Memorandum of Agreement has ever been sent to an insured. In nine months and about 50 loans there has
been one true case (Academia Del Valle, BPF-8996381, a $78.67 additional-insured endorsement, October
2026), and one similar request (adding a policy to a live PFA, May 2026). Both were handled by Tripp
alone, by email, within a day, and both ended with the insured paying the insurer's side directly, not
with financing. We only hear about an endorsement when the retail agent emails Tripp; wholesalers send
endorsements to the agent, not to us, and the insurer-notice duty in §25.8 is not relied on anywhere. A
full design exists (ipf-portal spec v4, 2026-10-28: each increase is a separate linked NLS loan), but
none of it is built, its Linear issue reads Done because a docs-only PR closed it, and it predates split
payouts. What matters most for automating it: how we learn of an endorsement at all; whether a small
increase should ever be financed or simply collected (the missing pay-in-full / one-time payment rail is
what forced the one case off platform); and reconciling the v4 design with split payouts.

## Settled by Tripp, 2026-12-13

Tripp answered the map's first open questions the same day. These are inputs to `spec-workflow`, not
yet corpus decisions.

1. **One case only.** The flow to build is: an endorsement to an existing financed policy requires
   additional premium, and the insured wants to finance it. One-time payments (paying an increase
   outright) are out of scope; that rail is being built separately.
2. **Notice comes through the portal.** The agency requests financing of the additional premium
   self-serve in the portal. This replaces v4's ops-entered form (D17, D18) as the v1 entry point.
3. **Any amount.** No minimum; the agency and insured decide whether a small increase is worth financing
   (agrees with v4 D19).
4. **The linked loan B design stands after split payouts.** Checked against the code below: nothing
   blocks it; seven things need changing.
5. **The form is `Memorandum_of_Agreement_vF.docx`** (sha256 `8f26844328da3f54…5e74b668`, last saved
   2026-07-30). Checked below.
6. **Can an agent's "add it to the next payment" be honored without a memorandum?** Answered below from
   the statute's text.

### The Memorandum of Agreement checked against 651.154(b)

The vF form carries all eleven figures TX-P-0069 lists: (1) amount of premium increase (A), (2) down
payment on increase (B), (3) principal amount of increase (C = A − B), (4) finance charge on increase
(D), (5) additional balance due, (6) outstanding balance, (7) consolidated agreement balance, (8) APR on
increase, (9) revised schedule (number, amount, due day and first date), and (10) the late charge and
(11) the unearned finance charge method **by reference only** ("the same as set forth in the original
Premium Finance Agreement"). Signed by the insured and the agent, as 651.154(b) and BR-0030 have it; the
opening paragraph grants the authority PFA clause 4 describes. Findings:

- Items 10 and 11 by reference are the gap TX-I-0006 already records; counsel accepted the form
  (COUNSEL-TX-2026-08-04#1). Unchanged.
- That note and the schedule of policies print in 8 pt. The 10-point rule (TX-P-0081, §651.153) governs
  the PFA's 651.151-.152 disclosures, not the memorandum, so this is not a defect in law; but the note
  carries two of the eleven items, and TD-0027 is moving every PFA figure to 10 pt. Worth matching.
- The revised schedule has one "amount of each payment". Under loan B the consolidated payment is loan
  A's installment plus loan B's, and v4's cent rounding (counsel Q11) can make a last payment differ. The
  generated memorandum needs room for a different final payment, or a schedule table.
- The letterhead reads "Bridgeline Premium Finance" with physical address, PO Box, phone and email.
  §25.31(b) (TX-P-0099) wants the company's name preprinted; the form filed with the licence is headed
  XT IPF, LLC. Whether the dba alone suffices is a question for Tripp or counsel, not settled here.
- "Account Number" should be loan A's number (v4 D14); the schedule of policies should list the endorsed
  policy with the endorsement's premium, fees and taxes.

### "Add it to the next payment" without a memorandum

No, on the statute's text. When we pay the insurer the additional premium and the insured repays us
later, we are financing additional premium and amending the PFA. 25.49 (TX-P-0070) allows that only by
memorandum of agreement, if the PFA provides for it, or by the insured's signature on the amendment;
651.154(b) (TX-P-0069) makes the memorandum valid only if the eleven figures reach the insured in writing
before the first amended payment. Nothing in either exempts a small amount or a zero finance charge (item
4 is "the total amount of any finance charge", which can be zero). This is our reading of clear text, not
counsel's. What the law does allow is the same economics through the memorandum: a revised schedule that
puts the whole increase on one installment, provided the memorandum reaches the insured before that
installment's due date. v4 instead spreads loan B over loan A's remaining term (D5); which to offer is a
spec choice.

### Loan B against today's split payouts

Read 2026-12-13 against ipf-portal, ipf-borrower, ipf-servicing and bridgeline-close (scratch notes
`loanb-split.md`). Every split-payout table, function and job is keyed by agreement, outbox record or
application, and loan B has its own of each, so nothing blocks it. It must have its own application:
`agreements.application_id` is unique (migration 0245), and the draw queue would wait forever on loan A's
completed record if they shared one (`queue-disbursement.ts:80-106`). `write_disbursement_payouts`'s
rules make D9 automatic (payouts must sum to the draw), and the upload and paid-out rules are per
agreement, so loan A being paid out does not freeze loan B. What needs changing:

1. **Its own extraction.** Invoice policy links must point at loan B's extraction; the trigger refuses
   loan A's (BP009, migration 0284) and it would collide with loan A's live invoice. The spec should say
   `endorsed_policy_extraction_id` is never used by the payout layer.
2. **Commission and the payout confirmation.** Split pays commission from the extraction's
   `agent_commission_pct` (`payout-confirmation.ts:496-533`); with `PAYOUT_CONFIRMATION_MODE=enforce`,
   agreement creation refuses without a confirmation whose total and policies match the proposal, and
   the only route that records one needs the application at `field_confirmation`. The agency's
   self-serve request can collect the commission rate and confirmation in the same flow.
3. **Where the money checks live.** v4 puts the loan A re-check (D22) and the payout deadline in
   `queueDisbursementIfReady`, which since spec 2 only queues the warehouse draw. They belong in
   ipf-borrower's release gate. The extra split steps (invoice, build, payee verification, approval) also
   argue for re-checking v4's 14-day lead (D5).
4. **The down payment row.** A down payment on loan B made under loan A's login must be recorded on loan
   B's agreement and loan number; today `processOneTimePayment.ts:69` takes the agreement from the login
   loan, so loan B's gate would never open.
5. **Invoice numbers.** They are unique per billing company across all loans, and loan A's invoice stays
   live. A wholesaler that reuses the policy's original invoice number is refused, and an invoice that
   re-bills the whole policy is refused as higher than the agreement.
6. **Which loan number agencies and payees see.** The payout documents request asks the agent for a
   "binder" under loan B's number, and ACH addenda carry loan B's number, against v4 D10. v4's
   communications audit also predates the countersign and down-payment reminder schedulers.
7. **bridgeline-close and agency comp.** Spread amortization starts at the proposal's earliest policy
   effective date, and the agency comp offset holds any loan whose first payment is not that date plus a
   month (`offset.ts:181-195`). Loan B's proposal should carry F − 1 month as its effective date, with the
   endorsement date kept in `applications.endorsement_effective_date`, or both consumers learn loan B.

Stale in v4: migration 0254 (now 0317 or later), "outbox unique on agreement_id" (now the live-record
index), and no closed-record reason exists for D23's expiry.

## Scope

- **Starts:** an insurer issues a mid-term endorsement that increases premium (additional insured, added
  vehicle or location, rate reclassification, audit additional premium) on a policy financed under a live
  Bridgeline PFA.
- **Ends:** one of (a) the increase is financed: Memorandum of Agreement signed, disclosures delivered
  before the first amended payment, NLS updated, billing party paid, insured told the same day; (b) the
  insured or agent pays the increase outside the loan; (c) the insured declines and the endorsement is not
  financed (the insurer then bills the insured).
- **Left out:** paying an increase outright (a one-time payment rail is being built separately; Tripp,
  2026-12-13); decreases and mid-term return premium (TD-0021, LA-0035, workstream 4); return premium on
  cancellation (`views/stage-cancellation.md`; the Mac And Tac cancellation endorsement, BPF-7410346, is
  that flow); premium changes before the PFA is signed (BPF-5118578, below, and the Hobby 8620 thread of
  2026-11-20, which are origination); rewrites financed as a new loan (Maximus, 2026-12-09); adding a new
  policy, which the v4 spec makes a new PFA.

## Objectives

1. **Legal compliance.** An increase is financed only with the insured's consent, by Memorandum of
   Agreement (or the insured's signature), with the eleven figures in writing before the first amended
   payment, at a rate no higher than the ceiling for the larger amount, and the insured is told of the
   schedule change the same day. Success: every financed increase has a dated proof of the disclosures
   sent before the first amended due date.
2. **Financial protection.** Pay the billing party only the additional premium, never the consolidated
   total (the risk the June spec flagged first); keep the security interest; avoid the policy being
   cancelled for an unpaid endorsement (inference: an unpaid additional premium can lead the insurer to
   cancel, which hits our collateral). Success: payouts equal endorsement premium, books tie.
3. **Agency experience.** One way to ask, an answer within a day, no chasing. Agencies coming from Ascend
   expect "add it to the next payment" (IPG, 2026-10-27). Success: the agent can start it and knows the
   outcome.
4. **Insured experience.** One loan, one payment, the new figures before the first new payment, or a
   simple way to pay a small increase outright.

## Constraints

- **Law and rules**
  - TX-Q-0034: additional premium is financed only by memorandum of agreement with the eleven
    disclosures (TX-P-0069), or by the insured's signature (TX-P-0070); consolidation is at the insured's
    option and only if the PFA provides for it (TX-P-0068). Our PFA does: clause 4 "ADDITIONAL PREMIUM"
    (`ipf-portal/src/lib/services/ipfa-pdf/templates/pfa-2026-08-03.ts:127-128`).
  - TX-I-0006: our Memorandum of Agreement meets 651.154 and 25.49 (COUNSEL-TX-2026-08-04#1); known gap,
    the late charge and refund method are given only by reference to the PFA.
  - TX-P-0153: the form's format follows 651.154.
  - TX-Q-0057: an amendment never raises the rate above the ceiling for the larger amount.
  - TX-Q-0056 / TX-P-0134: finance charges on the increase run from the day we advance the additional
    premium.
  - TX-Q-0033, BR-0029, LA-0033: the insured is told of the schedule change the same day by email.
  - BR-0030 (decided 2026-12-10) and LA-0034: endorsements are financed by Memorandum of Agreement;
    LA-0034 is `build: manual`, `proof: none`.
  - TX-P-0137 (§25.8): an insurer that knows of our PFA must tell us whenever it tells the insured or
    agent of additional premium. It is a third-party duty that no requirement or rule in this corpus uses
    yet, and it only bites once the insurer has notice of the financing (the NOPFA, LA-0024, whose
    automatic mailing has been off since 2026-11-11 per ipf-portal's CLAUDE.md, BRI-572).
  - FORM-TX-MOA: the form is not in the corpus, so not checked against TX-Q-0034 (TD-0029). It exists in
    Dropbox (below).
  - BR-0032: whatever is signed or sent is kept four years after the final entry.
- **Systems**
  - NLS: the portal's client creates loans, posts TC 500 and changes statuses; it cannot modify a loan,
    add an advance or update collateral (`ipf-portal/src/lib/services/nls/nls-client/xml-builder.ts`;
    collateral never updated after origination, BRI-346). ipf-borrower's `postDisbursements` (TC 506/508)
    has no caller and refuses a second 506 (`ipf-borrower/src/lib/nls/client.ts:500-566`). The v4 spec
    tested a later `ADVANCEPRINCIPAL` on loan A in NLS test and rejected it (no precomputed interest, down
    payment lands in suspense).
  - Disbursement: one live outbox record per agreement (`ipf-portal/supabase/migrations/0284_spec2_payouts_expand.sql:149-157`),
    and the Payouts card refuses an invoice total above the agreement's (`TOTAL_HIGHER`,
    `payouts/actions.ts:593`, migration 0310), so an endorsement cannot be paid through today's payout
    path on the same agreement.
  - Reconciliation compares a post-signing binder to the extraction with a ±5% / ±$500 tolerance
    (`reconciliation/comparison.ts:89-134`): a small endorsement shown on a binder passes silently; a large
    one shows as a mismatch with no path to financing.
  - Intake and upload accept `documents.type = 'endorsement'`, but intake prices it as a fresh policy
    (`compute-intake-pricing.ts:230`), i.e. only as a new deal.
  - bridgeline-close books origination from TC 100/110 and knows no additional-advance code
    (`app/store.py:367`). Inference: a separate NLS loan books with today's rules; an advance on loan A
    would break the one-origination-per-loan assumptions in spread amortization and agency comp.
  - Money movement to insureds or a pay-in-full option is not offered (Tripp to an agency, 2026-09-23);
    the one-time payment rail agencies ask for is held up by money-transmission licensing (agency calls
    2026-09-11 and 2026-11-11, Granola).
- **Counterparties**
  - Wholesalers route endorsements and return-premium invoices to the retail agent, not to Bridgeline
    (QuoteWell, 2026-12-07 mail), and asked that NOPFAs go to their service address (2026-11-16).
  - Agencies used to Ascend expect the increase added to the next installment (IPG, 2026-10-27).
  - The Memorandum of Agreement is signed by the agent and the insured, so the agent must take part.
- **People and time**
  - Every case so far went to Tripp personally; none through a shared inbox.
  - The disclosures must arrive before the first amended due date; v4 sets the sign-by at
    F − 1 month − 7 business days and F at least 14 days after the MOA is sent.

## The workflow as practiced

The workflow has never run to completion. The steps below are split into what has happened (from the
two real requests) and what the rules require (never done). Confidence is labelled on each.

### What has happened

1. **The agent tells Tripp.** The retail agent emails Tripp directly when an endorsement is coming,
   sometimes before any document exists, and asks how to set it up. No insurer or wholesaler has ever
   told us of an additional premium. *Manual. High confidence* (Academia, 2026-10-26; Power
   Manufacturing, 2026-05-15; mail sweep found no insurer or wholesaler notice).
2. **Tripp flags it internally and asks for documents.** He forwards to Grant within minutes, tells the
   agent there is no portal path, and asks for the endorsement and the invoice. The agent sends both the
   next day. *Manual, Outlook. High confidence* (Academia, 2026-10-26 to 10-27).
3. **Finance or not.** Tripp asks the agent whether to finance it. The agent asks to add it to the next
   monthly payment. Tripp first agrees, then checks internally (with Grant and the contractor) whether a
   one-time charge on the next NLS installment is permissible and what documents are needed, and
   reverses within the hour: without a pay-in-full option the only route he saw was a 0% single-payment
   loan with a new document signed by agent and insured. *Manual. High confidence* (Academia,
   2026-10-27).
4. **The insured pays outside the loan.** The agent collects the increase plus surplus-lines tax through
   the wholesaler's own payment link (Ascend). Nothing is financed, NLS is untouched, no Memorandum of
   Agreement is prepared, and Bridgeline never contacts the insured or the insurer. Elapsed: about one
   business day. *Manual. High confidence* (Academia mail; `ipf-portal/docs/plans/2026-11-15-post-origination-audit.md:156`;
   data lane: no NLS or Modern Treasury change on BPF-8996381).
   - Variation, added policy: Tripp offered to "put together the docs"; the insured paid in full the
     same morning. A process call with the agency followed on 2026-05-18; its outcome is not recorded
     (Power Manufacturing).
5. **Afterwards.** The case was written into the v4 spec as "case 1" to inform self-serve design, and the
   reconciliation pass on that loan noted the endorsement had no portal path. *High confidence.*

### What the rules require (never done)

6. **Learn of the endorsement.** From the agent, the insurer (§25.8, TX-P-0137, once it has notice of
   the PFA) or a binder in reconciliation. *Rule clear; no process.*
7. **Offer the insured the choice** to finance the increase or pay it (TX-P-0068). *Rule clear.*
8. **Price the increase** at no more than the ceiling for the larger amount (TX-Q-0057), with finance
   charges running from the advance (TX-P-0134). v4: same end date as loan A, first payment F on one of
   loan A's dates, down payment from MEP plus earned share, agency and wholesaler spreads carried over,
   APR cap 17.9%. *Design only.*
9. **Memorandum of Agreement signed by agent and insured, and the eleven figures in writing before the
   first amended payment** (TX-P-0069, BR-0030, LA-0034). Form: the filed `Memorandum of Agreement_XT IPF.pdf`
   (Dropbox, Licensing/TX, 2026-06-16), or counsel's `Memorandum_of_Agreement_vF.docx` named in v4 and
   attached to BRI-221. *Rule decided; never executed.*
10. **Book it in NLS.** v4: a separate linked loan B at the insured's signature (TC 500 the same day),
    never an edit of loan A. *Design only; NLS write path not built.*
11. **Collect the down payment on the increase, then pay the billing party the additional premium only**
    (v4 D8, D9). *Design only; today's payout path cannot do it on the same agreement.*
12. **Tell the insured the same day** (BR-0029, LA-0033) and the agent; notify the insurer of the larger
    financed amount (v4 D16, a manual task within 30 days). *Rule decided; no email exists.*
13. **Service it as one loan to the insured** (one number, one debit plan, family-wide collections and
    payoff; v4 D10-D15). *Design only.*

## Cases traced

- **Academia Del Valle, BPF-8996381 (IPG retail, QuoteWell wholesale, Ascend processor).** 2026-10-22,
  binder uploaded with a carrier effective date four days later than ours (the carrier would not
  backdate). 10-26 16:44, agent emails Tripp that an additional-insured endorsement will raise the premium
  and asks how to finance it; 16:46 Tripp forwards to Grant ("figure out a manual fix"). 10-26 Aspen
  weekly sync mentions the endorsement in passing (Granola). 10-27 14:00 invoice and endorsement arrive;
  14:10 agent asks to add it to the next payment; 14:44 Tripp agrees; 14:49 he asks internally whether a
  one-time NLS charge is allowed; 15:06-15:19 he reverses and asks the agent to collect $78.67 ($75 plus
  $3.67 surplus-lines tax) by Ascend link; agent accepts. No NLS, Modern Treasury or portal change
  (data lane). Total about 23 hours. Left the documented path entirely: LA-0034 assumes ops finances it
  by hand; in practice the increase was pushed off platform because the amount was small and there is no
  way to take a one-time payment.
- **Power Manufacturing LLC (Securance), 2026-05-15.** 07:59 agent asks to add a general liability
  policy to the current agreement; Tripp offers to prepare documents; 11:27 the insured pays in full.
  About 3.5 hours. Shows the same reflex (pay outright) and the request for a process with the agency,
  whose outcome is unknown.
- **Nearest case, before signing: BPF-5118578.** A revised invoice uploaded 2026-11-18 carried a $150
  endorsement additional premium; it was folded into the $4,295 priced premium, signed 2026-11-23 and
  paid out 2026-11-30 (data lane). Shows the only way an endorsement has been financed: by catching it
  before the PFA is signed.

## Volumes and timings

- True mid-term additional-premium endorsements on financed policies: **1** in the window (October
  2026), about 1 in 50 loans so far (53 loans in `nls_loan_history`, 2026-04-22 to 2026-12-12; 48 joined
  to an agreement). Add-a-policy requests: 1 (May). Estimate, from mail; an endorsement the insured paid
  the insurer directly without telling the agent leaves no trace anywhere we can see.
- Financed onto a loan: **0** (data lane, all history: no note, installment or maturity increase in the
  NLS snapshots; no application with two signed agreements; no agreement with two disbursement records;
  Modern Treasury payouts equal the priced premium on all 37 loans checked, 272 orders 2026-03-19 to
  2026-12-11; no reconciliation binder above the financed premium). The only principal-balance increase
  (BPF-4232738, 2026-12-09) looks like a reversed payment, not an add-on.
- Time from notice to resolution: about one business day (Academia) and 3.5 hours (Power
  Manufacturing). Time to finance: never measured, never happened.
- Expect more: the book is growing, agencies report audit and endorsement premium as routine, and
  `is_auditable` policies are flagged at origination with nothing acting on them later.

## Variations and edge cases

- **Small increase** (Academia, $78.67): the cost of an MOA, a new loan and a payout dwarfs the
  amount; pushed to pay outright. v4 D19 sets no minimum.
- **New policy rather than an endorsement** (Power Manufacturing): v4 D3 makes it a new PFA.
- **Endorsement effective before our first payment / caught before signing** (BPF-5118578): handled by
  repricing at origination.
- **Audit additional premium:** agencies want a one-time payment for it (2026-09-11, 2026-11-11); no case
  financed.
- **Decrease after funding** (Blue Prairie, BPF-2090004, July: broker fee fell about $31 after we wired):
  return premium flow, not this one; resolution not visible.
- **Cancellation endorsement** (Mac And Tac, BPF-7410346): cancellation flow.
- **Not seen yet:** an increase on a delinquent loan or one in NOITC (v4 D22 refuses); an increase large
  enough to change the agency's split payout; a split-payout loan's endorsement billed by a different
  billing company; the insured declining.

## Pain points

- **We find out by accident.** Notice depends on the agent emailing Tripp; wholesalers send endorsements
  to the agent; reconciliation's tolerance hides small ones; the insurer-notice duty is not used and the
  NOPFA mailing that would trigger it is off. Frequency: every case.
- **No way to take a one-time payment.** It turned the one case into an off-platform collection by the
  wholesaler, and agencies ask for it on calls. Blocked on money-transmission licensing.
- **Depends on one person.** Tripp handled every case personally; there is no SOP, no shared-inbox
  route, no tracker.
- **Agency expectation mismatch.** Ascend-trained agencies expect "add it to the next payment", which our
  law and forms do not allow without a Memorandum of Agreement and disclosures.
- **Design drift.** v4 was written before split payouts (spec 2) shipped; the contractor asked on
  2026-11-29 whether it is now out of date, with no reply found.

## What exists today

- **Automated:** nothing.
- **Built, related:** PFA clause 4 providing for amendment by Memorandum of Agreement; the
  `endorsement` document type and extraction of endorsement form lists (not a workflow); post-signing
  reconciliation with a tolerance; `is_auditable` flag at origination.
- **Built but would refuse it:** one live disbursement record per agreement; the Payouts card's
  `TOTAL_HIGHER` rule; `postDisbursements` idempotency (dead code).
- **Designed, not built:** `ipf-portal/docs/plans/2026-10-26-additional-premium-endorsements.md`, draft
  spec v4 (2026-10-28), merged as docs only in ipf-portal PR #508 (2026-11-29). Linked NLS loan B, ops
  entry form in v1, `brokerage_settings.features.endorsements` flag, migration numbered 0254 (that number
  is held by unrelated open PR #397, so it is stale), servicing family map, six new communications.
  Open in the spec: an NLS reference field for loan A's number, counsel items Q8, Q10, Q11, autopay scope
  on a return. Superseded: Dropbox `Additional_Premium_Spec.md` (2026-06-08), BRI-221 (closed as
  duplicate 2026-11-24). Backlog: BRI-159 (endorsement extraction), BRI-431 (in-force pricing).
- **Forms:** filed `Memorandum of Agreement_XT IPF.pdf` (Dropbox, Licensing/TX, 2026-06-16);
  `Memorandum_of_Agreement_vF.docx` on BRI-221 (2026-06-08); an endorsement version of the pricing model
  (`Bridgeline Pricing Model_2026.06.08_Endorsement.xlsm`). Earlier law-firm drafts exist (Mitchell
  Williams, 2025-08-17; privileged, not opened). Outside counsel review of the form: WBD, 2026-07-30 and
  2026-08-04 (cited only).
- **Skills:** none covers endorsements. `manual-disbursement` and `payout-statements` are the nearest
  runbooks for paying a loan B by hand; `nls-test` documents `ADVANCEPRINCIPAL`.

## Contradictions

- **LA-0034 vs practice.** The corpus says "manual: ops by hand". In practice no one has ever financed an
  endorsement by hand; the one case was declined and collected off platform. "Manual" here means "not
  done".
- **BRI-626 vs code.** Linear shows Done (2026-11-29); only the spec merged. Nothing is built.
- **v4 spec vs split payouts.** v4 predates spec 2. Checked 2026-12-13: loan B fits, with the seven
  changes listed under "Loan B against today's split payouts".
- **Agency expectation vs Texas law.** Agencies ask to add the increase to the next installment. Under
  TX-Q-0034 a financed increase needs a Memorandum of Agreement with the eleven disclosures or the
  insured's signature; Tripp's instinct on 2026-10-27 (a new signed document) matches the rule.
- **Who signs the memorandum.** PFA clause 4 says the lender furnishes a Memorandum of Agreement; 651.154,
  BR-0030 and the filed form have the agent and the insured sign it. Probably consistent (we prepare it,
  they sign), but worth one line in the spec.
- **§25.8 vs how notice really flows.** The law has insurers tell us; in practice the wholesaler tells
  the agent and the agent may tell Tripp. Nothing in the corpus or code relies on, or checks, the
  insurer's notice.
- **The corpus's form record vs Dropbox.** FORM-TX-MOA says no file is in the corpus; the filed form and
  a vF draft exist in Dropbox and Linear (TD-0029 can be closed by bringing them in).

## Open questions for the spec

Questions 1 to 6 of the first draft were answered by Tripp on 2026-12-13 (above). What remains:

1. **What does the agency's self-serve request collect?** The endorsement document and invoice, the
   policy it amends, the commission rate (split payouts need it), the payout confirmation, the insured's
   choice to finance. And does it extract the endorsement (BRI-159) or take typed figures? Who: Tripp.
2. **Spread over the remaining term, or on the next installment?** Both are lawful through the
   memorandum; v4 spreads it (D5). Offer one, or let the agency choose? Who: Tripp.
3. **Who tells the insurer of the larger financed amount, and how?** v4 D16 is a manual task within 30
   days; the NOPFA pipeline is off. Who: Tripp, ops.
4. **What happens if the insured declines or never signs?** The insurer bills the insured; do we watch
   for a cancellation for non-payment of the endorsement that would hit our collateral? Who: Tripp.
5. **Memorandum touch-ups:** 10-point type for the note, a final-payment line, and whether the letterhead
   needs "XT IPF, LLC" (§25.31(b)). Who: Tripp, counsel on the name.
6. **The seven loan B changes above,** chiefly the payout confirmation path for a self-serve request and
   loan B's effective date for bridgeline-close. Who: Tripp, Adam.
7. **The open v4 items:** an NLS reference field for loan A's number, counsel Q8, Q10, Q11, autopay scope
   on a return. Who: Tripp, ops for NLS, counsel.

## Evidence log

- **Corpus:** read TX-Q-0033/0034/0056/0057, TX-P-0067 to 0070, 0132 to 0137, 0153, TX-I-0006,
  BR-0029, BR-0030, LA-0033 to LA-0035, FORM-TX-MOA, TD-0020, TD-0029, workstream 3. TX-P-0137 found
  uncited by any requirement.
- **Mail:** three Graph sweeps from 2026-03-01 over 24 mailboxes plus the four shared inboxes (strict
  and loose; ~420 hits, mostly noise); 8 threads read in full. Found the Academia and Power Manufacturing
  requests and adjacent cases. No Memorandum of Agreement sent to any agency or insured; the only MOA
  thread is with counsel. Attachments not opened.
- **Dropbox:** found the June spec, the filed MOA form, the endorsement pricing workbook, law-firm drafts
  (not opened), a cancellation endorsement in BPF-7410346's folder. No loan folder holds an
  additional-premium endorsement or an MOA.
- **Granola:** Aspen sync 2026-10-26 (passing mention), agency calls 2026-09-11 and 2026-11-11 (one-time
  payment requests), an outside PFC call 2026-09-30 (servicing as the backbone). No decisions on
  endorsements beyond Tripp's priority order.
- **Slack / Linear / Notion:** Tripp's priority note 2026-10-28; BRI-626 (Done by PR, unbuilt), BRI-221
  (duplicate), BRI-159, BRI-431; the contractor's unanswered 2026-11-29 question. No Notion SOP.
- **Code and plans:** v4 spec and its history (branch never merged; docs-only PR #508); greps across all
  repos for the spec's columns, flag and generators (0 hits); the refusing constraints listed above.
- **Data:** Supabase SELECT queries over `nls_loan_history`, `agreements`, `disbursement_outbox`,
  `reconciliation_records`, `documents`, `extractions`, `activities`, email and communication tables, all
  history: zero financed increases (queries kept in the scratch notes). Modern Treasury: 272 orders, zero
  endorsement payouts. NLS production not reached.
- **Skills:** none covers the workflow; nearest are `manual-disbursement`, `payout-statements`,
  `nls-test`.
