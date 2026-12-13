# Loan actions: payoff and refund stage

As read on 2026-12-13 (ipf-borrower 24d7864).

## LA-0030 The borrower portal shows a live payoff figure and takes payment of it

```yaml
stage: payoff-refund
what: The insured sees the payoff amount, with the Rule of 78s refund credit applied, and can pay it by ACH; a paid-in-full email follows.
to_whom: insured
when: At any time while the loan is open.
applies_to: every Texas loan
rules: [BR-0026]
build: partial
where: "ipf-borrower: calculatePayoffBalance (src/lib/nls/fetchLoanDetails.ts), payment/create, paid-in-full email"
proof: {system: ipf-portal DB, table: payments, field: created_at}
effective: {from: 2026-12-11, applies_to_loans: all}
```

Partial: the figure re-derives NLS's payoff display rather than reading it. Before the first payment it
counts days from the policy effective date; 342.351(c) counts from the date the loan was made. After the
first payment it means to keep interest through the next installment date, which is the Rule of 78s,
but it counts the interest already earned this period twice, overcharging by perdiem × days elapsed
(found in NLS test on 2026-12-13; fix is TD-0032). Not yet checked against NLS for a live loan (TD-0016).

## LA-0031 A payoff requested by phone or email is quoted the same day

```yaml
stage: payoff-refund
what: Ops quotes the same figure the portal shows, good through a stated date, and logs the contact.
to_whom: insured or co-obligor
when: The day the request arrives.
applies_to: every Texas loan
rules: [BR-0026]
build: manual
where: "ops, from the borrower portal figure or NLS"
proof: none
effective: {from: 2026-12-11, applies_to_loans: all}
```

The contact log (LA-0021, TD-0010) will be its proof.

## LA-0032 An overpayment is refunded by ACH within 20 days

```yaml
stage: payoff-refund
what: Any amount received beyond what the loan owes is refunded in full by ACH to the insured's account on file.
to_whom: insured
when: Within 20 days of receiving it.
applies_to: every Texas loan with a credit balance
rules: [BR-0027]
build: manual
where: "no refund flow in ipf-borrower; ops by hand"
proof: none
effective: {from: 2026-12-13, applies_to_loans: all}
```
