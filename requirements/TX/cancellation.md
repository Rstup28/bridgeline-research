# Texas requirements: cancellation stage

What Texas law asks of us (or of others, where we have to track it) when a loan goes to cancellation:
the notice of intent to cancel (NOITC), the notice of cancellation (NOC), the return of unearned
premium and commission, the refund of any surplus and the collection of any shortfall.

`value` is the number the requirement sets, where it has one; decision records are checked against it.

## TX-Q-0001 We cancel only for a missed payment, and only by the NOITC-then-NOC steps

```yaml
provisions: [TX-P-0001, TX-P-0002]
interpretations: [TX-I-0003]
topic: cancellation.grounds
effective: {from: 2005-04-01, applies_to_loans: all}
```

The power to cancel comes from the PFA's power of attorney (TX-P-0001 (§651.160)), and it can be used
only because the insured failed to pay "at the time and in the amount provided in the agreement",
following 651.161 step by step (TX-P-0002 (§651.161)). Counsel's reading of which missed payments
count is TX-I-0003.

## TX-Q-0002 NOITC mailed to the insured, with a cure date at least 10 days after mailing

```yaml
provisions: [TX-P-0003, TX-P-0029]
interpretations: [TX-I-0001]
topic: cancellation.noitc.min_days
value: 10
effective: {from: 2005-04-01, applies_to_loans: all}
```

The date printed on the NOITC can't be earlier than the 10th day after the day the notice is actually
mailed (TX-P-0003 (§651.161), TX-P-0029 (§25.58)). The clock runs from mailing, so a notice generated
on one day and mailed later must still clear 10 days from the real mailing date.

## TX-Q-0003 A copy of the NOITC is mailed to the agent

```yaml
provisions: [TX-P-0004, TX-P-0029]
interpretations: [TX-I-0001]
topic: cancellation.noitc.agent_copy
effective: {from: 2005-04-01, applies_to_loans: all}
```

The agent or broker named in the PFA gets a mailed copy (TX-P-0004 (§651.161), TX-P-0029 (§25.58)).

## TX-Q-0004 The NOITC is titled and contains what 25.31(f) lists, and we keep evidence it was mailed

```yaml
provisions: [TX-P-0023, TX-P-0029]
topic: cancellation.noitc.content
effective: {from: 1995-05-17, applies_to_loans: all}
```

Title "Notice of Intent to Cancel"; insured's and agent's names and mailing addresses, date of
mailing, date of cancellation, policy number, payment due, and late payment due if more than ten days
past due (TX-P-0023 (§25.31)). If the policy is later cancelled, we must be able to show an examiner the
notice was mailed (TX-P-0029 (§25.58)).

## TX-Q-0005 The NOC goes to the insurer only after the NOITC's date has passed

```yaml
provisions: [TX-P-0005, TX-P-0031]
topic: cancellation.noc.not_before
effective: {from: 2005-04-01, applies_to_loans: all}
```

We may mail the NOC to the insurer only after the cure date printed on the NOITC (TX-P-0005
(§651.161), TX-P-0031 (§25.59)). The test is the printed date, not the mailing date plus 10.

## TX-Q-0006 The NOC is also mailed to the insured and the agent, and filed

```yaml
provisions: [TX-P-0006, TX-P-0031]
interpretations: [TX-I-0001]
topic: cancellation.noc.copies
effective: {from: 2005-04-01, applies_to_loans: all}
```

The insured at its last known address and the agent named in the PFA each get the NOC by mail
(TX-P-0006 (§651.161)); a copy goes to the insured's permanent account file (TX-P-0031 (§25.59)).

## TX-Q-0007 The NOC is titled, contains what 25.31(g) lists, and tells the insurer it has 60 days

```yaml
provisions: [TX-P-0024, TX-P-0031, TX-P-0034]
interpretations: [TX-I-0002]
topic: cancellation.noc.content
effective: {from: 1995-05-17, applies_to_loans: all}
```

Title "Notice of Cancellation"; insured's, agent's and insurer's names and mailing addresses, date of
mailing, date of cancellation, policy number (TX-P-0024 (§25.31)); and a statement that the insurer has
60 days from the policy cancellation date to return the gross unearned premium (TX-P-0034 (§25.63)).

## TX-Q-0008 TMLIUA policies: copies of the NOITC and the cancellation request go to TMLIUA

```yaml
provisions: [TX-P-0030, TX-P-0032]
topic: cancellation.tmliua_copies
effective: {from: 1995-05-17, applies_to_loans: all}
```

Only for a policy written through the Texas Medical Liability Insurance Underwriting Association
(TX-P-0030 (§25.58), TX-P-0032 (§25.59)).

## TX-Q-0009 The policy's cancellation date is the later of the day after the insurer receives the NOC and the date on it

```yaml
provisions: [TX-P-0031, TX-P-0007, TX-P-0033]
topic: cancellation.effective_date
effective: {from: 1995-05-17, applies_to_loans: all}
```

Unless the policy or other law says otherwise (TX-P-0031 (§25.59)). Third-party notice requirements can
push it later; the insurer handles those (TX-P-0007 (§651.161), TX-P-0033 (§25.62)). This date starts
the 651.162 clocks, and the insurer's receipt of the NOC starts the 25.10 clock, so we need both.

## TX-Q-0010 The insurer returns unearned premium directly to us within 60 days

