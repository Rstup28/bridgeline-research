# Business rules: servicing stage

## BR-0029 Every change to what the insured owes or when is told to the insured by email the same day

```yaml
requirements: {TX: [TX-Q-0033]}
trigger: legal_deadline
priorities:
  legal: 25.48 says promptly; same day is easy to prove.
  financial: An insured who knows the balance pays it.
  agency: Copied where the change came from the agency (an endorsement).
  insured: No surprises on the next statement.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Rely on the next billing statement. Weaker; a statement can be weeks away.
```

Decided by Tripp 2026-12-13. The changes: a late charge (the T+11 email), a returned or reversed payment
(the failed-payment email), a refund credit or overpayment refund, and any schedule change made by hand in
NLS. The two that matter most, in Tripp's words, are endorsements (BR-0030), which raise the balance, and
mid-term return premium, the opposite: the insurer returns premium on a live loan (an audit, a coverage
reduction) and the balance falls. Both need a flow of their own (TD-0020, TD-0021).

## BR-0030 An endorsement is financed by Memorandum of Agreement, with the eleven disclosures sent before the first amended payment

```yaml
requirements:
  TX: [TX-Q-0034, TX-Q-0056, TX-Q-0057]
interpretations: [TX-I-0006]
trigger: legal_deadline
priorities: {legal: The disclosures before the first amended payment are what make the memorandum valid.,
  financial: Keeps the increase on the existing loan and its collateral., agency: The agent signs the
    memorandum with the insured., insured: 'Chooses whether to add the increase, and sees the new figures
    before paying them.'}
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives: [A new PFA for each endorsement. Heavier for the agent and the insured.]
```

Settled T11. The consolidation is at the insured's option. The form's late-charge and refund-method
items are given only by reference (TX-I-0006); worth fixing when the spec is updated.

## BR-0031 Origination and credit decisions stay at XT IPF; billing and collecting may be done by an affiliate under XT IPF's responsibility

```yaml
requirements: {TX: [TX-Q-0035]}
interpretations: [TX-I-0007]
trigger: legal_deadline
priorities:
  legal: Keeps the licensing exemption for the lender (651.051(b)) and keeps an unlicensed affiliate out of "transacting" premium finance.
  financial: Lets the receivables sit with the borrowing entity under the credit facility.
  agency: No change; the agency deals with Bridgeline either way.
  insured: Payments keep going to the same place; no notice of assignment needed while they do (651.163).
constraints: []
decider: Tripp
status: proposed
deferred_to: entity structure workstream
privileged: true
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - All activity in XT IPF. Simplest; no outsourcing.
```

Drawn only from counsel's email of 2026-09-01 (COUNSEL-TX-2026-09-01#1), the one piece of that work in
this corpus. The month of research since, and its nuance, are not here. Deferred by Tripp on 2026-12-13
until the structure is settled; this record is then rewritten from that work.

## BR-0032 Nothing about a live loan is deleted; records are kept at least four years after its final entry

```yaml
requirements:
  TX: [TX-Q-0036, TX-Q-0054]
trigger: legal_deadline
priorities: {legal: Four years after the final entry; an examiner can ask for any of it., financial: The
    records are also the lender audit's evidence., agency: Neutral., insured: Neutral.}
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: [Delete after four years. Possible later; no need to build it now.]
```

Covers the database, NLS, the signed PFA and audit trail (settled C17), mailed notices and their proof,
and Dropbox. The only automatic deletion today is test data (ipf-portal `purge_test_data`), which never
touches a live row.

## BR-0033 A change of mailing address is mailed to TDI and every insured of record at least 15 days ahead

