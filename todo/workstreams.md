# Servicing workstreams

Four flows that, once built, take most of the day-to-day servicing load off Tripp. Each gets its own
design session. This file gives each session its starting point: the question, the records that
constrain the answer, what exists in code today and where the earlier design work lives.

Ranked by Tripp, 2026-12-13. Texas only for now; Florida's records come later and are never copied
from Texas (L14).

How to use a brief: read `CLAUDE.md`, then every record listed (grep `^## <ID>`), then the product
docs named. Decided records are constraints. Proposed records and open questions are drafts to settle
with Tripp. When the design changes what a loan or the company does, update the corpus in the same
work (see `CLAUDE.md`, "Designing a servicing workflow").

## 1. Origination and disbursement

**The question.** A scalable way to get from a signed PFA to premium paid to the right party: collect
the binder and/or invoice for each policy, reconcile them against what was financed, flag the
discrepancies that matter and drop the rest, confirm payment instructions, create the payee in Modern
Treasury, create the payment orders. Two things make it hard: the pieces arrive at different times,
and what is needed depends on whether the agency is paid gross or split.

**Law and rules that constrain it**
- Payout: BR-0057 (pay the billing party, which may be the insurer, or another payee when asked; replaces
  BR-0023), BR-0024 and LA-0029 (the
  financing statement with each payout), BR-0025, LA-0026 and LA-0027 (paid within five working days
  of acceptance; delay notice), DEC-0011, LA-0028 and TD-0015 (alert after one business day of
  waiting), OQ-0009 (what counts as "processing" under TAC 25.44).
- County mutuals: BR-0022, LA-0025, TD-0014, OQ-0001, TD-0018.
- Notice: BR-0021 and DEC-0010 (NOPFA at funding naming every payee; workstream 2 owns the notice
  itself, this one owns knowing the payees).
- The PFA before funding: BR-0037 and OQ-0018 (policy number to follow), BR-0040 (no change after
  sending), BR-0046, DEC-0013 and TD-0023 (day-30 void and reprice), BR-0047, OQ-0020 and TD-0025
  (deadlines tied to the policy start date; a separate eligibility workstream).
- Stage views: `views/stage-origination.md`, `views/stage-funding.md`.

**What exists.** Spec 2 split payouts are built through Phase 2 PR 3 in ipf-portal and ipf-borrower:
the release gate, the payouts sweeper, the Payouts card, agency invoice upload and AI reading. See
the ipf-borrower CLAUDE.md, "Disbursement / Flow-of-Funds", and the ipf-portal CLAUDE.md row
"Payments / disbursement / flow-of-funds".

**Earlier design work (ipf-portal `docs/plans/`)**
- `2026-11-16-spec-2-split-payouts-brief.md`
- `2026-11-16-spec-3-payout-emails-brief.md`
- `2026-11-20-spec-2-phase-1-plan.md`
- `2026-12-09-spec-2-phase-2-decisions.md`
- `2026-12-09-spec-2-phase-2-pr2-plan.md`
- `2026-12-10-spec-2-phase-2-pr3-plan.md`
- `2026-11-15-post-origination-audit.md`
- `docs/flow-of-funds-architecture-spec.md`

## 2. NOPFA generation and delivery

**The question.** Revisit how the Notice of Premium Finance Agreement is generated, addressed and
mailed now that there are many more loans behind it. Includes the emails to the surplus-lines filer
and intermediaries, the Dropbox files, and the mail vendor.

**Law and rules that constrain it**
- TX-Q-0024 (every insurer, at its own address, told who was paid) and TX-Q-0025 (within 30 days of
  signing); TX-I-0004 (send it or a like statement with any premium we remit).
- BR-0021, DEC-0010, LA-0024 (as read, 0 of 35 live loans had a NOPFA mailed by the pipeline).
- FORM-TX-NOPFA: does not meet TX-Q-0024, because the payee printed is always the brokerage.
- Open work: TD-0011 (find hand-mailed NOPFAs in Dropbox), TD-0012 (get the held ones mailed),
  TD-0013 (request at funding, no wait for policy numbers, every payee), TD-0005 (Certificate of
  Mailing research).
