# Business rules: payoff and refund stage

## BR-0026 Payoff is self-serve in the borrower portal, from a live figure that applies the Rule of 78s refund credit

```yaml
requirements: {TX: [TX-Q-0029, TX-Q-0030, TX-Q-0031]}
interpretations: [TX-I-0005]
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
effective: {from: 2026-12-13, to: 2026-12-14, applies_to_loans: all}
superseded_by: BR-0064
alternatives:
  - Apply the $5 floor to overpayments too. Rejected; keeping an insured's money needs a reason the statute gives.
```

Superseded on 2026-12-14 by BR-0064: an overpayment under $1 is not refunded (DEC-0017).

Decided by Tripp 2026-12-13. Drawn from settled C13 and Q-T15 (refunds within 20 days, by ACH to the account on file), which were
answered for refunds generally. The 20 days for an overpayment is our own choice; the statute's 20 days is
for a surplus after cancellation (TX-Q-0015).

## BR-0064 Any amount paid beyond what is owed is refunded by ACH within 20 days; none under DEC-0017's $1

```yaml
requirements: {TX: [TX-Q-0029]}
decisions: [DEC-0017]
trigger: financial_exposure
priorities:
  legal: Money we are not owed is the insured's. No statute sets a floor for money paid in error; the $1 is our choice, the same figure 342.353 uses for refunds under ch. 342.
  financial: No ACH sent for cents.
  agency: Neutral.
  insured: Gets the money back quickly, to the account they paid from, down to $1.
constraints: []
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives:
  - Refund every cent (BR-0027). Rejected; one $1 floor for every cash refund.
  - Apply the PFA's $5 floor. Rejected; that floor is for the refund credit of finance charge.
```

Supersedes BR-0027; only the floor changed. Tripp, 2026-12-14: "let's just add a $1 floor, I think that's
the typical state limit. replace all references to a floor on a refund with $1." The 20 days is our own
choice, from settled C13 and Q-T15; the statute's 20 days is for a surplus of return premium (TX-Q-0015, BR-0063).

## BR-0028 A refund we cannot deliver is held, and after three years reported and delivered to the Comptroller

```yaml
requirements:
  TX: [TX-Q-0032, TX-Q-0055]
trigger: legal_deadline
priorities: {legal: Prop. Code chs. 72 and 74; a missed report is a penalty exposure of its own., financial: Neutral;
    it is not our money., agency: Neutral., insured: Can still claim it from the Comptroller.}
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives: [Keep it on the books indefinitely. Not lawful.]
```

Settled C13. A refund is undeliverable when its ACH is returned and the insured cannot be reached for
another account. Each March 1 we list what we hold; anything three years past the last contact is
reported and delivered by July 1, with notice to the owner at least 60 days before if over $250.

## BR-0060 An insured's partial prepayment pays the next installment first, then the final installments

```yaml
requirements:
  TX: [TX-Q-0029, TX-Q-0033]
trigger: financial_exposure
priorities:
  legal: The statute sets no order for a partial prepayment, and no refund credit is due on one (342.353, through 651.158).
  financial: The next installment is always covered, and the rest shortens the loan instead of leaving months unpaid ahead of a tail.
  agency: The client's monthly payment stays the same.
  insured: Their next payment is made, and the extra brings the payoff date in.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Pay installments ahead (the next several due dates are skipped). Rejected; months with nothing due, then a tail.
  - Apply everything to the final installments. Rejected; the insured who pays more would still owe the next installment.
```

Tripp, 2026-12-13: "On partial prepayment by the borrower, we should first apply the payment to the next
installment and then the remainder to the final installments."

**How it posts in NLS** (tested in NLS test 2026-12-13, loans RPTEST-20261213-7 and -8). A plain PAYMENT
already does this: a $2,500 payment on a $1,045.79 installment paid the next installment, put the rest on
principal, moved the next due date forward one month and shortened the tail. Posting the installment and a
TC 220 for the remainder gave the same figures, so no special XML is needed. Two things to confirm before
relying on it: the tests left an interest-only last payment of $8.33, which must be checked against a
production loan. Production agrees so far: BPF-3374955's two $1,000 payments on a $524 installment each paid
one installment and put the rest on principal. No interest credit is owed (342.353).

Procedure: `procedures/nls-payments.md` (the XML, what NLS does with it, and the $8.33 line, which NLS
should credit itself when principal reaches zero).
