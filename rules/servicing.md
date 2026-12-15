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

## BR-0059 Return premium on a live loan always erases the final installments, with a finance charge credit for the returned amount

```yaml
requirements:
  TX: [TX-Q-0056, TX-Q-0033]
trigger: financial_exposure
priorities:
  legal: Method (2) of 25.50 (credit to the final maturing installments with a finance charge credit), the method 25.56(b) also names. Effective the day received (25.52). The insured is told the amount, the date and the method (25.50(3)).
  financial: The insured keeps paying the same installment, so a return never turns into skipped months followed by a tail to collect. Interest is precomputed (Rule of 78s), so the finance charge credit is a separate posting, not a side effect of lowering principal.
  agency: The client's monthly payment does not change; the loan ends sooner.
  insured: Same payment, fewer of them, and the interest on the returned premium is taken off.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, to: 2026-12-14, applies_to_loans: all}
superseded_by: BR-0062
alternatives:
  - Under one installment, lower the next installment (BR-0058). Rejected; one method for every return is simpler to build and to explain.
  - Credit the next payments as a current payment (25.50(1), BR-0053). Rejected; a large return means skipped months then a tail.
```

Tripp, 2026-12-13: "On return premium, we should always use method 2 and apply the return to the final
installments."

Superseded on 2026-12-14 by BR-0062: return premium now lowers every remaining installment, with the
credit recalculated at the PFA's APR. The XML below also used the wrong interest code: TC 222 makes the
interest balance negative; the finance charge credit is TC 308.

**What it covers.** Return premium an insurer sends on a loan that stays live: an audit, a coverage
reduction, a policy cancelled while others stay in force. Not a return that covers the whole payoff (that is
a payoff, and any surplus is refunded under BR-0009 and BR-0027), not money paid by mistake (BR-0054), and not
the insured's own extra payment (BR-0060). An error in the insured's favour that we find is BR-0061.

**How it posts in NLS** (tested in NLS test 2026-12-13, loans RPTEST-20261213-1 to -6). One commit block,
effective the day the return arrives:

    <TRANSACTIONS>
      <TRANSACTIONCODE TransactionCode="220" LoanNumber="{loan}" EffectiveDate="{MM/DD/YYYY}" Amount="{R}" PaymentMethodReference="{ref}-principal" />
      <TRANSACTIONCODE TransactionCode="222" LoanNumber="{loan}" EffectiveDate="{MM/DD/YYYY}" Amount="{C}" PaymentMethodReference="{ref}-interest" />
    </TRANSACTIONS>

TC 220 (principal reduction) takes the return R off principal; the next due date and installment do not move,
and the final installments drop off. TC 222 (interest reduction) takes off the finance charge credit C.
PaymentMethodReference is stored and is the idempotency key, as for payments. Each posting is reversed with
its own REVERSEPAYMENT. How C is computed is OQ-0022. The build must also:
- send a return of R at or above the payoff amount to the payoff flow (NLS accepted a TC 220 above principal
  and left principal negative);
- cap C at the unearned interest still on the loan;
- cap the next billing at the payoff (NLS kept billing the full installment when the payoff was lower);
- update the projected maturity shown to the insured (NLS did not change Curr_Maturity_Date);
- tell autopay nothing: the debit stays the full installment until the last, smaller one.

## BR-0061 An error in the insured's favour found on a loan is credited to the next payments as an NLS PAYMENT

