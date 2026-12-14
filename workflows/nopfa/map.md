# Workflow map: NOPFA generation and delivery

Mapped 2026-12-13 from evidence dated 2026-03-09 (first executed loan) to 2026-12-13. Sources searched:
this corpus; ipf-portal, ipf-servicing, ipf-borrower and bridgeline-close code, plans and git history;
production Supabase (read-only); Outlook (all 24 Bridgeline mailboxes in both domains plus partners@,
support@, processing@, payables@); Dropbox (every loan folder and Operations); Granola (Tripp's meetings);
Slack (public, private and DMs visible to the connector); Linear; Notion; the `bridgeline-nopfa` skill and
related skills. Not reached: the LetterStream account itself (job history, proof PDFs, USPS tracking),
NLS production, Modern Treasury, Supabase Edge Function logs, Gmail, Teams, other people's Granola.

**Scope note.** We are evaluating a replacement for LetterStream, so this map stops at the hand-off to the
mail vendor. It records what we send the vendor and what comes back, and where the vendor-specific code
sits, but not how the vendor prints and mails.

## In short

The Texas NOPFA tells each insurer on a loan that we financed its premium, hold a power of attorney, and
who received the net premium; it must be mailed to the insurer's own address within 30 days of the
insured signing (BR-0021, DEC-0010). The system has a full pipeline for it (request, per-insurer PDF,
certified mail through LetterStream's API), but **it has never mailed a single NOPFA**: every piece it
sent landed in LetterStream's test-mode cart (response code -105, "SuccessTestMode"), the API has refused
every call since 2026-10-28, and Tripp had the `mail.nopfa` flag turned off on 2026-11-11. In practice
**Tripp does every NOPFA by hand**: he builds the notice (Word template until November, the
`bridgeline-nopfa` skill since 2026-12-04), uploads it per insurer to LetterStream's web app as certified
mail under his own login, and emails a copy from processing@ to the surplus-lines agent (usually the
wholesaler). Outlook shows 38 hand LetterStream jobs for 28 loans between 2026-06-11 and 2026-12-09, done
in batches, often at night; none of this is recorded in the database, so the system reports 0 of 35 live
loans mailed. Volume is rising: 17 loans signed in November, about 21 insurer pieces a month. For
automation, the things that matter most are: (1) the system's request waits for confirmed policy numbers
and starts the clock at the agency's countersignature, while the rule says neither; (2) the notice names
the wrong payee on every wholesaler-paid and split loan; (3) there is no record of a hand mailing, so
turning the flag back on would re-mail 22 queued loans, some already mailed by hand; and (4) the
vendor-specific code leaks past its interface in a handful of known places.

## Scope

- **Starts:** the insured signs a Texas PFA (the 30-day clock, TX-Q-0025), or, for the system, the
  agreement is executed and originated in NLS.
- **Ends (this map):** for each insurer on the loan, a NOPFA naming the party that received the net
  premium has been generated, addressed to the insurer's own address, and handed to the mail vendor (or
  mailed by hand), the courtesy email to the surplus-lines agent has gone out, and the record of both is
  kept.
- **Left out:** what the mail vendor does after hand-off (LetterStream's printing, USPS entry and
  tracking); the vendor choice itself (BRI-543, `views/mail-requirements.md`, TD-0005); NOITC and NOC
  (same pipeline, `views/stage-delinquency.md`, `views/stage-cancellation.md`); paying the premium
  (workstream 1, premium disbursement), except as the source of the payee the NOPFA must name; the
  §25.63(b) statement that travels with a premium payment to an insurer (BR-0057, TX-I-0004).

## Objectives

1. **Legal compliance.** Every insurer on every Texas loan gets a NOPFA by mail at its own address, never
   an agent or MGA, within 30 days of the insured's signature, with or without a policy number, naming
   who received the net premium (BR-0021, DEC-0010, TX-Q-0024, TX-Q-0025). Success: a mailing date per
   piece on or before day 30, and evidence of that mailing an examiner will accept (25.58-style evidence;
   a Certificate of Mailing is the proof Tripp chose for the NOITC, TX-I-0001).
2. **Financial protection.** The NOPFA is what keeps unearned premium collectable: without it an insurer
   that pays the agent is discharged and gets 120 days instead of 60 (TX-Q-0012, TX-I-0002). Success:
   each insurer and surplus-lines agent knows to return unearned premium to Bridgeline.
3. **Agency experience.** The notice names the party the insurer will deal with about the premium (the
   billing company on a split payout, not the retail agency); no surprise vendor-onboarding requests
   land on the wholesaler without context (see the CRC case).
4. **Insured experience.** Neutral; the insured is not a recipient.

## Constraints

**Law and rules**
- TX-Q-0024: every insurer is told of the PFA and who was paid, at its own address; notice to an agent or
  MGA is not notice to the insurer (TX-P-0035).
- TX-Q-0025 and DEC-0010: within 30 days after the insured signs (the rule's "received"), mailed at
  funding, never later.
- BR-0021 (decided 2026-12-10, payee clarified 2026-12-13): one notice per insurer; payee = the party
  that received the net premium (gross: agency or wholesaler paid; split: the billing company); never
  waits for a policy number; mail only, email is not notice (OQ-0017, answered 2026-12-13).
- BR-0022: a county mutual is notified and funded directly. None is in the current book.
- TX-Q-0012 and TX-I-0002: the NOPFA is part of what secures unearned premium.
- TX-I-0004 and BR-0057: send the NOPFA or a like statement with any premium remitted; when we pay an
  insurer directly, the §25.63(b) statement goes with the payment.
- TX-Q-0013 (§25.11): a surplus-lines agent returns gross unearned premium within 60 days of notice of
  cancellation where we funded a surplus-lines premium or told the agent it is financed. Most of our
  policies are surplus lines (31 of the 35 recent loans). This is why the courtesy email to the filer
  exists; it is not the NOPFA itself.
- FORM-TX-NOPFA: does not meet TX-Q-0024, because the payee printed is always the brokerage.
- LA-0024 is marked `build: differs`. Open work: TD-0011 (find hand mailings), TD-0013 (request at
  funding, every payee), TD-0005 and OQ-0016 (Certificate of Mailing, vendor timing).

**Systems**
- LetterStream: the API has refused every call since 2026-10-28 (404, then 403 before authentication);
  LetterStream support said on 2026-11-16 that API enrollment is paused and would reopen "in about two
  weeks" at $19.95 a month; Tripp's follow-up on 2026-12-10 has no reply. The web app works.
- LetterStream test mode: every NOPFA the API submitted came back -105 (`SuccessTestMode`) and sat in the
  web cart until a person approved and paid; none was approved. Nothing in the code or docs switches the
  account to live mode.
- `mail.nopfa` off since 2026-11-11 17:28 UTC; `job.mail_dispatch` and `job.mail_tracking_sync` on.
- AM Best feed gives a mailing or domicile address for 3,992 of 3,998 carriers, but Lloyd's (7 of the 35
  recent loans) has no usable U.S. address, and the feed has no email addresses.
- `carriers.is_surplus_lines` is false for nearly every E&S carrier; surplus-lines status has to come from
  the extraction or the document.
- The payee data exists: `disbursement_outbox` (gross recipient frozen at countersignature) and
  `disbursement_payouts` / `billing_companies` (split). But 15 gross records show `failed` and were paid
  by hand outside the system, so for those the database does not say who received the premium.

**Counterparties**
- Agencies rarely send binders or policy numbers unless chased (IPG has never uploaded a binder; Kingspoint
  and others answer only when asked) (Granola, 2026-09-11, 09-17, 11-11).
- Wholesalers answer NOPFA emails with auto-replies; none of about 20 requests to confirm a routing
  address got a real answer. QuoteWell asked that NOPFAs go to its service team, not accounting
  (Granola, 2026-11-16). CRC treated a NOPFA as a reason to onboard us as a finance company (W-9 and PFA
  requested 2026-12-08; Bridgeline sent both 2026-12-10; no answer yet).
- Lloyd's has no NOPFA address; practice sends to the service-of-suit agent named in the policy (Lloyd's
  America, Mendes & Mount) or to the coverholder.

