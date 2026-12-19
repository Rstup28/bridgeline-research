# Action items: Executed

See [todo/README.md](../README.md) for how this folder is organised.

## TD-0011 Find hand-mailed NOPFAs in Dropbox for the 35 live loans accepted since 2026-07-22

```yaml
owner: Claude
status: open
for: [LA-0053]
```

The system has no NOPFA recorded as mailed for any of them. Record each hand mailing found (date,
carrier, proof) so the true-up can tell a late notice from a missing one (settled T2).

## TD-0012 Get the held NOPFAs mailed

```yaml
owner: Tripp
status: done
done: 2026-12-13
for: [BR-0021, LA-0024]
after: [TD-0011]
```

22 loans are past day 30 with no system record of a NOPFA. Done as standing practice: Tripp mails NOPFAs by hand
until the redesigned workflow replaces it (2026-12-13).

## TD-0013 Development: request the NOPFA at funding, without waiting for policy numbers, naming every payee

```yaml
owner: development
status: done
done: 2026-12-14
for: [DEC-0019, BR-0073, LA-0053]
```

Closed 2026-12-14 (Tripp: agreed). Replaced by DEC-0019 and BR-0073: the NOPFA is mailed once the
insurer's policies are verified and paid, and never later than 25 days after countersignature. The
origination plan builds it (ipf-portal `docs/plans/2026-12-13-post-signature-origination-master-plan.md`,
PRs 8 and 9). The text below is the original item.

ipf-portal `requestNopfaMail`: ready at funding (or by day 30 after the insured signs, whichever is first),
not at confirmed policy numbers and activation. ipf-servicing NOPFA: print every payee (gross: the
paid party; split: the billing company that received the net premium, never the retail agency) instead
of the agency's name, and allow a policy without a confirmed number. Input to the disbursement and NOPFA
redesign workstream.

## TD-0015 Development: alerts after one business day of waiting, and a daily approval queue

```yaml
owner: development
status: open
for: [BR-0072, DEC-0011, LA-0028, LA-0052]
```

ipf-borrower or ipf-portal payout-watch: alert when a payout has waited one business day for Modern
Treasury approval or with no payee; a daily list of everything waiting; and the working days from
acceptance to payout recorded per loan.
Input to the disbursement and NOPFA redesign workstream.

## TD-0018 Research: is one written authorization per county mutual enough under 651.165(b)?

```yaml
owner: Tripp
kind: research
status: open
for: [OQ-0001, BR-0071]
```

Tripp is researching this himself; it goes to counsel only if the research leaves it open.

Researched and reviewed 2026-12-13: findings and a recommendation under OQ-0001 in questions/TX.md; sources
in runs/2026-12-13-county-mutual-authorization/. Left open for Tripp to close.

## TD-0041 Development: a lower total pays the bound amount on a gross loan, and the insured's loan is repriced on both kinds

```yaml
owner: development
status: open
for: [BR-0078, BR-0065, TD-0039]
```

Gross: BR-0065 holds a lower total on a gross loan until BR-0078 (which replaced BR-0075) applies: pay the retail agency the bound
amount and return the difference to the warehouse. Not built: ipf-borrower's `createCreditPO` credits the full
premium and `returnWaitsForGate` (`src/lib/disbursement/payouts.ts`) handles a `total_lower` return only on a
split record; ipf-portal's post-signature origination plan puts gross pay-bound-and-return in PR 4. Split:
ipf-portal's accept-total action (`src/lib/services/payouts/actions.ts`, `AcceptTotalDialog.tsx`) pays the lower
figures and returns the shortfall, then says the borrower's loan "must be corrected in NLS by hand", with no
method; point it at BR-0078 and its procedure (BR-0078 decided 2026-12-15). Delivered by ipf-portal PR 4 of
the post-signature origination program (gross pay-bound-and-return); the insured's NLS reprice is TD-0039, which
ops posts by hand until it is built.

## TD-0042 Development: the NOPFA names each policy's billing party on a split loan

```yaml
owner: development
status: open
for: [BR-0077, BR-0073, BR-0074, OQ-0025]
```

ipf-servicing `_shared/notices/nopfa-data.ts` sets `premiumPayee` to the retail agency's name on every notice
(its comment: revisit if direct-to-wholesaler disbursement ships), and `_shared/pdf/generate-notice-of-pfa.ts`
prints it as one string. BR-0077 needs the payee per policy from the payout record: on a split loan each policy's
billing party, every one of them for an insurer billed through several; on a gross loan the retail agency. BR-0077 was
decided 2026-12-15. Delivered by PR 9 of the post-signature origination program (planned in ipf-portal's
plans; NOPFA data, payee by rule 8), in ipf-servicing. OQ-0025 answered 2026-12-15 (no counsel check).

## TD-0048 Revise TX-I-0011 once acceptance moves to the down payment settling

```yaml
owner: Claude
status: done
done: 2026-12-19
for: [TX-I-0011, BR-0082]
```

TX-I-0011 counts the NOPFA's 30 days from countersignature on the premise that countersignature is when we
receive, and accept, the agreement. The signing-to-funded workflow moves acceptance to the later of the down payment
settling and countersignature (its S12), so countersignature is no longer acceptance. Tripp, 2026-12-17, kept the
count from countersignature (its S43): 25.64(a) counts from receipt, which is countersignature and comes no later than
acceptance, so day 25 meets both it and 651.165(c)'s 31 days from acceptance. When S12 is decided and built, write
the reading that says which date each provision means, superseding TX-I-0011.

2026-12-17: acceptance is now at the earlier of the down payment settling and 3 working days after
countersignature (signing-to-funded S80), so it is never more than 3 working days after receipt.

2026-12-19: done. S117 puts acceptance back at countersignature (no `accepted_at`), so TX-I-0011's reading
holds as written; only its note was updated (signing-to-funded `notes/pr13-research-2026-12-19.md`, section 6).
