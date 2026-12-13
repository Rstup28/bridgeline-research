# Loan actions: delinquency stage

From the first missed installment (down payment settled) until it is cured or the loan goes to
cancellation. As read on 2026-12-11.

## LA-0017 Daily delinquency emails T+1 to T+15

```yaml
stage: delinquency
what: One email a day to the insured from T+1 to T+15 for the billing period, the agent copied on the days in BR-0015; T+11 carries the late-charge notice, T+15 the final notice.
to_whom: insured, agent
when: Each day past due from 1 to 15, per NLS days past due.
applies_to: every Texas loan with an installment past due, down payment settled, not paid off
rules: [BR-0015]
build: partial
where: "ipf-servicing: communications-scheduler, delinquency handler, outbox-sender"
proof: {system: ipf-portal DB, table: communication_outbox, field: sent_at}
effective: {from: 2026-06-30, applies_to_loans: all}
```

Partial: exact-day triggers with no catch-up, so a day nls-sync misses sends nothing; no ops alert.

## LA-0018 Ops is told the day a loan becomes delinquent

```yaml
stage: delinquency
what: A loan entering T+1 appears on the ops digest with amount due, agent and history, so a person can call before the ladder runs out.
to_whom: ops
when: T+1, then daily while delinquent.
applies_to: every Texas loan with an installment past due, down payment settled
rules: [BR-0015, BR-0016]
build: not_built
where: "not built; the delinquency emails alert no one internally"
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

## LA-0019 The default charge is assessed in NLS on day 11, at 5%, once

```yaml
stage: delinquency
what: NLS assesses the default charge on the installment if still unpaid on day 11, at DEC-0009 of the scheduled installment, once; a check compares NLS's charge with the rule.
to_whom: ops
when: Day 11 after the due date (DEC-0008).
applies_to: every Texas loan with an installment unpaid on day 11
rules: [BR-0013]
build: partial
where: "NLS late-loan event (set up in NLS); nothing checks NLS's charge against the rule"
proof: {system: ipf-portal DB, table: nls_loan_sync, field: current_late_charge_balance}
effective: {from: 2026-12-10, applies_to_loans: all}
```

The NLS late-fee setup has not been read against this rule (deferred in the ledger, T12; now readable).

## LA-0020 No NSF fee is charged

```yaml
stage: delinquency
what: A returned or failed payment never adds a fee to the loan, in NLS or anywhere else, ever (BR-0020).
to_whom: ops
when: On every returned or failed payment.
applies_to: every Texas loan with a returned payment
rules: [BR-0020]
build: not_built
where: "NLS fee setup unread; ipf-borrower posts NSF reversals to NLS without a fee as far as read"
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

The action has run since 2026-12-10 (first under BR-0014's hold); from 2026-12-13 it rests on BR-0020.
Not built means no control stops it; confirm in NLS that no NSF fee code is active (TD-0008).

## LA-0021 Every collection contact is logged

```yaml
stage: delinquency
what: Each collection contact, ours or the insured's, is recorded on the loan the same day with date, method, party, who started it and what was said.
to_whom: ops
when: The day of each contact.
applies_to: every Texas loan while delinquent
rules: [BR-0016]
build: partial
where: "ipf-portal admin application page: contact log (not built, TD-0010); emails today only in communication_outbox"
proof: {system: ipf-portal DB, table: communication_outbox, field: sent_at}
effective: {from: 2026-12-12, applies_to_loans: all}
```
