# Procedure: posting return premium on a live loan in NLS, until the system does it

Carries out BR-0078 (which replaced BR-0062 and BR-0075 on 2026-12-15) for LA-0035 and LA-0054. Written 2026-12-14 from tests in NLS test on 2026-12-13
(`workflows/return-premium/notes/nls-runs-2026-12-13.txt`, loans RPTEST-20261213-20 to -27). Whoever applies
BR-0078 by hand or builds it follows this page and `scripts/return_premium.py`.

## 1. Check it is BR-0078

- The money came from the insurer (or the agent passing it on) for a premium decrease on a loan that is still
  live. Cash we collected by mistake is BR-0076; the insured's own extra payment is BR-0060.
- An overcharge in the amount financed is BR-0078 too, effective the day the money comes back (day 0, k the
  full term, if the premium was never paid out); its posting is not yet tested (TD-0039), so do not post one
  from this page until it is.
- Autopay first: until TD-0043 is fixed, take any case on an autopay loan to Tripp.
- If the new installment would be zero or less, the credit pays the loan off (BR-0078) at the formula's balance,
  below NLS's own payoff. That posting is not tested (TD-0044): stop and take it to Tripp. The script stops on
  this case.
- Installments due after the effective date but paid or billed at the old amount: the difference goes to the
  next payments (BR-0076, `procedures/nls-payments.md`).
- A loan already cancelled (accelerated) is not this page (OQ-0028).

## 2. Gather the inputs

| Input | Where |
|---|---|
| R, the return premium | the insurer's remittance |
| Day received | the day the money reached our account; this is the effective date (25.52) |
| Current installment | NLS payment-info (`Next_Payment_Total_Amount` when nothing is past due), or the PFA |
| APR | the signed PFA; check it matches NLS's interest rate on the loan (TD-0035) |
| First due date and term | the PFA schedule |
| Unearned interest | NLS `Addonint_Remaining` on the day received |
| Next bill already generated? | NLS transactions: a TC 120/122 billing for the next due date after the day received (NLS bills about 10 days ahead) |

## 3. Compute and build the XML

    python3 procedures/scripts/return_premium.py --loan {loan} --received {MM/DD/YYYY} --return {R} \
        --installment {installment} --apr {APR} --first-due {MM/DD/YYYY} --term {n} \
        --unearned {Addonint_Remaining} --payoff {payoff} [--next-billed] --ref {reference}

It prints k, the new installment, the finance charge credit, the expected schedule and this block:

    <NLS CommitBlock="1" EnforceTagExistence="1">
      <TRANSACTIONS>
        <TRANSACTIONCODE TransactionCode="220" LoanNumber="{loan}" EffectiveDate="{day received}" Amount="{R}" PaymentMethodReference="{ref}-principal" />
        <TRANSACTIONCODE TransactionCode="308" LoanNumber="{loan}" EffectiveDate="{day received}" Amount="{C}" PaymentMethodReference="{ref}-interest" />
      </TRANSACTIONS>
      <LOAN UpdateFlag="1" LoanNumber="{loan}" PaymentAmount="{new installment}" />
    </NLS>

- TC 220 Principal Reduction (DR 1015 / CR 1200) takes R off principal.
- TC 308 Unearned Addon Interest Reduction (DR 2120 / CR 1250) takes the credit off the precomputed interest.
  Not TC 222, which makes the interest balance negative.
- `PaymentAmount` sets every installment NLS has not yet billed. NLS puts any rounding cents on the last one.
- In the last period or two the credit can exceed the unearned interest; the script then caps the TC 308 and
  adds the rest to the TC 220.

## 4. Post it

NLS checks very little in this block (tested 2026-12-14 on RPTEST-20261213-28): it accepted
`PaymentAmount="abc"` and set the installment to 0.00, accepted a TC 308 larger than the unearned interest
(the unearned balance went negative), and accepted the same references twice. It does refuse a misspelled
attribute and a date after its today, and a refused block posts nothing. So:

1. Use the script's figures only; never type an amount into the XML by hand.
2. Search the loan's transactions for the two references. If either is there, stop: it is already posted.
3. Re-read `Addonint_Remaining` the day you post; if it changed, rerun the script.
4. The effective date may not be after NLS's own today ("GL Date should be ... <= Todays Date").
5. Post the block as a dry run (test mode). It must answer Success; it catches dates and attribute names,
   not wrong amounts.
6. Post it for real. There is no clean undo: REVERSEPAYMENT does not find a TC 308, and TC 310 restores the
   unearned balance but not the schedule. A wrong posting needs Nortridge.

## 5. Check it

Compared with an identical loan given no return (RPTEST-20261213-28 before the atomicity tests), the block
changed only: principal (-R), `Addonint_Remaining` (-C), the payoff (-R) and `Amortized_Payment_Amount` /
the next bill (the new installment). Rate, term, maturity and due dates did not change. It also records the
TC 220 in NLS payment history as a PAYMENT of R, and makes R the loan's last payment amount and the day
received its last payment date (see TD-0033: the borrower portal would show it as a payment).

- Next bill = the new installment, or the old amount if that bill was already generated.
- Sum of the future scheduled payments = the script's "still owed", plus anything past due.
- `Addonint_Remaining` fell by exactly C; principal fell by exactly the TC 220 amount.
- Past-due installments and late fees are unchanged (the return does not cure a delinquency).
- Maturity date unchanged.

## 6. Tell the insured and fix autopay (TD-0033)

- Send the insured the revised schedule from NLS, with the amount of the decrease, the effective date and the
  method (25.50(3)), the same day (BR-0029).
- Change the autopay subscription's monthly amount to the new installment, or the next debit takes the old one.

## 7. If the loan later ends early

NLS takes the credit off the last installments' interest, so its refund of unearned interest at a payoff or
cancellation is too low. Until TD-0034 is closed, recompute that refund on the reduced schedule and post the
difference as a TC 308 before closing the loan.