```yaml
requirements: {TX: [TX-Q-0037]}
trigger: legal_deadline
priorities:
  legal: 25.27, in addition to the licence filing.
  financial: Payments keep arriving.
  agency: Neutral.
  insured: Knows where to send mail.
constraints: []
decider: Tripp
decided: 2026-12-11
effective: {from: 2026-12-11, applies_to_loans: all}
alternatives:
  - A letter to TDI only. Counsel's first answer (COUNSEL-TX-2026-01-07#7); 25.27 also requires the insureds.
```

Settled Q-T7: the P.O. box move was done this way, with insureds notified 15 days ahead.

## BR-0076 Cash we collected by mistake is credited to the next installments in order, under 25.56(a)

```yaml
requirements:
  TX: [TX-Q-0058, TX-Q-0033]
trigger: financial_exposure
priorities:
  legal: Leans on 25.56(a), "Any amount found to be due an insured may be credited to the next payment(s) on the account of the insured", with written notice of the date and amount of the next payment due after the credit. No interest credit is required, and none is due, since the amount was never financed.
  financial: The credit goes where the money was wrongly taken, the next bills, without a schedule rebuild. A payment holiday is acceptable here because we received the cash early.
  agency: The client sees lower next bills.
  insured: Gets back what we collected by mistake in the very next payments, first, then second, and so on.
constraints:
  - "covers cash the insured paid that was not due: a fee charged by mistake and paid, and an installment paid or billed at the old amount after a credit under BR-0062, BR-0075 or BR-0078 took effect"
  - "the credit E is applied to the next installment; any rest to the installment after it, and so on in order, never to the final installments"
  - "a credit larger than everything still owed pays the loan off, and the rest is refunded by ACH within 20 days, none under $1 (BR-0064); so is a credit found after the loan has ended"
  - "not built until autopay is fixed (TD-0043); until then a credit on an autopay loan is held for Tripp"
decider: Tripp
decided: 2026-12-15
questions: [OQ-0027]
effective: {from: 2026-12-15, applies_to_loans: all}
alternatives:
  - BR-0061 as decided 2026-12-14 (one NLS PAYMENT; anything beyond the next installment goes to the final installments, as BR-0060's partial prepayment). Rejected for the order; the rest of it stands.
  - BR-0078's method. Rejected; these amounts are not part of the amount financed and carry no finance charge.
  - Refund the cash by ACH while the loan is live (BR-0054's note). Rejected; the insured still owes us, and 25.56(a) lets us credit it.
```

Proposed by Tripp, 2026-12-15, to replace BR-0061: "when we update BR-0061, note that it leans on
25.56(a)"; and "if we genuinely collected more from the insured than we should've, we should just apply the
credit to the next installments (first, then second, etc) rather than first than last (as the partial
prepayment handles this)". Revised the same day (the decision tree's calls 1, 4, 5 and 10): "If the error was an
overcharge was collected from the borrower, we should credit against the next payment(s) pursuant to 25.56(a). any
payment holiday is acceptable because we received the cash early (this is effectively beneficial for us)". It
superseded BR-0061 on 2026-12-15.

**What it covers.** Cash the insured paid that was not due, while the loan is live: a late fee or NSF fee charged by
mistake and paid, a figure we entered wrong that did not change the amount financed, and the difference on
installments paid or billed at the old amount because a lower installment under BR-0078 took effect before we
posted it (BPF-2090044: $18.35 of a $33.03 credit). A reduction in what we financed, return premium included, is
BR-0078. Not the insured's own extra payment (BR-0060), not money paid to an insured by mistake (BR-0079).

**How it posts.** Not yet known. BR-0061's tested posting (one NLS PAYMENT, `procedures/nls-payments.md`) lowers
the next bill for a credit up to one installment, which is the same result here; above one installment NLS sends
the rest to principal, taking off the final installments, which is not this rule. Crediting the following
installments in order needs a different posting that has not been tested (TD-0040). Until it is, a credit of one
installment or more goes to Tripp.

**What else follows.**
- The insured gets written notice of the date and amount of the next payment due after the credit (25.56(a)), the
  same day (BR-0029). When the credit comes with a BR-0078 credit, one notice carries both.
