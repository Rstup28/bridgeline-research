# Open questions: Signing, Texas

See [questions/README.md](../README.md) for how this folder is organised.

## OQ-0008 Reg B (12 CFR 1002.9(a)(3)) for business credit: does a portal rejection shown to the agent satisfy adverse-action notice to the insured?

```yaml
legacy_ids: [C15]
status: open
meanwhile: 'No notice: we never formally decline; the portal blocks the application (BR-0039, Tripp 2026-12-13).'
who_can_answer: counsel
depends: [BR-0039]
```

Reg B (12 CFR 1002.9(a)(3)) for business credit: does a portal rejection shown to the agent satisfy adverse-action notice to the insured? Does TAC 25.41's "reasons in every case" add to it?

Revenue is not needed to comply: the $1 million tiers nest. Meeting the $1 million-or-less tier (a
statement of action, oral or written, and the right to request reasons, which may be disclosed at
application with the ECOA notice, 1002.9(a)(3)(i)) also meets the larger-business tier
(1002.9(a)(3)(ii)). Lenders that do not collect revenue treat every applicant as the smaller tier.

## OQ-0018 Is a PFA signed with a policy number "to follow" (agent attestation) fully completed under 651.156 and 651.164(c)(2)?

```yaml
status: open
meanwhile: 'Allow it under the agent attestation, with a placeholder that is never a blank (TX-I-0010).'
who_can_answer: counsel
depends: [TX-I-0010, BR-0037]
```

Common in practice: agencies send binders late (collecting them is part of the origination and disbursement workstream). A one-line confirmation from counsel would
close it.

## OQ-0019 Does the wholesaler need to be named by entity in the PFA's compensation disclosure?

```yaml
status: answered
who_can_answer: counsel
depends: [TX-I-0008, BR-0036]
answered_by: BR-0036
answered: 2026-12-13
```

Counsel's 2026-07-20 memo says a non-retail party's disclosure "should include an entity name"
(COUNSEL-TX-2026-07-20#2 item 3); counsel's own PFA of 2026-07-28, the later document and the one we
print, names no entity ("the wholesale broker through which your coverage was placed"). Answered by Tripp
2026-12-13: follow the later document and do not name the wholesaler. The corpus holds nothing after
2026-07-28 that reconciles the two.

## OQ-0020 How should the deadlines for signing the PFA and clearing the down payment be tied to the policy start date?

```yaml
status: open
meanwhile: 'A 30-day window from the day the PFA is sent (DEC-0013); ops watches by hand any deal whose policy is already in force.'
who_can_answer: Tripp (PFA eligibility workstream)
depends: [BR-0047, DEC-0012, DEC-0014, DEC-0015]
```

Most PFAs are signed before coverage is bound, so the clock rarely matters. When the policy is already
in force, the carrier can cancel for non-payment while we wait for a signature or a down payment, and a
30-day window counted from sending is too long. Decide the deadlines and warnings measured from the
policy start date, and how to handle a deal gracefully when the date has already passed.

Proposed answer, 2026-12-17: BR-0083 and DEC-0020 (signing-to-funded S79 to S82). It stays open until Tripp
decides them.
