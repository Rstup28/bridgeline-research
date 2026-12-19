# Loan actions: funding stage

From the agreement's acceptance until the premium is paid out. As read on 2026-12-13 (ipf-portal
0d3645b, ipf-servicing 63e7d0f, production database).

## LA-0028 Ops alerted after one business day waiting for approval or for a payee

```yaml
stage: funding
what: A payout waiting one business day for Modern Treasury approval, or held with no payee, alerts ops; a daily approval queue lists the rest.
to_whom: ops
when: One business day after the payout started waiting (DEC-0011).
applies_to: every Texas loan
rules: [BR-0072]
build: partial
where: "ipf-borrower: Slack alerts on creation (notifyDisbursementPendingApproval, held alerts); no alert on age; no daily queue"
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

## LA-0029 Financing statement sent with each payout

```yaml
stage: funding
what: Each premium payout is accompanied by the NOPFA or a like statement that the policy is financed
  and we hold a power of attorney. Required by 25.63(b) when the payee is an insurer; recommended by counsel
  for every other payee.
to_whom: agency, billing parties, insurers we pay
when: With each payout.
applies_to: every Texas loan
rules: [BR-0024, BR-0057]
build: not_built
where: not built; hand payouts send a Remittance Advice and Commission Statement (payout-statements skill)
  without it
proof: none
effective: {from: 2026-12-13, applies_to_loans: all}
```

Rests on a proposed rule (BR-0024).

## LA-0052 Premium paid out the business day the release gate opens

```yaml
stage: funding
what: The gross credit, or every split payout, is sent the business day the release gate opens, stamped with why it left (verified, gate_override, agency_gate_off or manual), and the wait is measured for each loan.
to_whom: agency, billing parties
when: The business day the gate opens; ops alerted after one business day waiting (LA-0028).
applies_to: every Texas loan
rules: [BR-0072, BR-0074, BR-0065, BR-0070]
build: partial
where: 'ipf-borrower: release gate, payouts sweeper, createCreditPO, Modern Treasury approval. Planned: the binder condition, the release reason and the gross payee change (origination master plan 2026-12-13, PRs 5b, 5g, 5p). In review, not applied: ipf-portal PR 606 writes the gate once in the database (loan_requirements, payout_ready_records, claim_release with release_basis verified, agency_gate_off or gate_override; migrations 0324, 0325)'
proof: {system: ipf-portal DB, table: disbursement_outbox, field: mt_credit_sent_at}
effective: {from: 2026-12-13, applies_to_loans: all}
```

Replaces LA-0026 (five working days) and LA-0027 (the delay notice, retired by TX-I-0012). Partial: the gate
and the sweeper exist; the binder condition, the release reason and the gross payee change are planned. The proof field covers gross credits; a split payout's proof is
`disbursement_payouts.status` reaching `approved` with its MT payment order id.

## LA-0053 NOPFA mailed to each insurer at its TDI address

```yaml
stage: funding
what: For each insurer on the loan, the Notice of Premium Finance Agreement naming the party actually paid is mailed to the insurer's mailing address of record with TDI, with proof of mailing.
to_whom: insurer
when: Once every policy with that insurer is verified and its payout approved; never later than day 25 after countersignature (DEC-0019).
applies_to: every Texas loan whose payout record isn't closed with no premium sent
rules: [BR-0073]
build: differs
where: "ipf-portal: requestNopfaMail (src/lib/services/mail/request-nopfa.ts) and the hourly nopfa-sweep; ipf-servicing: mail-dispatch, notices/nopfa-data.ts. Planned: per insurer, day 25, TDI address, payee from the payout record, ops review (brief 2026-12-13, PRs 1, 2, 8, 9). In review, not applied: ipf-portal PR 606 adds one NOPFA request per insurer (0323 mail_requests_dedup_carrier), policy_notice_parties and loan_notice_groups (0324), and notice_mailed per insurer in loan_requirements"
channel: mail
proof: {system: ipf-portal DB, table: mail_outbox, field: mailed_at}
effective: {from: 2026-12-13, applies_to_loans: all}
```

Replaces LA-0024. Differs today on every count LA-0024 listed (timing, `mail.nopfa` off since 2026-11-11, payee
always the agency, AM Best address, vendor); the brief's PRs close them.

## LA-0049 Binder and invoice requested from countersignature, in one daily email

```yaml
stage: funding
what: One email per loan each weekday to the agent of record, collaborators copied, listing every outstanding binder and invoice, worded "confirm your payout" when the payment waits on them and "confirm policy numbers" when only the notice does; once only documents hold up the payment it copies the agency's finance contact.
to_whom: agent
when: From the first weekday run at least 12 hours after countersignature, until everything is in.
applies_to: every Texas loan
rules: [BR-0066]
build: partial
where: "ipf-servicing: payout-docs-request-scheduler (flag-on agencies, binder for every policy); planned: outstanding documents only, wording from loan_requirements, finance contact, every agency, missing-policy reminder retired (brief 2026-12-13 round 6, PR 7). In review, not applied: ipf-portal PR 606's loan_requirements gives each policy a documents_collected row (binder where needed, invoice on a split loan) with waiting_on and agency_visible, for the email to read"
channel: email
proof: {system: ipf-portal DB, table: communication_outbox, field: sent_at}
effective: {from: 2026-12-13, applies_to_loans: all}
```

## LA-0050 Each quote-financed policy checked line by line against its binder

```yaml
stage: funding
what: The binder (read with the invoice) is compared with what was financed; a match verifies the policy, and a difference that holds goes to ops, holding the payout when the agency's reconciliation setting is on.
to_whom: ops
when: When the binder is uploaded.
applies_to: every Texas loan with a policy financed off a quote
rules: [BR-0065]
build: differs
where: "ipf-portal: reconcile-pfa-details (total premium within 5% or $500, TBD policies only, holds only the NOPFA). Planned: line by line, every quote-financed policy, holds the payout (brief 2026-12-13, PRs 3, 4). In review, not applied: ipf-portal PR 606 adds binder holds (0322 held, 0323 hold reasons), the policy_confirmed row (holds the payout only where the agency's payout uploads are on, a lower total always), resolve_reconciliation_hold (0326); the agency's pick waits for T17 (S111)"
proof: {system: ipf-portal DB, table: reconciliation_records, field: status}
effective: {from: 2026-12-13, applies_to_loans: all}
```