```yaml
requirements:
  TX: [TX-Q-0058, TX-Q-0033]
trigger: financial_exposure
priorities:
  legal: 25.56(a), "Any amount found to be due an insured may be credited to the next payment(s) on the account of the insured", with written notice of the date and amount of the next payment due after the credit. 25.56(a) requires no interest credit.
  financial: One posting, the same one NLS uses for any payment; no schedule rebuild for an error that is usually small.
  agency: The client sees a lower next bill.
  insured: The overcharge comes off the next bill; if it is larger than one installment, the rest comes off the final installments, with their interest, as any extra payment does (BR-0060).
constraints:
  - "on an autopay loan, the next debit is lowered by the credit through the subscription's pending credit; a credit of one installment or more is held for Tripp (TD-0037)"
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives:
  - Under a threshold of min($100, installment) credit the next payment, over it lower every remaining installment (the proposed version of this rule). Rejected; clerical errors should be rare, so one simple method.
  - The return premium method (BR-0062, smaller remaining installments with an interest credit). Rejected for the same reason; that rule rests on 25.50, this one on 25.56.
  - Credit the final maturing installments with the proportionate interest (25.56(b)). Rejected; 25.56(a) is simpler.
```

Tripp, 2026-12-14: "let's just lean on 25.56(a) and apply it to the next payments using PAYMENT. this is the
simplest approach, and we shouldn't have many of these clerical errors."

**What it covers.** An error of ours found in the insured's favour on a live loan: a wrong amount financed, a
charge that should not have been in the loan, a figure we entered wrong (the held $31.47 Blue Prairie posting).
Not return premium from an insurer, including a premium the insurer itself miscalculated (BR-0062), not the
insured's own extra payment (BR-0060), not money paid to an insured by mistake (BR-0054).

Procedure: `procedures/nls-payments.md`.

**How it posts in NLS** (tested in NLS test 2026-12-13, loan RPTEST-20261213-10). One PAYMENT of the amount E,
effective the day the error is found:

    <NLS CommitBlock="1" EnforceTagExistence="1">
      <TRANSACTIONS>
        <PAYMENT LoanNumber="{loan}" EffectiveDate="{MM/DD/YYYY}" Amount="{E}" PaymentMethodReference="ERR-{YYYYMMDD}-{loan}" />
      </TRANSACTIONS>
    </NLS>

NLS lowered the next bill from $1,045.79 to $1,014.32 ($31.47 less) and changed nothing else. A credit larger
than the next installment pays that installment and the rest goes to principal, taking off the final
installments, whose interest NLS credits when the loan closes (BR-0060; BPF-3374955 in production). Before
posting, search the loan's payment history for the reference: NLS accepts a repeat (TD-0036).

**What else follows.**
- The insured gets written notice of the date and amount of the next payment due after the credit (25.56(a)),
  the same day (BR-0029).
- On an autopay loan, add E to the active subscription's `pending_credit_amount` (ipf-borrower), so the next
  debit is the installment less E and the NLS post of that debit matches the lower bill. Only while E is below
  one installment: at one installment or more, autopay's credit-covered path posts a full installment to NLS a
  second time (TD-0037), so hold the case for Tripp.
- NLS has no non-cash payment method, so the PAYMENT reads as cash; the books tell it apart by its reference
  (a question for the close), and the borrower portal shows it as a payment (TD-0033).

## BR-0062 Return premium on a live loan lowers every remaining installment, recalculated at the PFA's APR on the reduced balance

```yaml
requirements:
  TX: [TX-Q-0056, TX-Q-0033]
trigger: financial_exposure
priorities:
  legal: 25.50(2), the reading that revises the schedule "to reflect smaller monthly payments", with the finance charge recalculated "at the same finance charge rate on the reduced amount financed". Effective for finance charges the day the return premium is received (25.50, 25.52); the calculation starts from the last installment date, which credits the insured a little more than 25.52 requires. The insured is told the amount of the decrease, its effective date and the method (25.50(3)).
  financial: Lower installments match what the insured now owes, so collections stay current; the finance charge is recalculated at the contract rate, never above it (25.51), and interest already earned on the returned premium is kept.
  agency: The client's monthly payment comes down when the audit or endorsement lowers the premium.
  insured: Pays less every month from the next unbilled installment, and stops paying interest on premium that was returned.
constraints:
  - "new installment = current installment - PMT(APR / 12, k, R), rounded to the cent; finance charge credit C = k x (current installment - new installment) - R"
  - "k = installments on the PFA schedule due after the day the return premium is received (the less aggressive count); installments already past due or already billed keep their amount"
  - "a return that covers the payoff is a payoff (BR-0026); the rest is refunded"
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives:
  - Erase the final installments and keep the payment (BR-0059). Rejected; a return usually comes from an audit, which means less cash is coming in than expected, so the insured gets payment relief now.
  - Credit the finance charge over the whole term (finance charge x R / amount financed). Rejected; it gives back interest we earned while the returned premium was financed.
  - Credit the finance charge from the next installment date. Rejected; 25.52 makes the decrease effective the day received.
  - Count k as the installments not yet billed. Rejected for the less aggressive count of installments scheduled after the day received.
```

