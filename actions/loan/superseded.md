# Superseded records: actions/loan

Records replaced by a newer one, kept so a loan can be traced to the rule that governed it and the
history stays readable. Never cite one from a live record: `tools/corpus.py check` fails on it. Each record
names its replacement in `superseded_by`.

<!-- from cancellation.md -->
## LA-0001 Tripp approves the NOITC before it is mailed

```yaml
stage: cancellation
what: The loan appears on the daily approval queue with the missed installment, days past due and the
  cure date the notice would print; Tripp approves or records why not.
to_whom: ops (Tripp)
when: From T+1 on a missed installment, until DEC-0001's last day.
applies_to: every Texas loan with an installment past due (down payment settled, not paid off)
rules: [BR-0001, BR-0003]
build: not_built
where: 'ipf-portal: approval queue (not built); today the mail-requests pass requests the NOITC with no
  approval step'
proof: none
effective: {from: 2026-12-10, to: 2026-12-12, applies_to_loans: all}
superseded_by: LA-0022
```

<!-- from cancellation.md -->
## LA-0002 NOITC mailed to the insured

```yaml
stage: cancellation
what: The Notice of Intent to Cancel is generated with a printed cancellation date that clears DEC-0002 from the actual mailing date, and mailed to the insured's mailing address on the PFA.
to_whom: insured
when: The day it is approved; never after DEC-0001's last day.
applies_to: every Texas loan approved under LA-0001
rules: [BR-0002]
build: partial
where: "ipf-servicing: communications-scheduler mail-requests pass (NOITC request at T+1), mail-dispatch to the mail vendor"
channel: mail
proof: {system: ipf-portal DB, table: mail_outbox, field: mailed_at}
effective: {from: 2026-06-30, to: 2026-12-12, applies_to_loans: all}
superseded_by: LA-0022
```

Partial: the printed date is T+16 computed before mailing, and the stale check uses days past due at
request time, not the mailed date. Today's vendor is LetterStream (being replaced): every NOITC sent to
its API since 2026-11-02 failed (HTTP 403), so recent NOITCs went through its web app by hand and are not
in `mail_outbox`.
A refused request is marked processed with no alert. No approval step.

<!-- from cancellation.md -->
## LA-0003 NOITC copy mailed to the agent

```yaml
stage: cancellation
what: The same notice mailed to the agent or broker named in the PFA.
to_whom: agent
when: Same day as LA-0002.
applies_to: every Texas loan approved under LA-0001
rules: [BR-0002]
build: partial
where: "ipf-servicing: same NOITC mail request (one piece per recipient), mail-dispatch to the mail vendor"
channel: mail
proof: {system: ipf-portal DB, table: mail_outbox, field: mailed_at}
effective: {from: 2026-06-30, to: 2026-12-12, applies_to_loans: all}
superseded_by: LA-0023
```

Same gaps as LA-0002. Evidence must show both pieces; one recipient without proof is a finding.

<!-- from funding.md -->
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

<!-- from funding.md -->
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

<!-- from funding.md -->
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

<!-- from funding.md -->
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

