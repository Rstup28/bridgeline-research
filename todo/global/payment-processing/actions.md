# Action items: Global: payment processing

See [todo/README.md](../../README.md) for how this folder is organised.

## TD-0036 ipf-borrower's NLS duplicate-post checks never match

```yaml
owner: development
status: open
for: [LA-0030, BR-0078]
```

ipf-borrower `src/lib/nls/client.ts` (`isRegularPaymentAlreadyPosted`, `isDownPaymentAlreadyPosted` and the
lookup near line 485) guards against posting the same payment to NLS twice by matching the MT payment order id
against payment history's `User_Reference`. NLS stores the XML's `PaymentMethodReference` in
`Payment_Method_Reference` and leaves `User_Reference` empty (NLS test, 2026-12-13/14, every row read; production
assumed the same). NLS itself accepts a repeated reference (`workflows/return-premium/notes/nls-fieldcheck-2026-12-14.txt`),
so a retried post (the `after()` post in payment/create, the retry-nls-posts cron) can credit a loan twice. Match
on `Payment_Method_Reference`, with a test fixture shaped like NLS's real response.

## TD-0046 Development: send every borrower debit as same-day ACH (`priority: "high"`)

```yaml
owner: development
status: open
for: [DEC-0018, BR-0070]
```

Logged 2026-12-16 (Tripp). Every borrower debit (down payment, one-time payment, autopay, payoff) is
created by `createPaymentOrder` in ipf-borrower (`src/lib/mt/client.ts`), which sends `type: "ach"`
with no `priority`, so Modern Treasury sends standard ACH. Add an optional `priority` to that function
and pass `"high"` for borrower debits; disbursements and agency comp credits are unchanged.

Why: the Notice of Acceptance is to go when the down payment settles, and the PFA must be accepted or
returned within three working days of countersignature (TX-Q-0044, DEC-0018). Measured 2026-12-16 on
43 production down payments: Modern Treasury reports every one completed at about 08:00 CT on the
third bank business day after submission (cutoff about 17:15 CT), so settlement lands on the last
day of the window with no margin. No down payment has ever been returned.

**Confirm with Modern Treasury before building.** The answers decide whether this helps at all:

1. What sets `completed` on our ACH debits, and is there a hold? Every completion arrives at 08:00 CT
   on day 3, which looks like a fixed hold rather than settlement on the effective date.
2. Would same-day ACH (`priority: "high"`) move `completed` earlier, and by how much? If the three
   days are a fixed hold, it may not.
3. Is same-day ACH debit origination enabled on our originating account, what does each item cost,
   and what are the submission cutoffs?
4. When does a return reach us relative to `completed`? One monthly payment (R29, BPF-4232738)
   arrived as `completed` and `returned` together.

## TD-0047 Development: send borrower debits as CCD instead of WEB

```yaml
owner: development
status: open
for: [BR-0070]
```

Logged 2026-12-16 (Tripp). `createPaymentOrder` defaults borrower debits to the `WEB` SEC code, which is
for consumer accounts; every Bridgeline insured is a business (every loan is commercial). `CCD` is the
corporate code. The difference matters for returns: an unauthorized return on a consumer entry can
come up to 60 days later, so a down payment can bounce after the premium was paid out (BR-0070's
alert-only case); a corporate entry's window is much shorter.

**Before building, have a subagent confirm this can be done without issues**, against Nacha's rules and
Modern Treasury's documentation, and with Modern Treasury where the documents don't settle it:

1. Is `CCD` correct for a debit authorized online by a business through the payment site, or does an
   online authorization require `WEB` even for a business account?
2. What authorization record does `CCD` require (a written or electronic agreement between the
   businesses), and does the PFA and the payment site's authorization meet it?
3. Some insureds may pay from an account that is in fact a consumer account (a sole proprietor). What
   happens to a `CCD` debit to a consumer account, and do we need to ask the account type?
4. Do the return codes and windows Modern Treasury sends change (R29 instead of R10), and does
   `RETURN_CODE_RULES` in `src/lib/mt/returnReasons.ts` handle every code a `CCD` debit can return?
5. Do Plaid-linked accounts carry the account's holder type, so the code can be chosen per account?
