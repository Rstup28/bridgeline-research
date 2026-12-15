# Superseded records: decisions

Records replaced by a newer one, kept so a loan can be traced to the rule that governed it and the
history stays readable. Never cite one from a live record: `tools/corpus.py check` fails on it. Each record
names its replacement in `superseded_by`.

<!-- from funding.md -->
## DEC-0010 The NOPFA is mailed at funding, and never later than 30 days after the insured signs

```yaml
value: 30
unit: days after the insured signs (latest mailing day)
bound: {TX: {requirement: TX-Q-0025, direction: max}}
options:
  - {value: 30, note: "The rule's own limit, counted from the insured's signature. Mail at funding; if funding is late, mail anyway by day 30."}
  - {value: 25, note: "Five days of margin for vendor and printing delays."}
recommendation: 30
choice: 30
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, to: 2026-12-13, applies_to_loans: all}
superseded_by: DEC-0019
```

Settled C1: send at funding, never later than 30 days after the insured signs, without a policy number if
one is not yet known.

<!-- from origination.md -->
## DEC-0016 We decide whether a signed PFA is acceptable within 3 working days of receiving it

```yaml
value: 3
unit: working days after the insured signs (Monday to Friday, not federal bank holidays)
bound:
  TX: {requirement: TX-Q-0044, direction: max}
options:
- {value: 1, note: Same next-day review as payouts (DEC-0011); more margin.}
- {value: 3, note: The rule's limit.}
recommendation: 1
choice: 3
decider: Tripp
effective: {from: 2026-12-13, to: 2026-12-14, applies_to_loans: all}
decided: 2026-12-13
superseded_by: DEC-0018
```

Decided by Tripp 2026-12-13 at the rule's own limit, with no build. Everything that could make a PFA
unacceptable is checked before it is sent, so in practice a signed PFA is never returned. If one ever is,
it goes back to the agent with the reason within 3 working days of the insured's signature.

