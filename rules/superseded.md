# Superseded records: rules

Records replaced by a newer one, kept so a loan can be traced to the rule that governed it and the
history stays readable. Never cite one from a live record: `tools/corpus.py check` fails on it. Each record
names its replacement in `superseded_by`.

<!-- from servicing.md -->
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

<!-- from servicing.md -->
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
effective: {from: 2026-12-14, to: 2026-12-15, applies_to_loans: all}
superseded_by: BR-0076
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

Superseded on 2026-12-15 by BR-0076 (the decision tree for money owed to the insured).

<!-- from servicing.md -->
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
effective: {from: 2026-12-14, to: 2026-12-15, applies_to_loans: all}
superseded_by: BR-0078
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

Superseded on 2026-12-15 by BR-0078 (the decision tree for money owed to the insured).

<!-- from servicing.md -->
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
effective: {from: 2026-12-15, to: 2026-12-15, applies_to_loans: all}
superseded_by: BR-0078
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

Superseded on 2026-12-15 by BR-0078 (the decision tree for money owed to the insured).

<!-- from cancellation.md -->
## BR-0001 Tripp approves every NOITC and every cancellation before anything is mailed

```yaml
requirements: {TX: [TX-Q-0001, TX-Q-0002, TX-Q-0005]}
trigger: legal_deadline
priorities:
  legal: A wrongful cancellation (wrong ground, cure date short, or default already cured) is the most serious servicing error we can make. A person checks each one.
  financial: Cancelling ends cover and starts the unearned premium recovery; doing it by mistake costs us the loan and the relationship.
  agency: The agent hears from us before the client loses cover by mistake.
  insured: A human looks at every case before cover is at stake.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, to: 2026-12-12, applies_to_loans: all}
superseded_by: BR-0018
alternatives:
  - Automatic NOITC and NOC on the ladder with no approval. Rejected; volume is small and the cost of a wrong cancellation is high.
  - Approve the NOC only. Rejected 2026-12-11; the NOITC sets the cure date the NOC depends on.
```

Each NOITC and each NOC appears on the daily approval queue. A decision not to cancel is recorded too:
who, when, why. Settled ledger T4 (cancellations) and 2026-12-11 (NOITCs).

<!-- from cancellation.md -->
## BR-0002 The NOITC goes by mail to the insured and the agent the day it is approved, with a cure date at least 11 days after mailing

```yaml
requirements: {TX: [TX-Q-0002, TX-Q-0003, TX-Q-0004, TX-Q-0008]}
interpretations: [TX-I-0001, TX-I-0002]
decisions: [DEC-0001, DEC-0002]
questions: [OQ-0007]
trigger: legal_deadline
priorities:
  legal: The 10-day cure period runs from the actual mailing date; DEC-0002 keeps a day of margin and the check is against the mailing date, not the generation date.
  financial: The NOITC is the first step to recovering unearned premium (TX-I-0002); a defective one can cost the collateral.
  agency: The agent gets the same notice the same day and can help the insured cure.
  insured: As much cure time as the ladder allows; the T+1 to T+16 emails run alongside.
constraints: []
decider: Tripp
decided: 2026-06-30
effective: {from: 2026-06-30, to: 2026-12-12, applies_to_loans: all}
superseded_by: BR-0019
alternatives:
  - Email the NOITC. Rejected; the statute requires mailing (TX-I-0001).
  - Print the cure date before mailing and mail whenever the cart is approved. Rejected; a late mailing shortens the statutory period.
```

Requested at T+1, mailed once Tripp approves, never after DEC-0001's last day. One piece to the insured
and one to the agent; for a TMLIUA policy a third copy to TMLIUA (TX-Q-0008). Each piece has proof of
mailing. Mail class: OQ-0007 (meanwhile, Certificate of Mailing or certified).

<!-- from cancellation.md -->
## BR-0009 Any surplus is refunded by ACH within DEC-0005's limit; none under $5; unclaimed money to the Comptroller