- County mutuals are notified directly: BR-0022.
- `views/mail-requirements.md` lists every mailed item and what proof each needs.

**What exists.** The physical mail pipeline is live, but the `mail.nopfa` flag is off and must stay
off until this workstream decides otherwise. Schema and the request producer are in ipf-portal
(`docs/physical-mail-pipeline.md`, `docs/03_NOPFA_Generation_Delivery.md`, `requestNopfaMail`); the
generator and the LetterStream consumer are in ipf-servicing (`_shared/pdf/`,
`docs/Letterstream_api_docs.md`). The `bridgeline-nopfa` skill generates a NOPFA and its cover
emails by hand.

## 3. Amendment and endorsement

**The question.** A self-serve way, in the admin portal, to finance an endorsement (additional
premium) on a live loan, bringing the earlier specs up to date.

**Law and rules that constrain it**
- TX-Q-0034 (additional premium only by Memorandum of Agreement with the eleven disclosures, or by the
  insured's signature), TX-Q-0057 (an amendment never raises the rate above the ceiling for the larger
  amount), TX-I-0006 (our MOA meets 651.154 and 25.49).
- BR-0030 and LA-0034 (the MOA, disclosures before the first amended payment), BR-0029 (every change
  to what the insured owes is emailed the same day).
- FORM-TX-MOA: not checked; no file in the corpus yet (TD-0029).
- TD-0020 is the development item.

**Earlier design work.** ipf-portal `docs/plans/2026-10-26-additional-premium-endorsements.md` (draft
spec v4, 2026-10-28: ops enters the endorsement in v1; one loan to the insured, booked in NLS as a
separate linked loan). It supersedes the older Dropbox `Additional_Premium_Spec.md`.

## 4. Return premium

Split by cause (Tripp, 2026-12-14), one workflow each:

- **Overcharge**: our own error in the insured's favour. An overcharge in the amount financed: BR-0078 (decided
  2026-12-15, one formula with return premium; posting TD-0039). Cash collected by mistake: BR-0076 (decided
  2026-12-15: the next installments in order; posting TD-0040). Autopay first (TD-0043).
- **Endorsement**: a mid-term reduction, or one policy of several cancelled. BR-0062 (below), and workstream 3
  for additional premium.
- **Voluntary cancellation**: the insured cancels every policy. Proposed by Tripp 2026-12-14 with an early
  payoff offer, `workflows/voluntary-cancellation/map.md`; run by hand on BPF-7410346 first (TD-0038).
- **Cancellation for non-payment**: our own notices, `views/stage-cancellation.md`. A separate workflow.

The rest of this section is the endorsement case.

**The question.** What happens when an insurer returns premium on a live loan (a mid-term reduction,
not a cancellation). Simpler than it first looked: the method is decided.

**Law and rules that constrain it**
- TX-Q-0056 (credit the decrease when the return premium arrives, as a current payment or with a
  finance charge credit; the change counts for finance charges from that day).
- BR-0078 (decided 2026-12-15, superseding BR-0062 and BR-0075: every reduction in what we financed lowers every
  remaining installment, new installment = current installment - PMT(APR / 12, k, R) with k the installments
  scheduled after the day received, and a credit that leaves nothing owed pays the loan off; TC 220 + TC 308 + PaymentAmount, `procedures/nls-return-premium.md`; answers OQ-0022) and BR-0060
  (an insured's partial prepayment pays the next installment, then the final ones; a plain NLS PAYMENT); OQ-0023
  (answered: an overcharge follows BR-0061; since 2026-12-15 an overcharge in the amount financed follows BR-0078 and cash collected by mistake BR-0076, which replaced BR-0061). TD-0043 (autopay first). TD-0033 (notice, schedule, autopay), TD-0034 (refund after early end),
  TD-0035 (APR check). LA-0035, BR-0029 (the insured is told the same day).
- TX-P-0137: an insurer that knows of our PFA must tell us of any return premium.
- TD-0021 is the development item.
- Not this flow: return premium after cancellation (DEC-0004, TX-Q-0010, TX-Q-0013) and refunds of a
  surplus (BR-0063, BR-0064, DEC-0005, DEC-0017); see `views/stage-cancellation.md` and
  `views/stage-payoff-refund.md`.
