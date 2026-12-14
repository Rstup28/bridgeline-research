# Loan actions: cancellation stage

Mailing actions are written vendor-neutral (`channel: mail`): what matters is the mailing date and the
proof per recipient, not who prints the piece. `views/mail-requirements.md` collects what any mail vendor
must support.

What happens on a Texas loan from the decision to send a notice of intent to cancel through to the
close-out after cancellation. `build` and `where` describe the system as read on 2026-12-11 (ipf-servicing
at commit 63e7d0f and production data in the obligations catalogue v1, section 8 and 9). No lender
cancellation has ever happened, so nothing here has run for real.

Applies to every Texas loan whose PFA carries the power of attorney, which is every loan on our current
PFA.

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

## LA-0004 Tripp approves the cancellation

```yaml
stage: cancellation
what: After the NOITC's printed date passes with the installment still unpaid, the loan appears on the approval queue; Tripp approves the NOC or records why not.
to_whom: ops (Tripp)
when: The day after the NOITC's printed cancellation date.
applies_to: every Texas loan with a mailed NOITC whose printed date has passed uncured
rules: [BR-0018, BR-0003]
build: not_built
where: "ipf-portal: approval queue (not built)"
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

The action has run since 2026-12-10; from 2026-12-12 it rests on BR-0018, which kept the NOC approval
when it dropped the NOITC approval.

## LA-0005 NOC mailed to the insurer

```yaml
stage: cancellation
what: The Notice of Cancellation, stating the insurer's 60 days to return gross unearned premium and a printed cancellation date per DEC-0003, mailed to each insurer on the PFA.
to_whom: carrier
when: After LA-0004, only once the NOITC's printed date has passed and proof of the NOITC mailing to both recipients exists.
applies_to: every Texas loan approved under LA-0004
rules: [BR-0004]
build: differs
where: "ipf-servicing: mail-requests pass (NOC type, gated on NOITC mailed_at + 10), mail-dispatch to the mail vendor"
channel: mail
proof: {system: ipf-portal DB, table: mail_outbox, field: mailed_at}
effective: {from: 2026-12-10, applies_to_loans: all}
```

Differs: the gate is NOITC `mailed_at` + 10 days, not the date printed on the NOITC; it prints T+16 (or
mailing + 10 if later), not DEC-0003; a NOITC mailed outside the API leaves no `mail_outbox` row, so the
NOC request fails `noitc_not_mailed` and is dropped with no alert; no approval step; needs `mail.noc` on.

## LA-0006 NOC copies mailed to the insured and the agent, and filed

```yaml
stage: cancellation
what: The same NOC mailed to the insured at its last known address and to the agent, and a copy kept in the loan file.
to_whom: insured, agent
when: Same day as LA-0005.
applies_to: every Texas loan with a NOC mailed to the insurer
rules: [BR-0004]
build: differs
where: "ipf-servicing: same NOC mail request, one piece per recipient"
channel: mail
proof: {system: ipf-portal DB, table: mail_outbox, field: mailed_at}
effective: {from: 2026-12-10, applies_to_loans: all}
```

## LA-0007 TMLIUA copies of the NOITC and the cancellation request

```yaml
stage: cancellation
what: Copies of the NOITC and of the cancellation request mailed to the Texas Medical Liability Insurance Underwriting Association.
to_whom: TMLIUA
when: With each NOITC and NOC on the loan.
applies_to: Texas loans financing a TMLIUA policy (none; JUA policies are blocked at pricing, BR-0041)
rules: [BR-0019, BR-0004]
build: not_built
where: "manual, if one arises; nothing in ipf-servicing knows a policy is TMLIUA"
channel: mail
proof: none
effective: {from: 1995-05-17, applies_to_loans: all}
```

## LA-0008 The insurer's receipt of the NOC is recorded

```yaml
stage: cancellation
what: The USPS delivery date of the insurer's NOC piece (or the insurer's written confirmation) is recorded, giving the policy cancellation date under TX-Q-0009 and starting the 25.10 clock.
to_whom: ops
when: Warn 7 days after the NOC is mailed with no delivery date; then ask the insurer.
applies_to: every NOC mailed to an insurer
rules: [BR-0004, BR-0006]
build: not_built
where: "ipf-servicing: mail vendor status poll (delivered/returned have no producer today)"
channel: mail_tracking
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

## LA-0009 Cancellation and acceleration written to NLS at the lawful post-maturity rate

```yaml
stage: cancellation
what: The loan is marked cancelled and accelerated in NLS from the cancellation date, with interest after acceleration no higher than BR-0011 allows.
to_whom: ops
when: On the cancellation date.
applies_to: every cancelled Texas loan
rules: [BR-0011]
build: not_built
where: "NLS (manual today); nothing in ipf-servicing writes a cancellation or acceleration to NLS"
proof: none
effective: {from: 2026-12-12, applies_to_loans: all}
```

## LA-0010 Day-16 email: we intend to cancel

```yaml
stage: cancellation
what: The T+16 email to the insured (agent copied) says the installment is still unpaid and we intend to cancel; it never says the policy is cancelled and carries no NOC.
to_whom: insured, agent
when: T+16, with the down payment settled.
applies_to: every Texas loan reaching T+16 unpaid
rules: [BR-0005]
build: differs
where: "ipf-servicing: communications-scheduler, NOC pass (passes/noc.ts) and cancellation handler"
proof: {system: ipf-portal DB, table: communication_outbox, field: sent_at}
effective: {from: 2026-12-11, applies_to_loans: all}
```