```yaml
requirements: {TX: [TX-Q-0015]}
decisions: [DEC-0005]
trigger: legal_deadline
priorities:
  legal: 20 days from receipt; failing to return amounts due is a licence ground.
  financial: Neutral; it is the insured's money.
  agency: Neutral.
  insured: Gets the money back fast, to the account they already pay from.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, to: 2026-12-14, applies_to_loans: all}
superseded_by: BR-0063
alternatives:
  - Refund by check. Rejected; we always hold the insured's bank account (settled Q-T15).
```

Superseded on 2026-12-14 by BR-0063: the floor is now $1 (DEC-0017), not the statute's $5.

<!-- from delinquency.md -->
## BR-0014 No NSF or returned-payment fee is charged until OQ-0005 is answered

```yaml
requirements: {TX: [TX-Q-0021]}
questions: [OQ-0005]
trigger: legal_deadline
priorities:
  legal: 651.108 bars any fee chapter 651 does not authorize; the authority for this one is unsettled.
  financial: $30 per returned payment; small against the risk of a 651.166 forfeiture of all charges.
  agency: Neutral.
  insured: Not charged a fee we may not be entitled to.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, to: 2026-12-13, applies_to_loans: all}
superseded_by: BR-0020
alternatives:
  - Charge the $30 the PFA mentions. Held until OQ-0005.
```

Settled C7. The PFA still says "$30 or the maximum amount permitted by law, whichever is less"; nothing
is charged under it for now.

<!-- from company.md -->
## BR-0053 Return premium on a live loan is credited the day it arrives as a current payment that reduces the next payments

```yaml
requirements:
  TX: [TX-Q-0056]
trigger: legal_deadline
priorities: {legal: Method (1) of 25.50; effective the day received (25.52)., financial: No finance charge
    recomputed; the loan pays off sooner., agency: Neutral., insured: 'Pays less, sooner; told the new
    figures (BR-0029).'}
constraints: []
decider: Tripp
effective: {from: 2026-12-13, to: 2026-12-13, applies_to_loans: all}
superseded_by: BR-0058
alternatives: ['Method (2), crediting the finance charge on the returned premium and revising the schedule.
    Fairer to the insured on a large return; more work in NLS.']
decided: 2026-12-13
```

Sets how LA-0035 posts mid-term return premium.

<!-- from company.md -->
## BR-0058 A credit owed to the insured lowers the next installment when it is smaller than that installment; otherwise it erases the final installments

```yaml
requirements:
  TX: [TX-Q-0056, TX-Q-0058, TX-Q-0033]
trigger: financial_exposure
priorities:
  legal: 25.50 and 25.56 each allow both treatments. Under one installment we use 25.50(1) / 25.56(a); otherwise 25.56(b), with 25.50(2)'s credit to the final maturing installments. Effective the day received (25.52), and the insured is told the amount, the date and the method (25.50(3), 25.56).
  financial: The insured keeps paying the same amount every month, so a large credit never becomes months with no payment followed by a tail we have to collect. Interest accrues daily on the balance, so the credit cuts interest by itself.
  agency: The client's monthly payment does not jump around; the loan simply ends sooner.
  insured: Pays less interest and finishes early, the way an extra payment works on a car loan.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, to: 2026-12-13, applies_to_loans: all}
superseded_by: BR-0059
alternatives:
  - Always credit the next payments (BR-0053, 25.50(1)). Rejected; a large credit means several skipped months and then a tail of payments, often with no coverage behind them.
  - Shrink every remaining payment and keep the end date (the other reading of 25.50(2)). Rejected; less protective, and payments change every time a credit lands.
```

