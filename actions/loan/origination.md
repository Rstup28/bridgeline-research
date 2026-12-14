# Loan actions: origination stage

As read on 2026-12-13 (ipf-portal 0d3645b, ipf-servicing 63e7d0f).

## LA-0036 The PFA is generated from the Texas template with every required content and figure

```yaml
stage: origination
what: The portal builds the PFA from the counsel-confirmed template, filling the 651.151(c) and 651.152 contents from the priced deal, and sends it through SignWell.
to_whom: insured, agent
when: When the agent sends the agreement.
applies_to: every Texas loan
rules: [BR-0034, BR-0038, BR-0045]
build: built
where: "ipf-portal: src/lib/services/ipfa-pdf/templates/pfa-2026-08-03.ts; createAgreementForApplication"
proof: {system: ipf-portal DB, table: agreements, field: ipfa_document_url}
effective: {from: 2026-12-10, applies_to_loans: all}
```

The signed original is the signed PDF plus the SignWell audit trail (`agreements.signwell_document_id`).

## LA-0037 An agent signs for the insured only above $1,000 of base premium

```yaml
stage: origination
what: The portal refuses an agreement whose signer is the agent unless the financed policies' premium before taxes and fees exceeds $1,000, and PricingStage stops offering the agent as signer.
to_whom: agent
when: When the agreement is created, and at the pricing to agreement_pending move.
applies_to: every Texas loan signed by the agent
rules: [BR-0035]
build: built
where: "ipf-portal: src/lib/services/agreement/agent-signing.ts (409 AGENT_SIGNING_NOT_ALLOWED)"
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

The signer is recorded on the agreement; no single column says "agent signed" for an auditor.

## LA-0038 The PFA prints each paid agent's compensation disclosure

```yaml
stage: origination
what: Clause 11 prints, per deal, the agency's and the wholesaler's disclosure (existence below 2% of the amount financed, the percentage at 2% or more), computed from that party's own dollar compensation.
to_whom: insured
when: In the PFA, at generation.
applies_to: every Texas loan where an agent is paid
rules: [BR-0036]
build: built
where: "ipf-portal: src/lib/services/ipfa-pdf/compensation-disclosure.ts"
proof: {system: ipf-portal DB, table: agreements, field: ipfa_document_url}
effective: {from: 2026-12-10, applies_to_loans: all}
```

The wholesaler is described, not named (OQ-0019). The adoption language each agent signs is CA-0007.

## LA-0039 A PFA with a policy number to follow needs the agent's attestation

```yaml
stage: origination
what: Before the agreement is sent, any policy that is quote-only or lacks a usable policy number needs the agent's recorded attestation that the number will follow; the policy becomes a reconciliation target.
to_whom: agent
when: At the pricing to agreement_pending move and at agreement creation.
applies_to: every Texas loan with a policy number still to come
rules: [BR-0037]
build: partial
where: "ipf-portal: src/lib/services/attestations/; MISSING_POLICY_ATTESTATION_MODE (observe by default, enforce available)"
proof: {system: ipf-portal DB, table: agreements, field: missing_policy_attestation_id}
effective: {from: 2026-12-13, applies_to_loans: all}
```

Partial: in `observe` mode a missing attestation is logged, not refused. Production mode not read.

## LA-0041 A signed PFA found unacceptable is returned to the agent with the reason

```yaml
stage: origination
what: If a signed PFA is ever found unacceptable, it is voided and returned to the agent with the reason.
to_whom: agent
when: Within 3 working days of the agency's countersignature (DEC-0018).
applies_to: every Texas loan
rules: [BR-0040]
build: manual
where: by hand if it ever happens; void path exists (void_agreement_to_ready)
proof: none
effective: {from: 2026-12-13, applies_to_loans: all}
```

## LA-0042 A PFA not both signed and down-paid by day 30 is queued for void and repricing

```yaml
stage: origination
what: The insured receives signing reminders; at day 30 a PFA not both signed and down-paid goes to an
  approval queue, where ops either voids it and the deal is priced again, or leaves it outstanding with a
  reason; one left outstanding stays on the queue until it is signed and paid, or voided.
to_whom: insured, agent, ops
when: Day 30 after the PFA is sent (DEC-0013).
applies_to: every Texas PFA sent for signature
rules: [BR-0046]
build: partial
where: 'ipf-servicing: pfa-signing-reminder-scheduler (insured reminders); no day-30 queue'
proof: {system: ipf-portal DB, table: communication_outbox, field: sent_at}
effective: {from: 2026-12-13, applies_to_loans: all}
```



## LA-0043 A down payment not cleared is flagged at day 5 and decided by a person at day 10

```yaml
stage: origination
what: Ops is warned at DEC-0014 and asked to decide at DEC-0015 whether to keep chasing the agent or void the unfunded agreement.
to_whom: ops, agent
when: Days 5 and 10 after the insured signs.
applies_to: every Texas loan
rules: [BR-0047]
build: not_built
where: "nothing; the release gate holds the payout until the down payment clears (ipf-borrower release-gate.ts)"
proof: none
effective: {from: 2026-12-13, applies_to_loans: all}
```

## LA-0044 Texas Medical Liability JUA coverage is blocked

```yaml
stage: origination
what: A policy from the Texas Medical Liability Insurance Underwriting Association is blocked at pricing;
  we do not finance it.
to_whom: agent
when: At extraction or pricing, when the carrier is matched.
applies_to: every Texas deal with JUA coverage
rules: [BR-0041]
build: not_built
where: nothing; carrier matching does not flag the JUA
proof: none
effective: {from: 2026-12-13, applies_to_loans: all}
```

## LA-0045 Texas Automobile Insurance Plan policies are blocked

```yaml
stage: origination
what: A policy written through the Texas Automobile Insurance Plan Association is blocked at pricing; we do not finance it.
to_whom: agent
when: At extraction or pricing, when the carrier or plan is matched.
applies_to: every Texas deal with a TAIPA policy
rules: [BR-0056]
build: not_built
where: "nothing; carrier matching does not flag TAIPA"
proof: none
effective: {from: 2026-12-13, applies_to_loans: all}
```

## LA-0051 County mutual policies are blocked

```yaml
stage: origination
what: A policy written by a Texas county mutual is blocked at pricing; we do not finance it.
to_whom: agent
when: At extraction or pricing, when the carrier is matched.
applies_to: every Texas deal with a county mutual policy
rules: [BR-0071]
build: not_built
where: "nothing; carriers carry no county-mutual flag"
proof: none
effective: {from: 2026-12-14, applies_to_loans: all}
```

