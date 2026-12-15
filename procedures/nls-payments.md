# Procedure: posting a partial prepayment or an overcharge credit in NLS

Carries out BR-0060 (an insured's partial prepayment) and BR-0076 (cash we collected by mistake; it replaced BR-0061
on 2026-12-15).
Both are one NLS PAYMENT. Return premium and an overcharge in the amount financed are a different posting:
`procedures/nls-return-premium.md` (BR-0078).
Written 2026-12-14 from tests in NLS test on 2026-12-13 (`workflows/return-premium/notes/nls-runs-2026-12-13.txt`)
and production loan BPF-3374955.

## Which rule

| Money | Rule | Amount posted | Effective date |
|---|---|---|---|
| The insured pays more than the installment | BR-0060 | the whole payment | the day received |
| We find cash we collected by mistake (a fee charged and paid, installments paid at the old amount after a BR-0078 credit) | BR-0076 | the credit E, below one installment only (above it, TD-0040: take it to Tripp) | the day the error is found |
| We find an overcharge in the amount financed (a wrong amount financed, a financed charge that should not be there) | BR-0078 | not this page: `procedures/nls-return-premium.md` (TD-0039) | |
| The insurer returns premium, including a premium it miscalculated | BR-0078 | not this page | |

## The XML

    <NLS CommitBlock="1" EnforceTagExistence="1">
      <TRANSACTIONS>
        <PAYMENT LoanNumber="{loan}" EffectiveDate="{MM/DD/YYYY}" Amount="{amount}" PaymentMethodReference="{reference}" />
      </TRANSACTIONS>
    </NLS>

- Reference: the MT payment order id for a portal or autopay payment (ipf-borrower posts these itself);
  `ERR-{YYYYMMDD}-{loan}` for a BR-0076 credit; the check or wire reference for money ops receives.
- No PaymentMethod attribute: NLS has no non-cash method (only None, the cash and ACH types, and From Suspense,
  which needs a suspense balance), so a BR-0076 credit reads as cash and is told apart by its reference.

## What NLS does with it (tested)

- Up to the next installment: the next bill drops by the amount, nothing else changes (RPTEST-20261213-10:
  $31.47 took the next bill from $1,045.79 to $1,014.32).
- More than the next installment: NLS pays the next installment, then puts the rest on principal, which
  takes off the final installments (RPTEST-20261213-8: $2,500 on a $1,045.79 installment; production
  BPF-3374955: two $1,000 payments on a $524.40 installment each paid one installment and put $475.60 on
  principal). The installment amount does not change; the loan ends sooner. No interest credit is owed for a
  partial prepayment (342.353).
- The projected schedule can then end with an interest-only line ($8.33 on RPTEST-20261213-8). It should not be
  billed: when a payment takes principal to zero, NLS credits the remaining unearned interest itself with a TC
  308 (RPTEST-20261213-X1). That could not be watched on loan 8 (NLS does not post future-dated payments), so
  check it the first time a prepaid loan reaches its last installment.
- A payment that covers the whole payoff closes the loan. The payoff figure is principal plus the full current
  period's interest (TD-0032); NLS's own `Current_Payoff_Balance` leaves a prepaid loan open (RPTEST-20261213-8,
  -14).

## Post it

1. Search the loan's payment history (`Payment_Method_Reference`) for the reference. If it is there, stop:
   NLS accepts a repeat (TD-0036).
2. The effective date may not be after NLS's own today.
3. Dry run (test mode), then post. A refused block posts nothing.

## Check it

- The next bill is lower by the amount (up to one installment), or the next due date moved and principal fell
  by the excess.
- The installment amount is unchanged.

## What else follows

- BR-0076: written notice to the insured of the date and amount of the next payment due after the credit
  (25.56(a)), the same day (BR-0029).
- BR-0076 on an autopay loan: hold it for Tripp until autopay is fixed (TD-0043). Adding E to the subscription's
  `pending_credit_amount` is what TD-0037 turns into pay-ahead or a second NLS posting.
- BR-0060 needs nothing else when it comes through the portal; ipf-borrower posts it.
- The borrower portal shows any PAYMENT as a payment; for a BR-0076 credit that reads as money the insured
  paid (TD-0033).
