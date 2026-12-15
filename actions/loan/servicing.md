# Loan actions: servicing stage

As read on 2026-12-13.

## LA-0033 The insured is emailed when the balance or the schedule changes

```yaml
stage: servicing
what: An email to the insured the day a late charge is assessed, a payment is returned or reversed, a refund is credited, or the schedule changes.
to_whom: insured
when: The same day as the change.
applies_to: every Texas loan
rules: [BR-0029]
build: partial
where: "ipf-servicing: late_fee_assessed email (T+11); ipf-borrower: failed-payment email, payment confirmations; nothing for a schedule change or a change made by hand in NLS"
proof: {system: ipf-portal DB, table: communication_outbox, field: sent_at}
effective: {from: 2026-12-13, applies_to_loans: all}
```

The failed-payment email is sent by ipf-borrower and logged in
`application_emails`, not `communication_outbox`.

## LA-0034 An endorsement is financed by Memorandum of Agreement, with written disclosures before the first amended payment

```yaml
stage: servicing
what: The agent and insured sign the Memorandum of Agreement; the insured receives the eleven 651.154(b) figures in writing before the first payment of the amended schedule; NLS is updated and the insured is told (LA-0033).
to_whom: insured, agent
when: Before the first scheduled payment of the amended loan.
applies_to: every Texas loan with an endorsement financed
rules: [BR-0030]
build: manual
where: "no system support (settled T11); ops by hand"
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

## LA-0035 Mid-term return premium is credited the day it arrives and the insured is told

```yaml
stage: servicing
what: When an insurer returns premium on a live loan (an audit, a coverage reduction, a policy cancelled
  by the insured mid-term), the amount is posted in NLS the day it arrives, the schedule or balance is
  adjusted, and the insured and the agent are told the new figures.
to_whom: insured, agent
when: The day the return premium arrives.
applies_to: every Texas loan with return premium while the loan is live
rules: [BR-0029, BR-0078]
build: manual
where: "procedures/nls-return-premium.md and procedures/scripts/return_premium.py (by hand in NLS); notice and autopay not built (TD-0033)"
proof: none
effective: {from: 2026-12-13, applies_to_loans: all}
```

## LA-0046 An offset of a mistaken payment is preceded by a written notice to the insured

```yaml
stage: servicing
what: Before any money paid to an insured by mistake is offset against the account, the insured is told in writing; a copy goes in the loan's file.
to_whom: insured
when: Before the offset.
applies_to: every Texas loan with a mistaken payment
rules: [BR-0079]
build: manual
where: "ops by hand"
proof: none
effective: {from: 2026-12-13, applies_to_loans: all}
```

## LA-0048 An overcharge we find is credited to the insured's next payments, and the insured is told

```yaml
stage: servicing
what: An error of ours in the insured's favour is posted in NLS as one PAYMENT of the overcharge, the day it is found; the insured is told in writing the date and amount of the next payment due; on an autopay loan the next debit is lowered by the same amount.
to_whom: insured
when: The day the error is found.
applies_to: every Texas loan
rules: [BR-0076, BR-0029]
build: manual
where: "procedures/nls-payments.md (by hand in NLS; pending credit set by hand in ipf-borrower); notice not built"
proof: none
effective: {from: 2026-12-14, applies_to_loans: all}
```

## LA-0054 An overcharge in the amount financed is credited and the insured is told the new schedule

```yaml
stage: servicing
what: When we find that a signed PFA financed more than it should (a binder bound for less, a premium, tax or fee calculated wrong, an agency or billing party paid too much), the overcharge and its finance charge credit are posted in NLS, every remaining installment is lowered, and the insured and the agent are told the new figures.
to_whom: insured, agent
when: The day the overpayment comes back, or at once (effective day 0) when the premium was not yet paid out.
applies_to: every Texas loan with an overcharge in the amount financed
rules: [BR-0078, BR-0029]
build: not_built
where: "procedures/nls-return-premium.md by hand once TD-0039's NLS pressure test passes; ipf-portal returns a split loan's lower total to the warehouse but leaves the loan to be corrected in NLS by hand (AcceptTotalDialog); notice not built (TD-0033); autopay first (TD-0043)"
proof: none
effective: {from: 2026-12-15, applies_to_loans: all}
```

The decision tree's call 11. Governed by BR-0078 since 2026-12-15 (it replaced BR-0075 with the same steps).
