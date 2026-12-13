# Business rules: payoff and refund stage

## BR-0026 Payoff is self-serve in the borrower portal, from a live figure that applies the Rule of 78s refund credit

```yaml
requirements: {TX: [TX-Q-0029, TX-Q-0030, TX-Q-0031]}
interpretations: [TX-I-0005]
questions: [OQ-0013]
trigger: experience_reminder
priorities:
  legal: The figure must give the refund credit 342.351 requires; quoting it on demand is 25.46.
  financial: The figure is what NLS would collect; no write-offs from a wrong quote.
  agency: Neutral; the insured can pay off without the agent.
  insured: Can see and pay the payoff amount at any time without asking.
constraints: []
decider: Tripp
decided: 2026-12-11
effective: {from: 2026-12-11, applies_to_loans: all}
alternatives:
  - Quote payoffs by hand on request. Kept only for requests by phone or email (LA-0031).
```

Settled Q-T8 (self-serve payoff) and the refund method Tripp chose on 2026-01-08 on counsel's advice. A
request by phone or email is answered with the same figure, and logged (BR-0016).

## BR-0027 Any amount paid beyond what is owed is refunded in full by ACH within 20 days

```yaml
requirements: {TX: [TX-Q-0029]}
trigger: financial_exposure
priorities:
  legal: Money we are not owed is the insured's; no floor applies to an overpayment (651.158(b)'s $5 is about the refund credit, not money paid in error).
  financial: Neutral.
  agency: Neutral.
  insured: Gets the money back quickly, to the account they paid from.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Apply the $5 floor to overpayments too. Rejected in this draft; keeping an insured's money needs a reason the statute gives.
```

Decided by Tripp 2026-12-13. Drawn from settled C13 and Q-T15 (refunds within 20 days, by ACH to the account on file), which were
answered for refunds generally. The 20 days for an overpayment is our own choice; the statute's 20 days is
for a surplus after cancellation (TX-Q-0015).

## BR-0028 A refund we cannot deliver is held, and after three years reported and delivered to the Comptroller

```yaml
requirements: {TX: [TX-Q-0032]}
trigger: legal_deadline
priorities:
  legal: Prop. Code chs. 72 and 74; a missed report is a penalty exposure of its own.
  financial: Neutral; it is not our money.
  agency: Neutral.
  insured: Can still claim it from the Comptroller.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives:
  - Keep it on the books indefinitely. Not lawful.
```

Settled C13. A refund is undeliverable when its ACH is returned and the insured cannot be reached for
another account. Each March 1 we list what we hold; anything three years past the last contact is
reported and delivered by July 1, with notice to the owner at least 60 days before if over $250.