Superseded the same day; what it covered is now split across three rules: BR-0059 (return premium always goes
to the final installments, with a finance charge credit), BR-0060 (an insured's partial prepayment pays the next
installment, then the final ones) and BR-0061 (an error in the insured's favour, proposed). Its financial note was also wrong: loans are precomputed by the Rule of 78s, so a principal credit
does not cut interest by itself.

Tripp, 2026-12-13: "If the overcharge is less than the next installment, we'll apply it against the next
installment (simplest approach). If the overcharge is greater than the next installment, we'll use method 2
and apply the credit to the final maturing installments", and "the insured keeps paying the same amount
and finishes early. this is the most protective for us, and how auto loans, etc work, so people should be
used to it. they end up paying less in interest because the final installments are erased."

**What it covers.** Every amount we credit to a live loan on the insured's behalf: return premium on a live
loan (an audit, a coverage reduction, a policy the insured cancels while others stay in force), an
overcharge or other error found in the insured's favour (25.56), and any similar adjustment. A credit equal
to the next installment counts as "one installment or more" and goes to the end.

**What it does not cover.** A surplus beyond everything owed is refunded (BR-0009, BR-0027). Money we paid an
insured by mistake is offset only with notice (BR-0054). Whether an insured's own payment above the
installment follows the same rule is not decided: NLS today treats it as paid ahead (BPF-3374955's two
$1,000 payments on a $524 installment, 10/14 and 11/23, left nothing due on 11/08 or 12/08 and the maturity
unchanged).

**How it lands in the systems.** A plain NLS PAYMENT pays ahead, so a credit of one installment or more needs
a transaction that reduces principal without advancing the next due date (not yet identified; to be tested
in NLS test). Autopay keeps debiting the full installment in that case. A credit under one installment
lowers the next autopay debit through the subscription's pending credit. Every rule that credits a loan
(LA-0035 and the cancellation and payoff stages) follows this one.

<!-- from company.md -->
## BR-0054 We never offset money paid to an insured by mistake without telling them first in writing

```yaml
requirements: {TX: [TX-Q-0058]}
trigger: legal_deadline
priorities:
  legal: 25.55, with a copy of the notice in the insured's file.
  financial: Recovers the mistake.
  agency: Neutral.
  insured: No surprise deduction.
constraints: []
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, to: 2026-12-15, applies_to_loans: all}
superseded_by: BR-0079
alternatives: []
```

An overpayment we owe an insured is refunded (BR-0064) rather than credited to later payments, so the
25.56 credit route is not used. Mid-term return premium is different: it is our collateral and lowers the
remaining installments (BR-0062).
Approved by Tripp 2026-12-14.

Superseded on 2026-12-15 by BR-0079 (the decision tree for money owed to the insured).

<!-- from payoff-refund.md -->
## BR-0027 Any amount paid beyond what is owed is refunded in full by ACH within 20 days

```yaml
requirements: {TX: [TX-Q-0029]}
trigger: financial_exposure
priorities:
  legal: Money we are not owed is the insured's; no floor applies to an overpayment (651.158(b)'s $5 is about the refund credit, not money paid in error).
  financial: Neutral.
  agency: Neutral.
  insured: Gets the money back quickly, to the account they paid from.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, to: 2026-12-14, applies_to_loans: all}
superseded_by: BR-0064
alternatives:
  - Apply the $5 floor to overpayments too. Rejected; keeping an insured's money needs a reason the statute gives.
```

Superseded on 2026-12-14 by BR-0064: an overpayment under $1 is not refunded (DEC-0017).

Decided by Tripp 2026-12-13. Drawn from settled C13 and Q-T15 (refunds within 20 days, by ACH to the account on file), which were
answered for refunds generally. The 20 days for an overpayment is our own choice; the statute's 20 days is
for a surplus after cancellation (TX-Q-0015).

<!-- from funding.md -->
## BR-0021 The NOPFA goes to every insurer at funding, names who received the net premium, and never waits for a policy number

```yaml
requirements: {TX: [TX-Q-0024, TX-Q-0025]}
interpretations: [TX-I-0002]
decisions: [DEC-0010]
trigger: legal_deadline
priorities:
  legal: The 30-day limit runs from the insured's signature and is absolute; a late notice is still mailed, because not mailing guarantees the breach.
  financial: Without it, unearned premium can go to the agent instead of us, and the insurer gets 120 days instead of 60 (TX-Q-0012).
  agency: The insurer sees the party it will hear from about the premium; on a split payout that is the billing company, not the retail agency.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, to: 2026-12-14, applies_to_loans: all}
superseded_by: BR-0073
alternatives:
  - Wait until policy numbers are confirmed. Rejected; a quote-based PFA can wait past day 30.
  - Mail at activation (down payment settled). Rejected; activation can fall after day 30.
```

Settled C1 and A3, with the payee clarified by Tripp on 2026-12-13. One notice per insurer, to the
insurer's own address, never an agent or MGA (TX-Q-0024). The payee named is the party that received
the net premium: on a gross payout, the agency or wholesaler paid; on a split payout, the billing company
for that insurer's policies. The retail agency, paid only its commission on a split payout, is not named.
Notice is by mail; email to a carrier or a surplus lines agent is not notice, and an MGA's address is not
the insurer's (OQ-0017, answered 2026-12-13). Evidence: proof of mailing for each piece, as for the NOITC.

The disbursement and NOPFA workflow is being redesigned as a separate workstream, informed by this stage.
Replaced by BR-0073 on 2026-12-14.

<!-- from funding.md -->
## BR-0022 A county mutual is notified and funded directly; the payout refuses an agent or MGA without written authorization

```yaml
requirements: {TX: [TX-Q-0026]}
questions: [OQ-0001]
trigger: legal_deadline
priorities:
  legal: 651.165(b) is specific to county mutuals; paying the agent without authorization is a breach on every such loan.
  financial: Paying the wrong party puts the premium at risk.
  agency: The agent is not paid for a county mutual policy without the mutual's written say-so.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, to: 2026-12-14, applies_to_loans: all}
superseded_by: BR-0071
alternatives:
  - Rely on knowing we finance no county mutuals. Rejected; the system checks every carrier.
```

Settled A1 and T6: a county-mutual flag on the carrier; the release gate refuses paying an agency or MGA
for that carrier without a written authorization on file, and the NOPFA goes to the county mutual.

<!-- from funding.md -->
## BR-0023 We pay premium to the agency or a billing party, never to the insurer

```yaml
requirements:
  TX: [TX-Q-0027]
interpretations: [TX-I-0004]
trigger: financial_exposure
priorities: {legal: Keeps 25.63(b)'s check statement out of play (TX-I-0004)., financial: 'One payment
    path, run through the release gate and Modern Treasury approval.', agency: The agency or billing party
    remits to the insurer as it does today., insured: Neutral.}
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: '2026-12-10', to: '2026-12-13', applies_to_loans: all}
alternatives: [Pay insurers directly. Never done.]
superseded_by: BR-0057
```

Settled A6. A county mutual (BR-0022) is the exception the law forces.

<!-- from funding.md -->
## BR-0025 Premium is paid within five working days of acceptance; ops is alerted after one business day of waiting

```yaml
requirements: {TX: [TX-Q-0028]}
decisions: [DEC-0011]
questions: [OQ-0009]
trigger: legal_deadline
priorities:
  legal: 25.44's five working days from acceptance (the agency's countersignature), Monday to Friday without federal bank holidays.
  financial: The warehouse draw is already out; a held payout costs interest and holds the agency's money.
  agency: Paid fast; that is the product.
  insured: Their cover is paid for.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, to: 2026-12-13, applies_to_loans: all}
alternatives:
  - Measure by hand when asked. Rejected; measure from production (A2).
superseded_by: BR-0072
```

Settled A2, A4, A5 and C23. The release gate decides when money may go; this rule is about how long it
takes. Whether a delay notice must go to the insured and the agent when the gate holds for the agency's
own missing step is OQ-0009 (meanwhile: send it).

<!-- from origination.md -->
## BR-0043 Any move of the place of business is noticed to TDI in writing before it happens

```yaml
requirements:
  TX: [TX-Q-0047]
trigger: legal_deadline
priorities: {legal: 651.104 and 651.105., financial: Neutral., agency: Neutral., insured: Neutral.}
constraints: []
decider: Tripp
effective: {from: 2026-12-13, to: 2026-12-14, applies_to_loans: all}
superseded_by: BR-0050
alternatives: []
decided: 2026-12-13
```

Separate from the mailing-address change of 25.27 (BR-0033), which was the PO box move.