Tripp, 2026-12-14: "in this instance, we should update the payment schedule to reflect smaller remaining
payments (this is a change from what I said previously). I would love to just apply it to the end of the loan,
but in practice, this is going to typically be because of an audit which implies that less cash is coming in
than expected. so I think it's in our best interest to give them some payment relief by just reducing their
monthly installment amount." On the credit: "recalculate the finance charge as of the date the return premium
is received ... PMT(PFA APR/12, number of remaining installments, scheduled principal balance less return
premium) ... we can take the less aggressive approach and say that it means the number of scheduled
installments remaining ... then we would just surface the revised payment schedule to the insured."

**What it covers.** Return premium an insurer sends on a loan that stays live: an audit, an endorsement or
coverage reduction, a policy cancelled while others stay in force. Not a return that covers the payoff (a
payoff, with the surplus refunded under BR-0063), not money paid by mistake (BR-0054), not the
insured's own extra payment (BR-0060), and not an error of ours (BR-0061). Tripp confirmed on 2026-12-14 that a return covering the
payoff stays a payoff under BR-0026, keeping interest through the next installment date (342.351), rather than
the PMT formula.

**The calculation.** PMT(APR / 12, k, scheduled balance - R), with the scheduled balance taken at the APR
(the present value of the k remaining installments), is the same as the current installment less
PMT(APR / 12, k, R), so only the installment, the APR, k and R are needed. The finance charge credit is what
the lower installments give up beyond R. Example (RPTEST-20261213-24): $10,000 at 9.87%, 10 installments of
$1,045.79, installment 1 paid, $2,500 returned on 12/13: k = 9, PMT = $289.33, new installment $756.46,
C = 9 x 289.33 - 2,500 = $103.97. The count is taken from the PFA's schedule, not from what has been paid, so
an insured who paid ahead stays ahead and one who is behind still owes the past-due installment at its old
amount.

Procedure: `procedures/nls-return-premium.md`.

**How it posts.** `procedures/nls-return-premium.md`, with the figures and the XML from
`procedures/scripts/return_premium.py`. One NLS block, effective the day received: TC 220 (R), TC 308 (C),
and the new installment as the loan's PaymentAmount. Tested 2026-12-13 on loans on schedule, paid ahead,
behind, and with the next bill already generated.

**Known limits.** NLS takes the finance charge credit off the last installments' interest rather than
spreading it, so if the loan later ends early its own refund of unearned interest is too low (TD-0034). A bill
NLS has already generated keeps the old amount, and the difference comes off the last installment. The
§25.50(3) notice, the revised schedule and the autopay amount are not built (TD-0033).

## BR-0075 An overcharge in the amount financed on a signed PFA is credited with a finance charge credit, and every remaining installment is lowered