- Autopay must be fixed first (TD-0043): today a credit through the subscription's pending credit turns into
  pay-ahead or a second NLS posting (TD-0037).

Decided by Tripp, 2026-12-15: "okay signed off on all of these".

## BR-0078 Anything that lowers what we financed is credited by one formula: every remaining installment is lowered at the PFA's APR, and a credit that leaves nothing owed pays the loan off

```yaml
requirements:
  TX: [TX-Q-0056, TX-Q-0014, TX-Q-0015, TX-Q-0033]
interpretations: [TX-I-0013]
questions: [OQ-0024, OQ-0026, OQ-0028]
trigger: financial_exposure
priorities:
  legal: 25.50(2) and 25.52, read through TX-I-0013. A premium decrease is credited with a finance charge credit at the same rate and a revised schedule of smaller payments (TX-P-0158), effective when the return premium is received (TX-P-0132, TX-P-0134), with notice of the decrease, its effective date and the method (TX-P-0159). Day 0, when the premium was never paid out, is earlier than 25.50's date and in the insured's favour. Taking the reduction off as of the last installment date stops the finance charge on it no later than 25.53 requires (TX-Q-0014), and when it pays the loan off the refund credit is at least 342.351's. A surplus goes back within 20 days (TX-Q-0015).
  financial: One formula and one NLS posting for every case, whether or not a balance is left. No payment holiday on money still out; the finance charge earned before the effective date is kept, because we advanced that money. Interest is recalculated at the contract rate, never above it (25.51).
  agency: The client's monthly payment comes down; agency compensation stays fixed at signing (OQ-0026). On a lower binder found before payout, the agency or billing party is paid the bound amount.
  insured: Pays less every month from the effective date, and where the premium was never paid out ends where a correct PFA would have put them. Where it was, the insured keeps paying interest on the overcharge until the money comes back, a matter between them and the agency or carrier.
constraints:
  - "R = the amount by which what we financed goes down: return premium from an insurer (an audit, an endorsement, one policy of several cancelled), or an overcharge in the amount financed (premium, taxes or fees), the whole of it credited through the schedule, the down payment's share included"
  - "new installment = current installment - PMT(APR / 12, k, R), rounded to the cent, the balance taken as of the last installment date (the loan's start before the first); finance charge credit C = k x (current installment - new installment) - R"
  - "k = installments on the PFA schedule due after the effective date"
  - "effective date: the day the money is received, from the insurer or from the agency or billing party; an overcharge found before the premium is paid out is effective at day 0, k the full term"
  - "an installment due after the effective date but paid or billed at the old amount: the difference is credited to the next payments (BR-0076, 25.56(a))"
  - "a new installment at or below zero: the loan is paid off, and whatever R leaves over the balance is refunded by ACH within 20 days of receipt (BR-0063)"
  - "one written notice the same day (BR-0029): the decrease, the finance charge credit, the effective date, the method, the revised schedule, and the date and amount of the next payment"
  - "not built, and not posted on an autopay loan, until autopay is fixed (TD-0043)"
  - "a loan already cancelled for non-payment or by the insured (accelerated) is not covered (OQ-0028)"
decider: Tripp
decided: 2026-12-15
effective: {from: 2026-12-15, applies_to_loans: all}
alternatives:
  - Keep BR-0062 and BR-0075 as two rules, a return that covers the payoff being a Rule of 78s payoff (BR-0026). Rejected; whether a balance is left depends on which method is used, so the choice is circular, and one method is simpler.
  - 25.56(b) for an overcharge (the final installments, with the proportionate interest originally charged). Rejected; the credit sits at the end of the loan.
  - 25.56(a) for an overcharge (the next payments). Rejected; a payment holiday on money we still have out.
  - The day we were notified as the effective date when the premium was never paid out. Rejected; we advanced nothing, so the insured pays no interest on it.
  - Split the down payment's share of an overcharge out to a next-payment credit. Rejected; nothing requires it, and the schedule credit already covers the whole overcharge.
```