```yaml
provisions: [TX-P-0008, TX-P-0009, TX-P-0018, TX-P-0035]
topic: cancellation.unearned_premium.insurer_days
value: 60
effective: {from: 2005-04-01, applies_to_loans: all}
```

A duty on the insurer that we track. Two clocks: before the 61st day after the cancellation date
(TX-P-0009 (§651.162)), and within 60 days of the insurer receiving the NOC, 90 if an audit is needed
(TX-P-0018 (§25.10)). Payment to an agent, or through an agent's account current, is not payment to us
(TX-P-0035 (§25.64)). It applies to every Texas loan because our PFA carries a power of attorney
(TX-P-0008 (§651.162)).

## TX-Q-0011 Unearned commission reaches us by day 90 from the agent, or day 120 from the insurer

```yaml
provisions: [TX-P-0010, TX-P-0011, TX-P-0021]
questions: [OQ-0006]
topic: cancellation.unearned_commission.agent_days
value: 90
effective: {from: 2005-04-01, applies_to_loans: all}
```

If the insurer holds back unearned commission and tells the agent to pay us, the agent has until the
90th day after the cancellation date; failing that, the insurer pays before the 121st day (TX-P-0010
(§651.162)). For TWIA, TAIPA and TMLIUA policies the agent alone owes it, within 60 days of being told
of the cancellation (TX-P-0011 (§651.162), TX-P-0021 (§25.10)). Our NOC keeps its own 60-day ask, but
our demands follow this schedule (OQ-0006, answered 2026-12-13).

## TX-Q-0012 If the insurer pays the producing agent, the insurer stays liable only if we gave the NOPFA

```yaml
provisions: [TX-P-0012, TX-P-0013, TX-P-0019]
topic: cancellation.unearned_premium.via_agent
value: 120
effective: {from: 2005-04-01, applies_to_loans: all}
```

An insurer (other than the three plans) may pay the unearned premium to the producing agent. If the
agent hasn't paid us by day 90, the insurer must by day 120, but only where we gave the 651.165 notice
(TX-P-0012 (§651.162)). Without it, payment to the agent discharges the insurer (TX-P-0013 (§651.162)),
and the 120-day period runs from the effective date of cancellation (TX-P-0019 (§25.10)). The NOPFA
(funding stage) is what keeps this money collectable.

## TX-Q-0013 A surplus lines agent returns gross unearned premium within 60 days of notice of cancellation

```yaml
provisions: [TX-P-0022]
questions: [OQ-0011]
topic: cancellation.unearned_premium.surplus_lines_agent_days
value: 60
effective: {from: 1995-05-17, applies_to_loans: all}
```

Where we funded a surplus lines premium or told the surplus lines agent it is financed (TX-P-0022
(§25.11)). Most of our policies are surplus lines.

## TX-Q-0014 Finance charge stops on returned premium the day we receive it

```yaml
provisions: [TX-P-0026]
topic: cancellation.return_premium.finance_charge_stop
effective: {from: 1995-05-17, applies_to_loans: all}
```

On the part of the balance equal to the returned premium (TX-P-0026 (§25.53)).

## TX-Q-0015 Any surplus goes back to the insured within 20 days of receipt; none under $5

```yaml
provisions: [TX-P-0014, TX-P-0020, TX-P-0017]
topic: cancellation.surplus_refund.days
value: 20
effective: {from: 1995-05-17, applies_to_loans: all}
```

If returned premium exceeds what the insured owes, we refund the excess (TX-P-0014 (§651.162)) within
20 days of receiving the returned premium from the insurer or agent (TX-P-0020 (§25.10)). Under $5 the
insured is not entitled to it. Failing to return amounts due is a ground to revoke or suspend our
licence (TX-P-0017 (§651.204)).

## TX-Q-0016 A shortfall is collectable only if we did not delay the close-out

```yaml
provisions: [TX-P-0028]
topic: cancellation.deficiency.no_delay
effective: {from: 1995-05-17, applies_to_loans: all}
```

We may require the insured to pay what the gross unearned premium doesn't cover, only if we did not
delay closing out the loan to create more debt (TX-P-0028 (§25.57)).

## TX-Q-0017 After acceleration for default we earn only the PFA's post-maturity rate, or 6%

```yaml
provisions: [TX-P-0027, TX-P-0015, TX-P-0016]
questions: [OQ-0012]
topic: cancellation.post_acceleration_rate
value: 6
effective: {from: 1995-05-17, applies_to_loans: all}
```

On acceleration because of payment default we may earn and collect only "the lawful rate stipulated
in the premium finance agreement as interest after maturity (or 6.0% per annum as authorized by law)"
(TX-P-0027 (§25.54)). Accelerating for default is lawful; arbitrary acceleration without default is not
(TX-P-0015 (§651.164)). Whether our live PFA stipulates a rate is OQ-0012; until then 6% is the figure
we can be sure of. `value` is that fallback.

## TX-Q-0018 A reinstatement request uses a form with the boldface disclaimer

```yaml
provisions: [TX-P-0025]
topic: cancellation.reinstatement_form
effective: {from: 1995-05-17, applies_to_loans: all}
```

The form names insured, agent and insurer and says in boldface that only a reinstatement has been
requested and we cannot reinstate the policy (TX-P-0025 (§25.31)).