**People and time**
- One person: Tripp builds, mails and emails every notice. LetterStream is under his personal login,
  with a verification code on every sign-in (31 since 2026-03-18).
- The system's dispatch runs once a day at 15:00 UTC (there is no insert trigger in production, though
  the code says there is).

## The workflow as practiced

1. **Insured signs; agency countersigns.** The insured signs the PFA in SignWell; the agency countersigns
   later (median a few days; BPF-4187384 took 36 days). *Automated.* **Clock in practice:** every
   working document starts the 30 days at the **agency's countersignature** (`broker_signed_at`): the hand
   notices print it as the acceptance date, the skill says the insured's signature "is not the clock",
   and the system's generator does the same (`nopfa-data.ts:111`). The corpus counts from the insured's
   signature (TX-Q-0025). Evidence: skill `SKILL.md` step 1; Dropbox Dec-batch notes; code F31.

2. **Wait for the policy number or binder.** Ops (Tripp) emails or asks the agency for the binder or
   policy numbers a couple of business days after signing; the system's request also waits for them
   (`policy_number_status` complete or verified). Notices for quote-only policies are held: the
   2026-12-04 batch marked five loans `[VERIFY policy #]` "obtain issued policy number before mailing".
   *Manual chasing; the system waits silently.* Why: the binder catches a carrier that differs from the
   quote (IPG case, 2026-11-11; RLI vs Mt. Hawley/Lloyd's split, 2026-05-08). Contradicts DEC-0010 and
   BR-0021 (never wait). Evidence: Granola 09-17, 11-11; Dropbox notes; code F3.
   - Variation: a loan whose numbers never confirm gets no system request at all (BPF-3366368,
     BPF-3880353 `review_required`; BPF-7153264 `missing`).

3. **System request (accrues, does nothing).** Once executed, originated in NLS and with policy numbers
   settled, one of five hooks or the hourly `nopfa-sweep` inserts a `mail_requests` row. It does not wait
   for funding and does not check the flag. Since 2026-11-11 all 22 requests sit `pending`. The sweep
   only looks back 60 days and cannot see a hand mailing, so it re-requested BPF-3374955 after Tripp had
   mailed it. *Automated, but output unused.* Evidence: code F1-F9, F43; data lane.

4. **Identify each insurer and its address.** Tripp reads the binder or issued policy, not the database,
   because the database often names the wrong carrier (Admiral for Newhall, Colony for Atlantic, Canopy
   for CFC, the Fiducia MGA as insurer). He decides admitted vs E&S from the tax and guaranty-fund
   language, finds the insurer's address of record (since 12-04 from the TDI E&S and Authorized lists by
   NAIC; earlier by his own research and phone calls), and routes Lloyd's to the service-of-suit agent
   in the policy. Co-insurers get one notice each. *Manual, with the skill since 12-04.* The system
   instead uses the matched carrier and its AM Best mailing or domicile address, holds the request on an
   unmatched carrier, and blocks a piece with no address (Lloyd's). Evidence: skill routing.md; Dropbox
   notes; code F20-F25.

5. **Identify the payee.** The skill asks a person every run; Tripp checks remittance advices. Since
   November hand notices name the wholesaler (QuoteWell, Amwins, RSI, CRC, IGP); earlier Securance
   notices named the agency. The system always prints the retail agency (`nopfa-data.ts:90`). *Manual.*
   Evidence: Dropbox samples; skill; code F32.

6. **Build the notice.** Word template `Notice of Premium Finance Agreement_vF.docx` (2026-03-18) filled
   by hand through November; since 2026-12-04 the `bridgeline-nopfa` skill renders docx and PDF and an
   exception report. Premium shown excludes the retail agency fee since 2026-11-17. Files go in
   `Loans/BPF-XXXXXXX/` in Dropbox, with `_NOPFA_notes_*.md` and a cover email `.txt` for the skill batch.
   *Manual / skill.* One file error seen: BPF-5791509's notice says BPF-5791507. Evidence: files lane.
   - The system renders its own PDF per carrier (pdf-lib) and stores it write-once in storage
     `notices/mail/nopfa/`; 10 such PDFs exist, none mailed.

7. **Hand-off to the mail vendor (by hand).** Tripp signs in to LetterStream's web app, uploads one job
   per insurer as "First-Class Certified NO ERR" (certified, no electronic return receipt), job name typed
   by hand, sometimes two recipients per job. LetterStream sends an Order Confirmation and, the next
   night, "Job Completed" saying USPS has the piece. Proof (tracking, signatures) stays in the LetterStream
   account. *Manual.* Batches: 07-15, 08-20, 10-22, 11-10/11, 12-04, 12-09. Before June, notices went by
   plain U.S. Mail (BPF-8425553, March, also to the general agent) or no mailing is evidenced (May).
   Evidence: mail lane (38 jobs, 28 loans).
   - **The system's hand-off** (built, not working): `mail-dispatch` posts a multipart request with the PDF
     and recipients to LetterStream, gets back job id, doc id, cost and tracking number, stores them on
     `mail_outbox`, and `mail-tracking-sync` polls every 6 hours, stamping `mailed_at` at the poll that
     first sees "mailed". It never fetches a proof of mailing. See "What exists today".

8. **Courtesy email to the surplus-lines agent.** Minutes after the order, Tripp emails the PDF from
   processing@ to the surplus-lines agent of record (in practice the wholesaler: RT Specialty, CRC,
   QuoteWell, AmWINS, RSI, Brown & Riding), asking them to note the financing, direct unearned premium to
   Bridgeline and acknowledge. Until August he also emailed insurers' claims or billing inboxes; since
   October only the filer. The retail agency is never on it. One went attached to a payables "Premium
   Remittance" email (BPF-4232738). 20 found for about 22 loans; 10 mailed loans show no cover email.
   *Manual; not built.* Evidence: mail lane; skill cover template.

9. **Record keeping.** Nothing is written back: no `mail_outbox` row, no activity, no storage object, no
   "mark mailed" screen. Dropbox holds LetterStream invoices only for June-July (filed in one sitting on
   07-15); from August the only proof is LetterStream's emails in Tripp's mailbox and the LetterStream
   account. *Not done.* Evidence: files lane; code F48; BRI-544, BRI-571.

## Cases traced

Day counts are calendar days from the insured's signature (the rule's clock); the countersignature
day is given where it differs. Full timelines are in this session's scratch notes; sources are
production Supabase, Outlook (LetterStream job emails and cover emails), Dropbox, Slack and Notion.

