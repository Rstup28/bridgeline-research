# Texas provisions: payoff and refund stage
Paying off early, the refund credit, payoff quotes, and refunds we cannot deliver. Ins. Code ch. 651,
Fin. Code ch. 342 subch. H, 28 TAC ch. 25 and Prop. Code chs. 72 and 74. Quotes are taken from
`sources/TX/` by script, never retyped. Surplus refunds after cancellation are in the cancellation stage
(TX-Q-0015).

## TX-P-0056 The insured may pay off in full at any time

```yaml
source: TX-S-IN651.158
quote: (a) Notwithstanding the provisions of any premium finance agreement to the contrary, an insured
  may pay the balance due under the agreement in full at any time before the maturity of the final installment
  of the balance.
disposition: loan_obligation
```

Whatever the PFA says, the insured may pay the balance in full before the final installment.

## TX-P-0057 Payoff earns a refund credit under Fin. Code ch. 342 subch. H; none under $5

```yaml
source: TX-S-IN651.158
quote: (b) If an insured pays a premium finance agreement in full as authorized by this section and the
  agreement included an amount for a charge, the insured is entitled to receive for the prepayment by
  cash or renewal a refund credit in accordance with Subchapter H, Chapter 342, Finance Code, and rules
  adopted under that subchapter. If the amount of the credit for prepayment is less than $5, the insured
  is not entitled to a refund credit.
disposition: loan_obligation
```

The refund credit follows Subchapter H of ch. 342 (342.351 or 342.352). The $5 floor here is ours; 342.353's $1 floor is the general one.

## TX-P-0058 Rule of 78s refund after the first installment date

```yaml
source: TX-S-FI342.351
quote: '(b) If the contract is prepaid in full, including payment in cash or by a new loan or renewal
  of the loan, or if the lender demands payment in full of the unpaid balance, after the first installment
  due date but before the final installment due date, the lender shall refund or credit to the borrower
  the amount computed by: (1) dividing the sum of the periodic balances scheduled to follow the installment
  date after the date of the prepayment or demand, as appropriate, by the sum of all the periodic balances
  under the schedule of payments set out in the loan contract; and (2) multiplying the total interest
  contracted for under Section 342.252 or 342.301, as appropriate, by the result under Subdivision (1).'
disposition: pricing_constraint
```

The method counsel recommended (TX-I-0005): refund the share of interest for the periodic balances scheduled after the next installment date.

## TX-P-0059 Refund before the first installment date: interest retained by the day

```yaml
source: TX-S-FI342.351
quote: '(c) If the prepayment in full or demand for payment in full occurs before the first installment
  due date, the lender shall: (1) retain an amount computed by: (A) dividing 30 into the amount that could
  be retained if the first installment period were one month and the loan were prepaid in full on the
  date the first installment is due; and (B) multiplying the result under Paragraph (A) by the number
  of days in the period beginning on the date the loan was made and ending on the date of the prepayment
  or demand; and (2) refund or credit to the borrower the amount computed by subtracting the amount retained
  under Subdivision (1) from the interest contracted for under Section 342.252 or 342.301, as appropriate.'
disposition: pricing_constraint
```

Before the first installment date: retain one-thirtieth of the first month's interest per day since the loan was made.

## TX-P-0060 Scheduled installment earnings method: when it applies

```yaml
source: TX-S-FI342.352
quote: '(a) This section applies to a loan contract: (1) that includes precomputed interest and to which
  Section 342.351 does not apply; (2) that includes interest contracted for under Section 342.201 or 342.260;
  or (3) that has a term of more than 60 months.'
disposition: not_applicable
reason: "Counsel confirmed the Rule of 78s under 342.351 for our PFAs (OQ-0013, answered 2026-12-13)."
```

Applies to a contract with interest under 342.201, among others. Whether an 18%-route PFA is such a contract, and so must use this method, is OQ-0013.

## TX-P-0061 No refund on a partial prepayment or under $1

```yaml
source: TX-S-FI342.353
quote: Sec. 342.353. NO REFUND ON PARTIAL PREPAYMENT OR OF AMOUNT LESS THAN $1. A refund is not required
  under this subchapter for a partial prepayment or if the amount to be refunded is less than $1.
disposition: definition
```

General floor; for a PFA, 651.158(b)'s $5 floor applies (TX-P-0057).

## TX-P-0062 Quote the payoff amount on request

```yaml
source: TX-S-TAC25.46
quote: When an insured or co-obligor asks the licensee for the net amount necessary to pay the insured's
  indebtedness in full, the licensee shall quote the requested information to the person making such inquiry.
disposition: loan_obligation
```

When the insured or a co-obligor asks for the amount needed to pay in full, we quote it.

## TX-P-0063 Property is presumed abandoned after three years

```yaml
source: TX-S-PR72.101
quote: '(a) Except as provided by this section and Sections 72.1015, 72.1016, 72.1017, 72.102, and 72.104,
  personal property is presumed abandoned if, for longer than three years: (1) the location of the owner
  of the property is unknown to the holder of the property; and (2) according to the knowledge and records
  of the holder of the property, a claim to the property has not been asserted or an act of ownership
  of the property has not been exercised.'
disposition: company_obligation
```

A refund we cannot deliver, whose owner we cannot locate and who has not claimed it, is presumed abandoned after three years.

## TX-P-0064 Notice to the owner at least 60 days before delivery, if over $250

```yaml
source: TX-S-PR74.1011
quote: '(a) Except as provided by Subsection (b), a holder who on March 1 holds property to which this
  chapter applies that is valued at more than $250 shall, not later than the 60th day before the date
  the property is delivered to the comptroller, provide to the owner by mail to the last known address
  of the owner or by e-mail written notice stating that: (1) the holder is holding the property; and (2)
  the holder may be required to deliver the property to the comptroller on or before July 1 if the property
  is not claimed.'
disposition: company_obligation
```

Mail or email the owner that we hold the property and may have to deliver it to the Comptroller by July 1.

## TX-P-0065 Report abandoned property held on March 1 by July 1

```yaml
source: TX-S-PR74.101
quote: (a) Each holder who on March 1 holds property to which this chapter applies shall file a report
  of that property on or before the following July 1. The comptroller may require the report to be in
  a particular format, including a format that can be read by a computer.
disposition: company_obligation
```

The annual report to the Comptroller.

## TX-P-0066 Deliver abandoned property to the Comptroller by July 1

```yaml
source: TX-S-PR74.301
quote: (a) Except as provided by Subsection (c), each holder who on March 1 holds property to which this
  chapter applies shall deliver the property to the comptroller on or before the following July 1 accompanied
  by the report required to be filed under Section 74.101.
disposition: company_obligation
```

Delivered with the report.
