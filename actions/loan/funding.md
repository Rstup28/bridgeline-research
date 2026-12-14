# Loan actions: funding stage

From the agreement's acceptance until the premium is paid out. As read on 2026-12-13 (ipf-portal
0d3645b, ipf-servicing 63e7d0f, production database).

## LA-0024 NOPFA mailed to each insurer

```yaml
stage: funding
what: The Notice of Premium Finance Agreement, naming the party that received the net premium, is mailed to each insurer on the loan at the insurer's own address (never an agent or MGA), with proof of mailing.
to_whom: insurer
when: At funding; never later than 30 days after the insured signs (DEC-0010), with or without policy numbers.
applies_to: every Texas loan
rules: [BR-0021]
build: differs
where: "ipf-portal: requestNopfaMail (src/lib/services/mail/request-nopfa.ts) and the hourly nopfa-sweep; ipf-servicing: mail-dispatch, NOPFA mail type, notices/nopfa-data.ts"
channel: mail
proof: {system: ipf-portal DB, table: mail_outbox, field: mailed_at}
effective: {from: 2026-12-10, to: 2026-12-13, applies_to_loans: all}
superseded_by: LA-0053
```

Differs, on four counts:
- **Timing.** The request waits for confirmed policy numbers and for activation (down payment settled),
  not funding and day 30, so a quote-based PFA can pass day 30 with no notice.
- **Switched off.** `mail.nopfa` has been off since 2026-11-11; requests pile up and all mail the day it
  is turned on.
- **Payee.** The notice prints one "Premium Payee", always the agency's name. On a split payout it must be
  the billing company that received the net premium, not the retail agency.
- **Vendor.** LetterStream refused or never finished every NOPFA sent to it (codes -105, HTTP 403).

Production on 2026-12-13: of 35 live loans accepted since 2026-07-22, none has a NOPFA recorded as mailed.
22 are past day 30. Tripp mails NOPFAs by hand meanwhile; that evidence is in Dropbox, not the system
(TD-0011). The workflow is being redesigned in a separate workstream.

## LA-0025 County mutual check before notice and payout

```yaml
stage: funding
what: Each carrier on the loan is checked for county-mutual status; for a county mutual, the notice goes to the mutual and the payout to an agent or MGA is refused without the mutual's written authorization on file.
to_whom: ops
when: Before the NOPFA is generated and before any payout is created.
applies_to: every Texas loan
rules: [BR-0022]
build: not_built
where: "no county-mutual flag on carriers; ipf-servicing mail types list 'statutory_entity' overlays as deferred"
proof: none
effective: {from: 2026-12-10, to: 2026-12-14, applies_to_loans: all}
superseded_by: LA-0051
```

## LA-0026 Premium paid out within five working days of acceptance

```yaml
stage: funding
what: The gross credit, or every split payout, is sent within five working days of the agency's countersignature,
  and the time taken is measured for each loan.
to_whom: agency, billing parties
when: Within five working days after acceptance (Monday to Friday, not federal bank holidays).
applies_to: every Texas loan
rules: [BR-0025, BR-0057]
build: partial
where: 'ipf-borrower: release gate, payouts sweeper, Modern Treasury approval; ipf-portal: payout-watch'
proof: {system: ipf-portal DB, table: disbursement_outbox, field: mt_credit_sent_at}
effective: {from: 2026-12-10, to: 2026-12-13, applies_to_loans: all}
superseded_by: LA-0052
```

Partial: nothing measures the five days.
- **Gross:** records accepted since 2026-07-15 had their credit sent within 3 working days.
- **Split:** records took up to 12 working days, and four are not yet paid.
- **Failed:** 15 gross records ended `failed`, and their final payment, if made by hand, is not timed by
  the system.
- **Proof:** for a split payout it is the payouts' own status times, not this field.

## LA-0027 Delay notice to the insured and the agent

```yaml
stage: funding
what: If the premium will not be paid within five working days, the insured and the agent are told of the delay before the five days run out.
to_whom: insured, agent
when: Before the fifth working day after acceptance, for any loan not yet paid.
applies_to: every Texas loan not paid by working day 4
rules: [BR-0025]
build: not_built
where: "not built"
proof: none
effective: {from: 2026-12-10, to: 2026-12-13, applies_to_loans: all}
superseded_by: LA-0052
```

Provisional: whether it is needed when the hold is the agency's own missing step is OQ-0009.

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
where: 'ipf-borrower: release gate, payouts sweeper, createCreditPO, Modern Treasury approval. Planned: the binder condition, the release reason and the gross payee change (origination master plan 2026-12-13, PRs 5b, 5g, 5p)'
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
where: "ipf-portal: requestNopfaMail (src/lib/services/mail/request-nopfa.ts) and the hourly nopfa-sweep; ipf-servicing: mail-dispatch, notices/nopfa-data.ts. Planned: per insurer, day 25, TDI address, payee from the payout record, ops review (brief 2026-12-13, PRs 1, 2, 8, 9)"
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
where: "ipf-servicing: payout-docs-request-scheduler (flag-on agencies, binder for every policy); planned: outstanding documents only, wording from loan_requirements, finance contact, every agency, missing-policy reminder retired (brief 2026-12-13 round 6, PR 7)"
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
where: "ipf-portal: reconcile-pfa-details (total premium within 5% or $500, TBD policies only, holds only the NOPFA). Planned: line by line, every quote-financed policy, holds the payout (brief 2026-12-13, PRs 3, 4)"
proof: {system: ipf-portal DB, table: reconciliation_records, field: status}
effective: {from: 2026-12-13, applies_to_loans: all}
```
