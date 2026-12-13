# Business rules: delinquency stage

## BR-0013 The default charge is 5% of the scheduled installment, on day 11, once per installment

```yaml
requirements: {TX: [TX-Q-0019, TX-Q-0020]}
decisions: [DEC-0008, DEC-0009]
questions: [OQ-0003, OQ-0004]
trigger: financial_exposure
priorities:
  legal: Within 342.203, the only late-charge authority for a PFA (OQ-0003, Tripp 2026-12-13); never before day 11, never twice.
  financial: The charge compensates late payment and encourages paying before cancellation.
  agency: The agent is copied on the T+11 email.
  insured: Told the amount the day it is charged.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives:
  - Use 306.006 as the authority. Rejected; 342.203 is the only authority (OQ-0003, answered 2026-12-13).
```

NLS assesses it (late-loan event at 11 days past due). The check that matters is NLS's charge against
this rule: date, amount and count per installment.

## BR-0014 No NSF or returned-payment fee is charged until OQ-0005 is answered

```yaml
requirements: {TX: [TX-Q-0021]}
questions: [OQ-0005]
trigger: legal_deadline
priorities:
  legal: 651.108 bars any fee chapter 651 does not authorize; the authority for this one is unsettled.
  financial: $30 per returned payment; small against the risk of a 651.166 forfeiture of all charges.
  agency: Neutral.
  insured: Not charged a fee we may not be entitled to.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, to: 2026-12-13, applies_to_loans: all}
superseded_by: BR-0020
alternatives:
  - Charge the $30 the PFA mentions. Held until OQ-0005.
```

Settled C7. The PFA still says "$30 or the maximum amount permitted by law, whichever is less"; nothing
is charged under it for now.

## BR-0015 The insured gets a daily email from T+1 to T+15, the agent on set days

```yaml
requirements: {TX: [TX-Q-0022, TX-Q-0023]}
trigger: experience_reminder
priorities:
  legal: Each email is a collection contact; the wording must stay within lawful collection (25.60) and they are logged (25.61).
  financial: Steady pressure to cure before cancellation.
  agency: Copied at T+1, T+3, T+5, T+7, T+10 and daily from T+11, so they can help the client pay.
  insured: Many chances to pay before cover is at risk; milestone emails at T+1, T+11 (late charge) and T+15 (final notice).
constraints: []
decider: Tripp
decided: 2026-06-30
effective: {from: 2026-06-30, applies_to_loans: all}
alternatives:
  - Milestone emails only (T+1, T+11, T+15). Replaced by the daily ladder.
```

Cancellation SOP of 2026-06-30, section 4.2. Only for loans whose down payment has settled. The T+16
email is BR-0005 (cancellation stage).

## BR-0016 One collection contact log per loan, written the same day

```yaml
requirements: {TX: [TX-Q-0023, TX-Q-0022]}
trigger: legal_deadline
priorities:
  legal: 25.61 asks for a record of every contact, both ways; 25.60 is easier to show with one.
  financial: The log is our evidence if a shortfall or cancellation is disputed.
  agency: Neutral.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Rely on the email outbox and memory for calls. Rejected; calls and inbound emails would go unrecorded.
  - Notes on the loan in NLS. Rejected by Tripp 2026-12-13; the admin portal is where the team works the loan.
```

Decided by Tripp 2026-12-13. The log lives on the loan in the admin portal. Outbound emails appear in
it from the system; calls and inbound emails are entered by hand the same day with the five fields of
25.61: date, method, party contacted, who started it, and what was said. Building it is TD-0010.

## BR-0020 No NSF or returned-payment fee is charged on a Texas loan

```yaml
requirements: {TX: [TX-Q-0021]}
trigger: legal_deadline
priorities:
  legal: Counsel (Pipkin) advised against it; 651.108 bars any fee chapter 651 does not authorize.
  financial: $30 per returned payment; small against the risk of a 651.166 forfeiture of all charges.
  agency: Neutral.
  insured: Never charged this fee.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Charge the $30 the PFA mentions. Rejected on Pipkin's advice.
```

Replaces BR-0014, which held the fee until OQ-0005 was answered. Answered 2026-12-13: never, in
Texas. Other states may permit one; each state's own analysis decides it there. The PFA
still mentions the fee; whether to take it out is for the next PFA revision. Pipkin's written advice is
to be filed (TD-0006).
