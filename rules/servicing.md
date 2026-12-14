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

## BR-0061 An error in the insured's favour found on a loan is credited to the next installment when it is small, and otherwise recalculates every remaining installment

```yaml
requirements:
  TX: [TX-Q-0058, TX-Q-0056, TX-Q-0033]
trigger: financial_exposure
priorities:
  legal: Under the threshold, 25.56(a) (credit to the next payment, with written notice of the date and amount of the next payment due). Over it, the credit is spread over every remaining payment with the proportionate interest originally charged on it (25.56(b)'s interest credit); where the error is a miscalculated premium, 25.50(2) names this treatment itself ("revised to reflect smaller monthly payments").
  financial: A small error costs one adjusted bill, not a new schedule. A large one leaves the loan as it should have been written, with no tail and no skipped months.
  agency: The client sees one lower bill, or a lower payment for the rest of the loan.
  insured: Gets back the overcharge and, on a large one, the interest charged on it, in every remaining payment.
constraints:
  - "threshold = min(X, the regular installment); X = $100 to start, a setting ops can change"
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Treat it as return premium (BR-0059, final installments). Rejected; an error at origination means the contract was wrong from the start, so every payment should come down.
  - Always credit the next payment (25.56(a)). Rejected over the threshold; a large error skips months then leaves a tail.
```

Tripp, 2026-12-13: "if the overcharge is less than some threshold, we just apply it to the next installment.
I don't want to recalculate an entire payment scheduled for a $31.47 refund ... if the overcharge is over that
threshold, recalculate the payment schedule entirely so that every monthly installment is reduced ... I think
it should be min($X, installment amount) ... Maybe we set this at $100 to start?"

**What it covers.** An error found in the insured's favour on a live loan: a wrong amount financed, a charge
that should not have been in the loan, a premium we miscalculated (the $31.47 Blue Prairie case). Not return
premium an insurer sends (BR-0059), not the insured's own extra payment (BR-0060), not money paid to an insured
by mistake (BR-0054).

**The interest credit over the threshold** is the whole-term figure, finance charge x error / amount financed:
the contract was wrong from day one, so the insured is put where a correct contract would have put them. This
differs from return premium, which counts from the day the return arrives (25.52, OQ-0022).

**How it posts in NLS** (tested in NLS test 2026-12-13).
- Under the threshold (loan RPTEST-20261213-10): a PAYMENT of the amount, effective the day found.
  NLS lowered the next installment from $1,045.79 to $1,014.32 and changed nothing else.
  `<PAYMENT LoanNumber="{loan}" EffectiveDate="{MM/DD/YYYY}" Amount="{E}" PaymentMethodReference="{ref}" />`
  NLS has no non-cash payment method (only None, the cash and ACH types, and From Suspense, which needs a
  suspense balance), so the books must tell this credit from cash by its reference; how it is booked is a
  question for the close.
- Over the threshold (loan RPTEST-20261213-9, a $500 error): principal and interest credits, then the new
  installment, in one block.

      <TRANSACTIONS>
        <TRANSACTIONCODE TransactionCode="220" LoanNumber="{loan}" EffectiveDate="{date}" Amount="{E}" PaymentMethodReference="{ref}-principal" />
        <TRANSACTIONCODE TransactionCode="308" LoanNumber="{loan}" EffectiveDate="{date}" Amount="{C}" PaymentMethodReference="{ref}-interest" />
      </TRANSACTIONS>
      <LOAN UpdateFlag="1" LoanNumber="{loan}" PaymentAmount="{new installment}" />

  New installment = (remaining installments x regular installment - E - C) / remaining installments. On the
  test loan: (9 x 1,045.79 - 500 - 22.90) / 9 = $987.69, which NLS set on every remaining installment. NLS's
  projected last payment ($1,010.59) did not net the $22.90 interest credit. That test posted the credit as
  TC 222, the wrong code (it makes the interest balance negative); TC 308 is the interest credit, and with it
  NLS set $987.69 on every remaining installment including the last (loan RPTEST-20261213-13).
- Autopay must follow: under the threshold the next debit is lower by E (the subscription's pending credit,
  without a second NLS post); over it, the subscription's monthly amount becomes the new installment.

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
payoff, with the surplus refunded under BR-0009 and BR-0027), not money paid by mistake (BR-0054), not the
insured's own extra payment (BR-0060), and not an error of ours (BR-0061).

**The calculation.** PMT(APR / 12, k, scheduled balance - R), with the scheduled balance taken at the APR
(the present value of the k remaining installments), is the same as the current installment less
PMT(APR / 12, k, R), so only the installment, the APR, k and R are needed. The finance charge credit is what
the lower installments give up beyond R. Example (RPTEST-20261213-24): $10,000 at 9.87%, 10 installments of
$1,045.79, installment 1 paid, $2,500 returned on 12/13: k = 9, PMT = $289.33, new installment $756.46,
C = 9 x 289.33 - 2,500 = $103.97. The count is taken from the PFA's schedule, not from what has been paid, so
an insured who paid ahead stays ahead and one who is behind still owes the past-due installment at its old
amount.

**How it posts.** `procedures/nls-return-premium.md`, with the figures and the XML from
`procedures/scripts/return_premium.py`. One NLS block, effective the day received: TC 220 (R), TC 308 (C),
and the new installment as the loan's PaymentAmount. Tested 2026-12-13 on loans on schedule, paid ahead,
behind, and with the next bill already generated.

**Known limits.** NLS takes the finance charge credit off the last installments' interest rather than
spreading it, so if the loan later ends early its own refund of unearned interest is too low (TD-0034). A bill
NLS has already generated keeps the old amount, and the difference comes off the last installment. The
§25.50(3) notice, the revised schedule and the autopay amount are not built (TD-0033).
