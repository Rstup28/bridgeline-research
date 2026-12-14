# Decisions: funding stage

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

## DEC-0011 Ops is alerted when a payout has waited one business day for approval or for a payee

```yaml
value: 1
unit: business days (Monday to Friday, not federal bank holidays)
options:
  - {value: 1, note: "Leaves four of the five working days to fix it."}
  - {value: 2, note: "Fewer alerts; less time left inside the five days."}
recommendation: 1
choice: 1
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
```

Settled A4 (Modern Treasury approval, plus a daily approval queue), A5 (held with no payee; Tripp clears)
and C23 (working days).

Note, 2026-12-14: the five-working-day payment clock is retired (BR-0072); the one-business-day alert stands
on its own. A payout held with no payee goes to ops (BR-0074).

## DEC-0019 The NOPFA is mailed once the insurer's policies are verified and paid, and never later than 25 days after countersignature

```yaml
value: 25
unit: calendar days after the agency countersigns (latest mailing day)
bound: {TX: {requirement: TX-Q-0025, direction: max}}
options:
  - {value: 30, note: "The rule's own limit. No margin for printing and mail."}
  - {value: 25, note: "Five days left for the vendor and the post; ops alerted daily from day 23."}
recommendation: 25
choice: 25
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
```

Tripp, 2026-12-13: send it at day 25 "to give us max time", printing the policy numbers as "TBD" when they
are still missing, as the PFA does. Counted from countersignature (TX-I-0011). Replaces DEC-0010.
