# Texas interpretations: origination stage

## TX-I-0008 The compensation disclosure printed in our PFA discharges every paid agent's 651.110(f) duty; the 2% test is per agent, against the amount financed

```yaml
provisions: [TX-P-0088, TX-P-0089]
reading: The (f)(1) and (f)(2) disclosures may be made in the PFA itself for each agent we pay (retail agency and wholesaler), with the insured's acknowledgment and the agent's adoption; the 2% threshold is tested per agent on that agent's own compensation over the amount financed; compensation is computed on accepted PFAs and never advanced.
why: Counsel (Womble Bond Dickinson) confirmed each point in writing.
decided_by: counsel
counsel: COUNSEL-TX-2026-07-20#2
privileged: true
status: counsel-confirmed
```

COUNSEL-TX-2026-07-08#3 (per agent), COUNSEL-TX-2026-07-15#1 (the PFA can carry both disclosures; no
advances), COUNSEL-TX-2026-07-20#1 (wording, acknowledgment, adoption language for each agent's
agreement) and COUNSEL-TX-2026-07-20#2 (sufficiency, denominator, dynamic field). One point is not
settled: the memo says a party other than the retail agent "should include an entity name", but
counsel's own PFA of 2026-07-28 says "the wholesale broker through which your coverage was placed",
which is what we print (OQ-0019).

## TX-I-0009 The $1,000 test for agent signing is on base premium, before taxes and fees

```yaml
provisions: [TX-P-0078]
reading: An agent may sign for the insured only when the financed policies' premium before taxes and fees exceeds $1,000; the agency agreement is the proof of the agent's authority.
why: The conservative reading of "premiums"; settled by Tripp (C8). Taxes and fees are not premium.
decided_by: Tripp
privileged: false
status: working
```

Settled C8 (2026-12-10). Built as `agentMaySignForInsured` in ipf-portal. This reading is for the $1,000 test only;
for financing and premium decreases, financed taxes and fees are premium (TX-I-0013).

## TX-I-0010 A PFA whose policy number is still to come is complete when every required content is filled in

```yaml
provisions: [TX-P-0083, TX-P-0084, TX-P-0079]
reading: 651.151(c)(4) asks for a description of each insurance contract, not a policy number. A PFA that names the carrier, coverage, term and premium of each policy is fully completed even if a policy number follows, provided the agent attests it will be supplied and no line is left blank.
why: Over-restriction is as wrong as over-permission; nothing in 651.156 or 651.164(c)(2) names the policy number. The PFA's own notice tells the insured not to sign with a blank space, so a missing number must read as a stated placeholder, not a blank.
decided_by: Tripp
privileged: false
status: working
questions: [OQ-0018]
```

Our reading, not counsel's. It is how the portal works today (missing-policy attestation, BRI-361, and
`agreements.missing_policy_details`). Worth one line from counsel (OQ-0018).
