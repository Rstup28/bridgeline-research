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
