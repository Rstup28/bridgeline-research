# Business rules: funding stage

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
effective: {from: 2026-12-10, applies_to_loans: all}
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
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives:
  - Rely on knowing we finance no county mutuals. Rejected; the system checks every carrier.
```

Settled A1 and T6: a county-mutual flag on the carrier; the release gate refuses paying an agency or MGA
for that carrier without a written authorization on file, and the NOPFA goes to the county mutual.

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

## BR-0057 We pay premium to the billing party, which may be the insurer, or to another payee when asked

```yaml
requirements: {TX: [TX-Q-0027]}
interpretations: [TX-I-0004]
trigger: financial_exposure
priorities:
  legal: No provision bars paying an insurer. When we do, 25.63(b)'s financing statement goes with the payment (TX-Q-0027).
  financial: Every payment still runs through the release gate and Modern Treasury approval, whoever the payee is.
  agency: The premium goes where the policy is billed, or where the agency asks, with no detour through the agency.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Never pay the insurer (BR-0023). Rejected; there is no hard prohibition, and some policies are billed by the insurer.
```

Tripp, 2026-12-13: "we will pay the insurer if that is the billing party or it is otherwise requested.
there's no hard prohibition on that". Replaces BR-0023. The payee is whoever bills the premium (agency,
wholesaler, MGA or insurer), or another party when the agency or billing party asks. A county mutual is
still notified and paid as BR-0022 requires.

A payment to an insurer carries the statement that the policy is financed and that we hold a power of
attorney (25.63(b)). The rule speaks of a check; we pay by ACH, so we send the statement with any
payment to an insurer rather than argue the difference.

## BR-0024 Every premium payout carries a statement that the policy is financed and that we hold a power of attorney

```yaml
requirements:
  TX: [TX-Q-0027]
interpretations: [TX-I-0004]
trigger: legal_deadline
priorities: {legal: Required by 25.63(b) when the payee is an insurer (BR-0057); counsel recommends it
    for every other payee too., financial: 'Another notice of our interest in the unearned premium, to
    the party that remits to the insurer.', agency: The agency sees the same statement the insurer gets.,
  insured: Neutral.}
constraints: []
decider: Tripp
status: proposed
deferred_to: disbursement and NOPFA redesign workstream
privileged: true
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: [Rely on the NOPFA to the insurer alone. Counsel called 25.63(b) arguably inapplicable to
    us.]
```

Drafted from counsel's recommendation (COUNSEL-TX-2026-01-07#3). Deferred by Tripp on 2026-12-13 to the
disbursement and NOPFA redesign. The hard part there is human: some agencies send binders and invoices
promptly and some do not, and the process has to work well for both.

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
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives:
  - Measure by hand when asked. Rejected; measure from production (A2).
```

Settled A2, A4, A5 and C23. The release gate decides when money may go; this rule is about how long it
takes. Whether a delay notice must go to the insured and the agent when the gate holds for the agency's
own missing step is OQ-0009 (meanwhile: send it).