**BPF-5720574 (typical, three insurers, IPG, gross to IPG).** 09-10 insured signs and the agency
countersigns within two minutes (the insured signature came 35 seconds after the PFA was sent to an
agency email address, so it may be the agent's; outside this map). 09-16 IPG paid gross. 09-30 (day 20)
an admin confirms policy numbers and the system requests the NOPFA; 3 pieces (Nautilus, Gemini, State
National) go to LetterStream in test mode and stall in the cart, alerting until 10-22. 10-09 binders
arrive; that evening Tripp orders 3 certified jobs plus a fourth to CFC (the agency behind State National)
on the web app and emails QuoteWell (leaving the admitted State National policy off the cover).
LetterStream completes that night: **day 29**. The 10-18 Slack thread that called it late was wrong.
Shows: the system was on time but test mode stopped it; the binder is what releases the hand notice;
copies go to intermediaries as well as insurers.

**BPF-2962810 (messiest, three insurers incl. Lloyd's, Securance, gross).** 09-16 insured signs; 09-22
agency countersigns and the system requests. 09-23 GeoVera and MS Transverse pieces accepted in test mode;
the Lloyd's piece is blocked, no address. 09-28 Securance paid in full. "Unreleased" alerts from 10-20.
10-21 about 22:10 CT Tripp redrafts all three and orders three certified jobs, each to the insurer plus a
courtesy copy to AmRisc; Lloyd's goes to Lloyd's America's legal department. Cover email to Amwins
(out-of-office reply). Mailed 10-22: **day 36 by the rule, day 30 by the countersignature** printed as the
acceptance date. Payee printed Securance, which is who was paid. The system's Lloyd's piece still shows
`blocked`. Shows: the two clocks give different answers; Lloyd's needs a person; the system never learns.

**BPF-8996381 (the supposed double mailing).** 10-19 insured signs. 10-22 the system's credit to
QuoteWell goes out unapproved; Tripp pays QuoteWell and IPG by hand and drafts the NOPFA. 10-23 the system
creates a test-mode piece with a tracking number (the "mailed 10/23" Marvin cited); never printed,
cancelled 10-27. 10-26 Tripp's web order is completed that night: **day 7**, the only real mailing. Payee
QuoteWell, correct. No cover email found. Shows: test-mode tracking numbers look like real mail and misled
the agent; the disbursement record is stale after a hand payout.

**BPF-3374955 (hand mailing, then a duplicate system request; Securance, Lloyd's).** 09-25 insured signs,
agency countersigns, NLS originates. 09-29 reconciliation verifies the policy but no request is written
(cause only in Edge Function logs). 10-01 Securance paid. 10-21 evening Tripp fills the Word template and
orders a certified job to Lloyd's America (New York) plus the general agent Synergy; mailed 10-22: **day 27**.
No cover email found. 11-12 (day 48) the sweep requests it; the duplicate is still pending. Shows: the
system cannot see a hand mailing; turning the flag on would mail it again.

**BPF-2981982 (most recent split; IPG, Great American admitted, CRC billing).** 11-25 insured signs. 12-01
down payment and draw settle. 12-04 the skill drafts the NOPFA with `[VERIFY policy #]` and payee "CRC
(VERIFY)". 12-09 reconciliation verifies the number; system request written, pending (flag off). 12-10 Tripp
builds the split after IPG's invoice; 12-11 CRC and IPG paid. **Not mailed at day 18; deadline 12-25.** The
system would print IPG as payee and use AM Best's street address; the draft uses the TDI PO Box. Shows: on a
split loan the payee is known only at payout (day 15 here); the notice waited for the policy number.

**BPF-3366368 (quote-only, wrong carrier in the database; IPG, CRC).** 11-06 insured signs; database says
Admiral, no numbers. 11-10 reconciliation finds the issued insurer is Newhall Specialty and flags review;
never resolved, so no system request ever. 11-12 the payout record points at QuoteWell (wrong) and fails;
11-17 payables pays CRC by hand. 12-04 (day 28) skill draft, web order, certified to Newhall (Warren NJ),
cover email to CRC. 12-08 CRC replies that Bridgeline is not an approved finance company and asks for a
W-9 and the PFA; Bridgeline sends both on 12-10; CRC has only auto-replied since. The database is still
wrong on insurer, payee and policy status: the system would have mailed Admiral naming IPG. Shows: the hand
process is right where the data is wrong; "past day 30" in the system's view can be on time in fact; the
filer email can start a wholesaler onboarding.

**Across the six:** every mailing was by hand and none is in `mail_outbox`; mailings follow Tripp's batches,
not funding; system request timing is unrelated to the deadline (day 20, day 48, day 14, never); the hand
notice gets insurer and payee right where the code would not; extra copies go to coverholders and general
agents.

## Volumes and timings

From production Supabase, 2026-12-13, and Outlook.
- **Loans (executed, Texas, by insured-signature month):** Mar 1, Apr 2, May 3, Jun 3, Jul 2, Aug 1, Sep 3,
  Oct 9, Nov 17, Dec 4 so far; 45 executed in all, plus 7 signed by the insured and never countersigned.
- **Insurer pieces:** 35 recent loans need 45 notices (1.29 a loan; 28 loans with one insurer, 6 with two,
  2 with three). At November's volume, about 21 pieces a month.
- **System record:** 29 NOPFA requests (7 processed Sep-Oct, 22 pending since the flag went off); 11
  `mail_outbox` pieces (6 cancelled, 3 abandoned after 45 days, 1 HTTP 403, 1 blocked for no address), 0
  with `mailed_at`. Of 35 executed live loans signed since 2026-07-22, 22 are past day 30 and 0 have a
  system mailing. Insured signature to request: median about 8 days, up to 48.
- **Hand record (Outlook):** 38 LetterStream jobs for 28 loans, 2026-06-11 to 2026-12-09, every one with a
  "Job Completed" email the next night. By month of order: Jun 3 loans, Jul 3, Aug 3, Oct 5, Nov 7, Dec 7.
- **Timeliness:** traced cases mailed on day 7, 27, 28, 29 and 36 from the insured's signature (the last is
  day 30 from the countersignature); one is unmailed at day 18. A proxy from policy effective date suggests
  others over 30 (BPF-4610027 about 41, BPF-7664806 about 37). The audit should compute every loan from
  signature dates.
- **Backlog (estimate):** loans paid out by 2026-12-11 with no LetterStream NOPFA order found: BPF-4211226,
  6106293, 3821363, 3880353, 4187384, 5118578, 6336208, 2981982, 9854427 (drafts exist in Dropbox for all).

## Variations and edge cases

- **Lloyd's** (7 of 35 recent loans): no U.S. address in AM Best; system blocks the piece; practice sends to
  the service-of-suit agent named in the policy or the coverholder, with syndicate and UMR on the notice.
- **Several insurers on one loan or one policy** (co-insurance, package): one notice per insurer;
  participation split shown by the skill.
- **Quote-only policy** at funding: practice waits for the issued number; the system drops a policy with a
  blank or TBD number from the notice silently (`instances.ts:124-128`).
- **Database names the wrong carrier or names the MGA as insurer:** practice corrects from the binder; the
  system holds (unmatched) or mails the wrong insurer (matched but wrong).
- **Gross paid to the agency, gross paid to the wholesaler, split:** three different payees; only the first
  is right in the system. 15 gross loans were paid by hand outside the system.
- **Admitted carrier** (Great American, three December loans): no §25.11 filer; skill copies the wholesaler
  operationally.
- **Insured countersignature delayed** (BPF-4187384, 36 days): the request comes after day 30 by the rule.
- **Hand mailing then system request** (BPF-3374955): duplicate request; turning the flag on would mail twice.
- **Wrong wholesaler on the payout record** (BPF-3366368): QuoteWell recorded, CRC paid by hand.
- **Test-mode tracking numbers that look like real mail** (BPF-8996381): an agent read a test-mode piece's
  tracking number as a mailing; the only real mailing was the hand order three days later.
- **Insured and agency sign within minutes from an agency email** (BPF-5720574): the "insured" signature may
  be the agent's, which would move the clock (outside this map; noted for the audit).
- **Wholesaler routing preference** (QuoteWell service team vs accounting).
- **NOPFA triggers vendor onboarding** at a wholesaler (CRC, 2026-12-08).
- **County mutual, TMLIUA:** none seen; not built (BR-0022).

## Pain points

- **Single person, at night, in batches.** Every notice depends on Tripp; batches slip to day 28-30 or
  past it. Evidence: order times 00:56-03:36 UTC; batch dates.
- **Address and carrier research** takes most of the time per notice (phone calls with no answer in May;
  binder reading; TDI lookups). Frequency: every loan; the database is wrong often enough that it is
  never trusted.
- **Policy-number chasing** delays notices on quote-based loans, which are most loans.
- **No record of hand mailings**: risks double mailing, blocks closing loans (BRI-571 needs SQL), makes
  every compliance count wrong (LA-0024's "0 of 35").
- **Proof lives in one person's LetterStream account and inbox**, with no Certificate of Mailing
  (certified, no return receipt); nothing in Dropbox after July.
- **Vendor fragility**: test mode never left, then the API cut off with no date to return.
- **Alarms that do not escalate**: the 30-day deadline is not enforced; the stale-hold alert's deadline
  rule is never called; dispatch reports "completed" when submissions fail.

## What exists today

**Automated and working**
- Request producer `requestNopfaMail` (ipf-portal `src/lib/services/mail/request-nopfa.ts`), five hooks,
  hourly `nopfa-sweep` (BRI-505, PR #380, 2026-11-12). Tables `mail_requests`, `mail_outbox` (migration
  0212, PR #195, 2026-08-10).
- Per-carrier fan-out, AM Best address resolution, unmatched-carrier hold with Slack alert (ipf-servicing
  PR #52, BRI-310), PDF generation and write-once storage (`_shared/pdf/generate-notice-of-pfa.ts`,
  `_shared/notices/nopfa-data.ts`), agency fee removed (PR #79, 2026-11-18).
- Admin Communications tab and partner portal show `mail_outbox` pieces; Job Controls toggle the flag.

**Built but switched off or not working**
- `mail.nopfa` off since 2026-11-11 at Tripp's request (Slack DM to Adam, 10:35 CT), so he can use his
  skill while learning the edge cases. BRI-572 still says "who and why unknown".
- LetterStream submit and tracking (`_shared/letterstream/`, `mail-dispatch/submit.ts`,
  `mail-tracking-sync/`): every submission in test mode; API refused since 2026-10-28.

**The vendor seam** (for the replacement)
- Clean interface: `LetterStreamTransport { submit, accountStatus, docStatus, jobStatus }` and
  `createLetterStreamClient` (ipf-servicing `_shared/letterstream/client.ts:102-107`), with a dry-run
  transport.
- LetterStream detail that leaks past it: `ls_*` columns and the `doc_id` format CHECK with
  `next_mail_doc_id()` (0212); `LetterStreamOptions` inside every notice type and frozen in `ls_options`;
  response and status codes read directly by `submit.ts` and `mail-tracking-sync`; the
  `held_for_approval` status and stale-hold alarm, which model test mode; the 20-character job name, the
  45-a-day cap, poll cadence and job-queue link; the shared-PDF-with-coversheet layout (the NOPFA assumes a
  coversheet because no block fits a #10 window).
- Upstream of the seam everything is vendor-neutral: requests, readiness, fan-out, addresses, PDF, outbox
  row as legal record, activity events, holds.
- What comes back today: job id, doc id, cost, tracking number, then polled status. Not captured: the
  vendor's mailing date (we stamp poll time) or any proof artifact (`getinfo=proof` is never called).
- A duplicate-mail risk at the seam: a piece stuck in `submitting` more than 10 minutes is re-queued and
  resubmitted (`_shared/mail/claim.ts:31-36`), contrary to the comment in `submit.ts:27-31`.

**Not built**
- Courtesy email to the surplus-lines agent or wholesaler (the 0212 flag description and the April SOP both
  promise an email; role `sl_filer` exists in the CHECK, "not buildable yet").
- Correct payee from the disbursement record (TD-0013).
- Request at funding without waiting for policy numbers (TD-0013).
- County mutual and statutory-entity recipients (BR-0022).
- Recording a hand mailing or uploading proof (proposed `loan_notices` table, post-origination audit
  2026-11-15, not built); BRI-544 (mail stuck notices certified, keep PS 3800) not started.
- Deadline enforcement or escalation at day 30.

**Skills and documents that do parts by hand**
- `bridgeline-nopfa` v0.2.6 (2026-12-04): reads Supabase and the binder, routes insurer, general agent,
  §25.11 filer and coverholder, TDI address of record, renders notices and cover emails, exception report;
  never mails, emails or writes back. Gates to a person: missing policy number, county mutual, Lloyd's
  unresolved, non-Texas insured. States "Supabase has no disbursement table" (out of date) and "email alone
  is acceptable" for the filer.
- Bridget `carrier-research` skill writes reviewed `carrier_contacts` rows (premium-finance desk address),
  which the system deliberately ignores.
- Docs: ipf-portal `docs/03_NOPFA_Generation_Delivery.md` (April, corrected 08-15 and 10-02),
  `docs/physical-mail-pipeline.md` (says live since 2026-09-23; stale),
  `docs/plans/2026-11-15-post-origination-audit.md`, `docs/plans/2026-11-16-post-origination-process-map.md`
  (NOPFA "Later, waits on the mail vendor"). Dropbox `Operations/Servicing/Notice_Routing_Logic_v27.md`
  (2026-06-22). Linear BRI-543 (replacement vendor, Docsmit vs Lob, no decision; Grant and Tripp leaned to
  Lob on 2026-12-12), BRI-544, BRI-571, BRI-572, BRI-253 (daily list of notices to send, Backlog).
- An executed MailSource service agreement (via Nortridge, 2026-01-13) is in Dropbox; not opened.

## Contradictions

- **Which signature starts the clock.** Corpus (TX-Q-0025, DEC-0010): the insured's signature. Practice,
  the skill and the system: the agency's countersignature. The gap is days to weeks per loan.
- **Waiting for policy numbers.** Corpus (BR-0021, DEC-0010): never wait. Practice holds notices for
  quote-only policies; the system's request waits for confirmed numbers and drops a policy without one.
- **Payee.** Corpus (BR-0021): who received the net premium. System: always the retail agency. Practice
  since November: the wholesaler or billing company, decided by hand.
- **Email as notice.** Corpus (BR-0021, OQ-0017): email is not notice. Dropbox spec v27 (2026-06-22) and
  the skill say email alone is acceptable for a NOPFA; Tripp said in March physical mail was not required,
  and in August set an email-first rule for carriers with a known email. Practice today mails every insurer
  certified and emails only the filer, which fits the corpus.
- **Recipients other than the insurer.** Corpus: never an agent or MGA. March practice mailed a copy to the
  general agent; the industry form (Input1) addresses the general agency. The general agent appears on the
  notice; copies to it are not notice and are harmless if extra, but should not stand in for the insurer.
- **"Mailed" counts.** LA-0024 says 0 of 35 live loans had a NOPFA mailed. That is true of the system;
  Outlook shows hand LetterStream mailings for most of them. The corpus also reads -105 as a refusal; it
  is LetterStream's test-mode acceptance (nothing was printed).
- **Docs vs production.** `physical-mail-pipeline.md` and `external-services.md` call the pipeline live;
  the code describes an insert trigger that does not exist in production.
- **Address source.** The April SOP wants a premium-finance or cancellation desk address; the system uses
  AM Best mailing/domicile ("compliance floor"); the skill uses TDI address of record; Bridget researches a
  premium-finance desk. Four sources, none agreed.
- **Vendor intent.** Tripp told Grant on 11-16 he would rather wait for LetterStream's API; on 12-12 Grant
  and Tripp leaned toward Lob. BRI-543 records no decision.

## Open questions for the spec

1. **Which date starts the 30 days?** The rule says the insured's signature; every tool uses the agency's
   countersignature. Matters for every deadline, alert and the audit's late count. Options: insured
   signature (corpus), countersignature (practice). Who: Tripp, with counsel if the "received" reading is
   in doubt (TX-Q-0025 already settles it as the insured's signature).
2. **What does "at funding" mean as a trigger, and what if the policy number is missing then?** DEC-0010
   says mail at funding without waiting. Options: request at countersignature with the quote's carrier;
   at the warehouse draw; at payout. Matters because carriers change between quote and bind; mailing on the
   quote risks noticing the wrong insurer, waiting risks day 30. Who: Tripp.
3. **What happens when the bound carrier differs from the one noticed?** A second notice to the right
   insurer, a correction to the wrong one, or nothing. Who: Tripp (counsel for the wording).
4. **Payee on a split loan before the payout is built.** Split payouts wait on invoices, which can come
   after day 30. Options: name the billing company from the binder or invoice when known; name the
   wholesaler on the deal; send at payout. Who: Tripp.
5. **The surplus-lines agent email: in the system or not, and to which address?** It is not the notice but
   it arms §25.11 and QuoteWell has asked for a specific inbox. Options: automate with a per-wholesaler
   routing table; keep by hand. Who: Tripp, ops.
6. **Address source of truth.** AM Best mailing/domicile, TDI address of record, or a researched premium-
   finance desk, and who maintains Lloyd's routing. Matters because the system and practice disagree and
   Lloyd's is 1 in 5 loans. Who: Tripp.
7. **What does the new vendor have to give back?** Per piece: vendor job id, the actual mailing date, and
   proof (Certificate of Mailing on a PS 3665 firm sheet or electronic equivalent, per TD-0005 and
   OQ-0016), plus certified tracking if kept. Certified-no-return-receipt is today's choice; is a
   Certificate of Mailing enough or wanted in addition? Who: Tripp, after TD-0005.
8. **How are the 22 pending requests and past hand mailings reconciled before anything is switched on?**
   Options: reject them all and record hand mailings as fulfilled; record per loan from Outlook evidence.
   Matters to avoid duplicate statutory notices. Who: Tripp, development.
9. **Human review before mailing?** Today every notice is eyeballed; the system would mail unattended.
   Options: auto-mail clean cases and route exceptions (unmatched carrier, Lloyd's, missing number, wrong
   payee) to a person; a review queue for all until confidence is earned. Who: Tripp.
10. **Should the database's carrier on the loan be fixed at the source?** The skill finds it wrong often
    (four cases in one batch). Options: correct the extraction when ops corrects the notice; a binder-first
    carrier field. Who: Tripp, development.
11. **Late notices already past day 30.** BR-0021 says mail anyway. Does the system mail them in the same
    flow, and how is the lateness recorded for the true-up (TD-0011)? Who: Tripp.
12. **CRC's onboarding request (2026-12-08, answered 12-10) and any like it.** Is answering wholesalers' finance-company
    onboarding part of this workflow or premium disbursement? Who: Tripp, ops.

## Evidence log

- **Corpus:** read BR-0021, BR-0022, BR-0057, DEC-0010, LA-0024, TX-Q-0012, TX-Q-0013, TX-Q-0024,
  TX-Q-0025, TX-I-0001, TX-I-0002, TX-I-0004, FORM-TX-NOPFA, OQ-0016, OQ-0017, TD-0005, TD-0011,
  TD-0012, TD-0013, `todo/workstreams.md` §2, `views/mail-requirements.md`.
- **Code and plans:** ipf-portal at `0d3645b`, ipf-servicing at `30f33c1` (both 2026-12-12); about 50
  facts with file:line references; 14 plans and docs dated and checked against code. ipf-borrower and
  bridgeline-close: no NOPFA code. Not reached: GitHub PR pages, Edge Function logs,
  `NOPFA_Automation_Spec` (cited in code, not found), the two reference NOPFAs the generator cites.
- **Data (production Supabase, SELECT only):** flags, cron, `mail_requests` (29), `mail_outbox` (11 NOPFA),
  storage (10 PDFs), activities, 52 agreements, carriers and contacts, disbursement records. NLS and
  Modern Treasury not queried.
- **Mail:** three sweeps since 2026-03-01 over 24 mailboxes (211, 260 and 135 messages kept); about 40
  threads and 78 LetterStream job emails read. Search matches subject and preview only. Attachments not
  opened.
- **Files (Dropbox):** full listing of 43 loan folders (300 files) and Operations; 10 notices read; template
  history; no SOP or tracker found.
- **Meetings (Granola):** 7 relevant meetings, Tripp's account only; three counsel meetings (WBD,
  2026-08-31, 09-23, 12-04) cited by date only.
- **Chat and tickets:** Slack DMs and channels including #bridgeline-dev-alerts, #bridgeline-agent-jobs,
  #bridgeline-tactical; Linear BRI-36, 97, 253, 310, 311, 312, 505, 506, 543, 544, 571, 572; Notion task
  pages. Bot message text is dropped by Slack search.
- **Skills:** `bridgeline-nopfa` v0.2.6 read in full; Bridget `carrier-research`, `expense-receipt-collector`,
  `weekly-roundup`, `manual-disbursement`, `nls-sync-recovery` checked.
- **Counsel:** Pipkin (2026-01-13, cited in the v27 spec), WBD (email 2026-07-28; meetings above). Not
  summarized.