```yaml
requirements:
  TX: [TX-Q-0056, TX-Q-0058, TX-Q-0033]
trigger: financial_exposure
priorities:
  legal: 25.50 names "an improperly rated policy, improperly calculated premium, or any other premium reduction", and method (2) is the credit plus a finance charge credit at the same rate with smaller payments (TX-Q-0056). Premium not yet paid out leaves the insured where a correct PFA would have put them, which is at least what 25.50 or 25.56 requires. Premium already paid out is literally 25.50(2), effective when the overpayment comes back. The insured gets the 25.50(3) notice of the decrease, its effective date and the method; no new PFA is signed (Tripp, 2026-12-15, counsel confirmed).
  financial: One formula for every case, the one already tested for return premium (BR-0062). We never pay out more than the bound premium; on a gross loan the difference goes back to the warehouse, as a split loan's `total_lower` return already does. Interest is recalculated at the contract rate, never above it (25.51).
  agency: The billing party or agency is paid the bound amount; the client's monthly payment comes down.
  insured: Ends where a correct PFA would have put them, or, when the premium had already gone out, pays less from the day the overpayment comes back.
constraints:
  - "new installment = current installment - PMT(APR / 12, k, R), rounded to the cent; finance charge credit C = k x (current installment - new installment) - R; R is the overcharge"
  - "k = the installments remaining due after the effective date; installments already paid or billed keep their amount"
  - "premium not yet paid out when the overcharge is found: effective at day 0 (the loan's start), k = the full term; if an installment has already come due, the installments paid or billed stand and the rest reprice from the day it is found"
  - "premium already paid out: effective the day the overpayment is received back from the agency or billing party (25.50: when the premium finance company receives the return premium), k = installments scheduled after that day (BR-0062's less aggressive count)"
  - "an overcharge that covers the payoff is a payoff (BR-0026)"
decider: Tripp
decided: 2026-12-15
questions: [OQ-0024, OQ-0026]
effective: {from: 2026-12-15, applies_to_loans: all}
alternatives:
  - Credit it to the next payments as an NLS PAYMENT (BR-0061, decided 2026-12-14, and the brief's open item for a lower bound total). Rejected; an overcharge in the amount financed carries finance charge, and lowering every installment is fairer and clearer.
  - Rewrite the PFA at the bound amount and have it signed again. Not needed; with the same APR, term and dates it gives the same schedule as the day-0 case (PMT is linear), and the notice is enough.
  - A different method for each cause (binder lower, wrong taxes or fees, improper rating). Rejected; one rule.
```

Proposed by Tripp, 2026-12-15: "crediting the account balance for any overcharge + reduction in finance charge
and recalculating the payment schedule always feels like the fairest and least confusing option ... we can just
set one rule for these kind of overcharges"; and "I think we can generalize the logic for A and B to 'number of
remaining installments due' ... the logic is always the same for calculating the credit then". On the notice:
"consider the notice confirmed by counsel" (Tripp, 2026-12-15; no counsel issue in `counsel/` covers it, so
the record rests on his statement). Decided by Tripp, 2026-12-15: "BR-0075 -- confirmed".

**What it covers.** Anything that lowers the amount financed on a signed PFA: a binder bound for less than the
quote we financed, wrong taxes or fees in the amount financed, an improperly rated policy. It is BR-0062's method
with the effective date and k generalised. It is the lower-total rule BR-0065 incorporates by reference, so
once decided it settles how a lower total on a gross loan ends: pay the agency the bound amount and return the
difference to the warehouse. Not return premium on a live loan from an insurer for a change after inception
(BR-0062, the same formula), not a charge that never entered the amount financed (BR-0076), not the insured's
own extra payment (BR-0060), not money paid to an insured by mistake (BR-0054).

**From 2026-12-15** it takes over the part of BR-0061 that covers "a wrong amount financed" and "a charge that should
not have been in the loan" (when that charge was financed), and the narrower answer OQ-0023 gave for those.
BR-0061 stays in force for everything else until BR-0076 is decided.

**The two cases.**
- *Not yet paid out* (the binder check holds the payout under BR-0065): k is the full term, the schedule is
  what a PFA written at the bound amount would carry, and the payout goes out at the bound amount. On a split
  loan that is today's accepted lower total and `total_lower` return; on a gross loan it is not built (TD-0041).
