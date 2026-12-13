# Texas requirements: delinquency stage

From the first missed installment until the loan is cured or goes to cancellation: the default (late)
charge, other fees, and how we collect.

## TX-Q-0019 The default charge is at most 5% of the scheduled installment, once per installment

```yaml
provisions: [TX-P-0037, TX-P-0038, TX-P-0042, TX-P-0043, TX-P-0044]
questions: [OQ-0003]
topic: delinquency.default_charge.max_percent
value: 5
effective: {from: 2005-04-01, applies_to_loans: all}
```

Only because the PFA provides for it (TX-P-0037 (§651.159)) and states the amount or method (TX-P-0038
(§651.152)). At most five cents per $1 of the scheduled installment, not of the amount unpaid (TX-P-0042
(§342.203)), and only once on the same installment (TX-P-0043 (§342.203)). It may be collected when it
accrues or later (TX-P-0044 (§342.205)). 342.203 is the only authority; the commercial-loan charge in
306.006 is not used (OQ-0003, Tripp 2026-12-13).

## TX-Q-0020 The default charge only on day 11 or later, counting Sundays and holidays

```yaml
provisions: [TX-P-0039, TX-P-0040, TX-P-0041]
topic: delinquency.default_charge.earliest_day
value: 11
effective: {from: 2005-04-01, applies_to_loans: all}
```

Any part of the installment must remain unpaid "after the 10th day after the date on which the
installment is due, including Sundays and holidays" (TX-P-0039 (§342.203)). So the earliest day is the
11th calendar day after the due date. The same trigger applies whichever interest method the loan uses
(TX-P-0040 (§342.203), TX-P-0041 (§342.203)).

## TX-Q-0021 No other charge or fee unless chapter 651 authorizes it

```yaml
provisions: [TX-P-0036, TX-P-0045, TX-P-0046, TX-P-0047, TX-P-0076]
questions: [OQ-0005]
topic: delinquency.other_charges
effective: {from: 2005-04-01, applies_to_loans: all}
```

651.108 bars any charge or fee on a PFA that chapter 651 does not authorize (TX-P-0036 (§651.108)). The
$30 processing fee for a dishonored payment exists in general law (TX-P-0046 (§3.506), TX-P-0045
(§306.006)), and whether it reaches a PFA was OQ-0005. An unauthorized charge can forfeit every charge on the loan and cost twice the charge
(TX-P-0076 (§651.166)). Over-restriction is as wrong as over-permission:
the text does not clearly bar it. We do not charge it, on Pipkin's advice (OQ-0005, Tripp
2026-12-13; BR-0020).

## TX-Q-0022 We collect only by lawful means, without unfair debt collection practices

```yaml
provisions: [TX-P-0048]
topic: delinquency.collection_conduct
effective: {from: 1995-05-17, applies_to_loans: all}
```

Before using the power of attorney, we may use only remedies Texas law authorizes, and no unfair debt
collection practices (TX-P-0048 (§25.60)).

## TX-Q-0023 Every collection contact is recorded

```yaml
provisions: [TX-P-0049]
topic: delinquency.contact_log
effective: {from: 1995-05-17, applies_to_loans: all}
```

Each oral or written contact made to collect late payments, and each contact the insured makes with us,
is recorded with the date, method, the party contacted, who started it and the essence of what was said,
readably (TX-P-0049 (§25.61)). Our delinquency emails are collection contacts.
