# Decisions: delinquency stage

## DEC-0008 The default charge is assessed on day 11 after the due date

```yaml
value: 11
unit: calendar days after the installment due date
bound: {TX: {requirement: TX-Q-0020, direction: min}}
options:
  - {value: 11, note: "The first lawful day. The SOP and NLS's late-loan event both use it."}
  - {value: 15, note: "Later; more goodwill, less pressure to pay before cancellation."}
recommendation: 11
choice: 11
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
```

Settled C4; 342.203 confirmed as the only authority (OQ-0003, Tripp 2026-12-13). Priorities: the law allows day 11; financial protection favours charging then; the
T+11 email tells the insured the same day.

## DEC-0009 The default charge is 5% of the scheduled installment

```yaml
value: 5
unit: percent of the scheduled installment
bound: {TX: {requirement: TX-Q-0019, direction: max}}
options:
  - {value: 5, note: "The 342.203 maximum; what the PFA and the T+11 email state."}
  - {value: 0, note: "Waive it. Kinder to the insured; removes the incentive to pay before day 11."}
recommendation: 5
choice: 5
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
```

Settled C4: 342.203 is the only authority (OQ-0003, answered 2026-12-13).