- *Already paid out*: nothing is credited until the overpayment comes back (OQ-0024 for when it doesn't). The
  first case is BPF-2090044: $15,961.11 financed against a final $15,929.64, so $31.47 overfunded, returned by
  the agency on 7/29 and never posted. It is governed by this rule: it posts effective 7/29 with k the
  installments scheduled after that day, by the same formula as BR-0062. The posting waits for TD-0039's NLS
  pressure test (an effective date months back has not been tested).

**How it posts.** As BR-0062 (`procedures/nls-return-premium.md`): TC 220 (R), TC 308 (C) and the new installment
as PaymentAmount. A day-0 effective date, before the first installment, has not been tested in NLS (TD-0039). The
25.50(3) notice, the revised schedule and the autopay amount are not built (TD-0033). A lower finance charge also
lowers the agency spread inside it; the agency's compensation stays fixed at signing (Tripp, 2026-12-15, OQ-0026).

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
status: proposed
questions: [OQ-0027]
effective: {from: 2026-12-15, applies_to_loans: all}
alternatives:
  - BR-0061 as decided 2026-12-14 (one NLS PAYMENT; anything beyond the next installment goes to the final installments, as BR-0060's partial prepayment). Rejected for the order; the rest of it stands.
  - BR-0075's method (BR-0078, proposed). Rejected; these amounts are not part of the amount financed and carry no finance charge.
  - Refund the cash by ACH while the loan is live (BR-0054's note). Rejected; the insured still owes us, and 25.56(a) lets us credit it.
```

Proposed by Tripp, 2026-12-15, to replace BR-0061 once decided: "when we update BR-0061, note that it leans on
25.56(a)"; and "if we genuinely collected more from the insured than we should've, we should just apply the
credit to the next installments (first, then second, etc) rather than first than last (as the partial
prepayment handles this)". Revised the same day (the decision tree's calls 1, 4, 5 and 10): "If the error was an
overcharge was collected from the borrower, we should credit against the next payment(s) pursuant to 25.56(a). any
payment holiday is acceptable because we received the cash early (this is effectively beneficial for us)". BR-0061
stays decided and in force until Tripp decides this record; then BR-0061 gets `effective.to` and
`superseded_by: BR-0076`.

**What it covers.** Cash the insured paid that was not due, while the loan is live: a late fee or NSF fee charged by
mistake and paid, a figure we entered wrong that did not change the amount financed, and the difference on
installments paid or billed at the old amount because a lower installment under BR-0062, BR-0075 or BR-0078 took
effect before we posted it (BPF-2090044: $18.35 of a $33.03 credit). A reduction in what we financed is BR-0075
(BR-0078 once decided). Not return premium (BR-0062), not the insured's own extra payment (BR-0060), not money paid
to an insured by mistake (BR-0054).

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
status: proposed
effective: {from: 2026-12-15, applies_to_loans: all}
alternatives:
  - Keep BR-0062 and BR-0075 as two rules, a return that covers the payoff being a Rule of 78s payoff (BR-0026). Rejected; whether a balance is left depends on which method is used, so the choice is circular, and one method is simpler.
  - 25.56(b) for an overcharge (the final installments, with the proportionate interest originally charged). Rejected; the credit sits at the end of the loan.
  - 25.56(a) for an overcharge (the next payments). Rejected; a payment holiday on money we still have out.
  - The day we were notified as the effective date when the premium was never paid out. Rejected; we advanced nothing, so the insured pays no interest on it.
  - Split the down payment's share of an overcharge out to a next-payment credit. Rejected; nothing requires it, and the schedule credit already covers the whole overcharge.
```

Proposed 2026-12-15, from the decision tree for money owed to the insured (calls 1, 2, 3, 6, 8 and 9), to replace
BR-0062 and BR-0075 once decided. Both stay decided and in force until then; then each gets `effective.to` and
`superseded_by: BR-0078`. Tripp, 2026-12-15, on an overcharge: "we should argue that 25.50 applies and we calculate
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
