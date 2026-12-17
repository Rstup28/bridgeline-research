# Open questions: Global: legal, Texas

See [questions/README.md](../../README.md) for how this folder is organised.

## OQ-0002 Does 651.109 import only ch. 342's rate and charge ceilings, or also its conduct rules (342.451-.454, 342.501-.507)?

```yaml
legacy_ids: [C3]
status: open
meanwhile: 'Ceilings, default charge, refund credit only'
who_can_answer: counsel
depends: []
```

Does 651.109 import only ch. 342's rate and charge ceilings, or also its conduct rules (342.451-.454, 342.501-.507)?

## OQ-0004 Computation method required for the 18% route; does the default charge count toward the ceiling?

```yaml
legacy_ids: [C5]
status: open
meanwhile: 'Pending NLS accrual read'
who_can_answer: Tripp (NLS accrual read), then counsel
depends: []
```

Computation method required for the 18% route; does the default charge count toward the ceiling?

## OQ-0011 Per-program notice requirements (surplus lines, TWIA, TAIPA, TMLIUA). Being researched by the underwriting agent

```yaml
legacy_ids: [T7]
status: open
meanwhile: Surplus lines and TWIA policies get the general notices (LA-0022, LA-0005); a surplus lines
  agent's return of unearned premium follows TX-Q-0013. TAIPA and TMLIUA policies are not financed (BR-0056,
  BR-0041).
who_can_answer: underwriting research
depends: [TX-Q-0013, BR-0006]
```

Per-program notice requirements (surplus lines, TWIA, TAIPA, TMLIUA). Being researched by the underwriting agent.
Since 2026-12-13 TAIPA and TMLIUA policies are blocked at pricing (BR-0056, BR-0041), so only surplus lines and
TWIA remain open here.

## OQ-0029 Must we screen insureds and payees against OFAC's lists, and when?

```yaml
status: open
meanwhile: 'No screening. Tripp, 2026-12-17: deferred until a lender or partner tells us what it needs. The workflow keeps OFAC screening as a gate 4 condition with its switch off everywhere (BR-0080), so nothing has to be redesigned to turn it on.'
who_can_answer: Tripp, then counsel if a lender asks
depends: [BR-0080]
```

A research memo (2026-12-17, `workflows/signing-to-funded/notes/ofac-research.md`) found that OFAC's blocking
rules turn on "for the benefit of", so they reach the insured we lend to as well as the parties we pay, and
that liability is strict. It found no Texas screening requirement and no anti-money-laundering program duty for
a premium finance company. Tripp, 2026-12-17: "let's just ignore OFAC for now ... we can wait for the lenders to
tell us what they need." No OFAC requirement is loaded in the corpus; one would be added if this is taken up.