Differs: the current pass is built to send the cancellation email with the NOC on the T+16 schedule;
under BR-0018 and BR-0005 it must not run ahead of an approved, mailed NOC.

## LA-0011 Unearned premium receivable opened and chased

```yaml
stage: cancellation
what: One receivable per cancelled policy with three anchors (insurer's receipt of the NOC, cancellation date, surplus lines agent's notice); reminder at DEC-0004's day, written demand at day 60 on the earlier clock; day 90/120 tracked where the insurer paid the producing agent.
to_whom: carrier, surplus lines agent, agent
when: From the NOC until the unearned premium is received.
applies_to: every policy cancelled by our NOC
rules: [BR-0006]
build: not_built
where: "not built; manual tracking today"
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

## LA-0012 Unearned commission chased

```yaml
stage: cancellation
what: Where the insurer held back unearned commission or paid the producing agent, the agent is reminded at day 80, sent a demand at DEC-0007's day, and the insurer at day 121.
to_whom: agent, carrier
when: Days after the cancellation date, per DEC-0007.
applies_to: cancelled policies with commission held back or premium paid to the agent
rules: [BR-0007]
build: not_built
where: "not built; manual tracking today"
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

## LA-0013 Returned premium posted in NLS, effective the day received

```yaml
stage: cancellation
what: Each receipt of returned premium is posted to the loan in NLS with an effective date equal to the receipt date, so finance charge stops on that amount.
to_whom: ops
when: The day the money arrives.
applies_to: every loan receiving returned premium
rules: [BR-0008]
build: manual
where: "NLS, posted by hand"
proof: {system: NLS, table: payment history, field: effective date}
effective: {from: 2026-12-10, applies_to_loans: all}
```

## LA-0014 Surplus refunded to the insured

```yaml
stage: cancellation
what: If returned premium exceeds the balance, the excess (if $1 or more, DEC-0017) is paid by ACH to the insured's account on file; unclaimed money is reported to the Comptroller.
to_whom: insured
when: Within DEC-0005's limit of receiving the returned premium; warn at day 10, at risk at day 15.
applies_to: every loan where returned premium exceeds the amount owed
rules: [BR-0063]
build: not_built
where: "not built; would be a Modern Treasury credit from ipf-borrower"
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

## LA-0015 Shortfall closed out and demanded

```yaml
stage: cancellation
what: When all expected returned premium is in (or written off), the loan is closed out in NLS with the shortfall stated and a written demand is sent to the insured, copy to the agent.
to_whom: insured, agent
when: Within DEC-0006's limit of the last expected returned premium.
applies_to: every cancelled loan where returned premium does not cover the balance
rules: [BR-0010]
build: not_built
where: "not built; manual today"
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

## LA-0016 Reinstatement request sent on the prescribed form

```yaml
stage: cancellation
what: When the insured pays in full before returned premium arrives and asks for reinstatement, we send the insurer our Reinstatement Request form (copy to the insured and agent).
to_whom: carrier, insured, agent
when: On the insured's request.
applies_to: cancelled loans where the insured asks for reinstatement
rules: [BR-0012]
build: manual
where: "Word form (Reinstatement Request Form 2026-01-19), sent by hand"
proof: none
effective: {from: 2026-06-30, applies_to_loans: all}
```

## LA-0022 NOITC mailed to the insured, automatically

```yaml
stage: cancellation
what: The Notice of Intent to Cancel is generated with a printed cancellation date that clears DEC-0002 from the actual mailing date, and mailed to the insured's mailing address on the PFA, with no approval step. A failed or refused mailing alerts ops the same day.
to_whom: insured
when: Requested the day the loan is past due, however it became past due (DEC-0001); no cut-off day.
applies_to: every Texas loan with an installment past due (down payment settled, not paid off)
rules: [BR-0019, BR-0003]
build: differs
where: "ipf-servicing: communications-scheduler mail-requests pass (NOITC request at T+1), mail-dispatch to the mail vendor"
channel: mail
proof: {system: ipf-portal DB, table: mail_outbox, field: mailed_at}
effective: {from: 2026-12-12, applies_to_loans: all}
```

Replaces LA-0002 (no approval). Already automatic in code, so the approval gap is gone. Differs: the
code refuses after T+5 (`MAX_REQUEST_AGE_DAYS`), so a loan made past due by a late-returned payment
gets no NOITC, and the printed date is fixed at the due date plus 16 rather than set from the mailing
date (TD-0007); a refused request is marked processed with no alert; and the current vendor
(LetterStream, being replaced) has refused every API request since 2026-11-02, so recent NOITCs were
mailed by hand and are not in `mail_outbox`.

## LA-0023 NOITC copy mailed to the agent, automatically

```yaml
stage: cancellation
what: The same notice mailed to the agent or broker named in the PFA, with no approval step.
to_whom: agent
when: Same day as LA-0022.
applies_to: every Texas loan with an installment past due (down payment settled, not paid off)
rules: [BR-0019]
build: differs
where: 'ipf-servicing: same NOITC mail request (one piece per recipient), mail-dispatch to the mail vendor'
channel: mail
proof: {system: ipf-portal DB, table: mail_outbox, field: mailed_at}
effective: {from: 2026-12-12, applies_to_loans: all}
```

Replaces LA-0003. Same gaps as LA-0022. Evidence must show both pieces; one recipient without proof is a
finding.
