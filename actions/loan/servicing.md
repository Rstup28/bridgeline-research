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

Rests on a proposed rule (BR-0029). The failed-payment email is sent by ipf-borrower and logged in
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