Proposed 2026-12-15, from the decision tree for money owed to the insured (calls 1, 2, 3, 6, 8 and 9), replacing
BR-0062 and BR-0075 from 2026-12-15. Tripp, 2026-12-15, on an overcharge: "we should argue that 25.50 applies and we calculate
the credit as discussed earlier in this thread. the insured doesn't get back the interest they paid on that
overcharge, but that's something they can hash out with the agency or carrier; we extended that money. and if the
funds haven't been disbursed yet, then we treat the date we were notified as the date we received the return
premium"; then, on that last point, "keep day 0". On a credit that pays the loan off: "I don't want to have two
different calculation methodologies depending on whether there's a residual balance ... I want to always take
BR-0062's formulas ... if the calculated credit is <= $0, the loan is paid off and any refund is processed within
the 20-day window". On autopay: "we need to fix autopay separately, flag that as a prerequisite for implementing any
of this refund / return premium logic".

**What it covers.** Every reduction in what a live PFA finances: return premium from an insurer on a loan that stays
live, and an overcharge in the amount financed (a binder bound for less than the quote we financed, a premium, tax or
fee calculated wrong, an agency or billing party paid more than the bound premium). Not cash the insured paid that was
not due (BR-0076), not the insured's own extra payment (BR-0060), not money paid to an insured by mistake (BR-0054),
not a loan already cancelled (OQ-0028).

**The effective date and k.**
- *Return premium, or an overcharge the agency or billing party pays back*: the day the money is received; k counts
  the installments scheduled after it (BR-0062's less aggressive count). BPF-2090044: $31.47 back from the agency on
  7/29, 9 installments after it, each lower by $3.67, finance charge credit $1.56.
- *An overcharge found before the premium is paid out*: day 0, k the full term; the payout goes out at the bound
  amount (on a gross loan, TD-0041). If installments have come due, the difference on them is BR-0076's.
- *Paid out and not yet returned*: nothing is credited yet (OQ-0024).

**Installments already paid or billed.** The count runs from the effective date, so an installment due after it but
paid or billed at the old amount is short by the difference. That difference is cash we hold early, credited to the
next payments under BR-0076. On BPF-2090044 that is 5 installments (8/17 to 12/17) x $3.67 = $18.35.

**When it pays the loan off.** The same formula decides it: a new installment at or below zero means R covers the
balance at the PFA's rate, the loan is paid off, and the rest is refunded within 20 days of receipt (BR-0063). That
balance is never above the Rule of 78s payoff, so the insured gets at least 342.351's refund credit, and 25.53's stop
is met. A payoff the insured makes in cash stays BR-0026. This replaces BR-0062's "a return that covers the payoff is a
payoff (BR-0026)".

**How it posts.** As BR-0062 (`procedures/nls-return-premium.md`): TC 220 (R), TC 308 (C) and the new installment
as PaymentAmount, effective the effective date. Not yet tested: day 0 and a date months back (TD-0039), and the
payoff case, which needs NLS's own Rule of 78s payoff reduced to the formula's figure (TD-0044). Every NLS change is
pressure-tested first (TD-0021). NLS's later refund of unearned interest after such a posting is too low (TD-0034).

**Known risks, recorded to handle as they come up.**
- The reading that 25.50 covers our own overcharges and financed taxes and fees is ours, not counsel's (TX-I-0013).
- Paid out, the insured pays interest on the overcharge until the money comes back; an insured may complain.
- An agency that never pays back (OQ-0024); a loan already cancelled (OQ-0028).
- A difference on installments already paid of one installment or more needs TD-0040's posting.
- Nothing ships until autopay is fixed (TD-0043).

Decided by Tripp, 2026-12-15: "okay signed off on all of these".
