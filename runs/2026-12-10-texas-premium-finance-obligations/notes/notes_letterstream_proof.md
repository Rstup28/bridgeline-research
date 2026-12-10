# LetterStream proof of mailing: what we can retrieve and how to store it

Date: 2026-12-10. Read-only research. No LetterStream API call was made.
Code read from `ipf-servicing` and `ipf-portal` at `origin/main`.

Labels used below:
- **[LS-API]**: documented in LetterStream's API documentation. Bridgeline's copy is `ipf-servicing/docs/Letterstream_api_docs.md`.
- **[LS-HELP]**: documented on LetterStream's public help pages (URLs given).
- **[CODE]**: what our code does, with file and line.
- **[AUDIT]**: from `ipf-portal/docs/plans/2026-11-15-post-origination-audit.md`.
- **[INFERRED]**: my reading. Not confirmed by LetterStream.

---

## 1. What the integration does today

### Sending
- **[CODE]** Uses HTTP POST Method 2: one PDF (`single_file`) to N recipients (`to[]`), with `job`, `from`, `pages`, `mailtype`, `coversheet`, `duplex`, `ink`, `paper` and `returnenv` (`supabase/functions/_shared/letterstream/client.ts:134-184`).
- **[CODE]** Auth is the `a`/`h`/`t` fields (`client.ts:135-139`, `auth.ts`).
- **[CODE]** Every piece is sent as **`mailtype: 'certnoerr'`**, which is certified mail **without** an Electronic Return Receipt. The type is fixed in `_shared/mail/types.ts:129-132`, whose comment reads "Still tracked … simply collects no signature. Matches existing Bridgeline practice."
- **[LS-API]** `certnoerr` means "Certified without Electronic Return Receipt — no signature collected by USPS" (`Letterstream_api_docs.md:261`).
- **[LS-HELP]** An ERR "must be selected when the mailing is created … cannot be added retroactively". So **no piece mailed by the pipeline can ever produce a signature or ERR.**
- **[CODE]** We never send `Affidavit` (batch CSV column 24, `Letterstream_api_docs.md:112`) or `preauth`.

### What we store (`mail_outbox`, ipf-portal migration `0212_physical_mail_pipeline.sql:48-120`)
- **Who and what:** a frozen recipient address (`name1` to `zip`), `recipient_role`, `recipient_entity_id`, `nls_loan_number`, `agreement_id`, `application_id` and `carrier_instance_key`.
- **The document:**
  - `doc_id` is our LetterStream UniqueDocId.
  - `pdf_path` is **our own generated PDF** in the Supabase `notices` bucket under `mail/<type>/…`, uploaded with `upsert:false` so it cannot be overwritten. See `_shared/mail/storage.ts:5-41`, and `types/nopfa.ts:40` for an example path `mail/nopfa/<loan>/<instance>.pdf`.
  - `pdf_page_count`.
- **The submission:** `ls_options`, `ls_job_name`, `ls_job_id`, `ls_response_code`, `ls_raw` (the raw submit response), `tracking_number`, `cost_cents` and `address_validation_warning` (`_shared/mail/outbox.ts:279-298`).
- **Status:** `status`, `ls_history` (the cumulative history array from docstatus) and `last_error`.
- **Milestones:** `submitted_at`, `production_at`, `mailed_at` (write-once, `outbox.ts:421-427`), `delivered_at`, `returned_at` and `last_polled_at`.
- **Not stored at all:** any LetterStream-generated artifact. That means no job proof PDF, no signature file, no USPS tracking event list and no affidavit.

### What we poll (`supabase/functions/mail-tracking-sync/index.ts`)
- **[CODE]** It calls only `docstatus` (comma-separated, 50 ids per call, `index.ts:28,102-103`; `client.ts:211-214`).
- **[CODE]** It maps the job-lifecycle code `-1/0/1/-2` to `held_for_approval/in_production/mailed/cancelled` (`_shared/letterstream/parse.ts:97-107`, `index.ts:31-47`).
- **[CODE]** It records `tracking`, `cost` and `history` (`index.ts:35-38`).
- **[CODE]** It **never** calls `getinfo=trackx` (USPS scans), `getinfo=sig` or `getinfo=proof`.
- **[CODE]** So `delivered`, `in_transit` and `returned` have no producer. The comment at `index.ts:125-127` says they are "wired the same way but have no producer until USPS certified tracking lands — mapJobStatusCode never yields them today".
- **[CODE]** Cadence (`_shared/mail/poll-schedule.ts:33-48`):
  - held or submitted pieces every 6 h
  - in-production pieces every 12 h
  - mailed or in-transit pieces every 24 h
  - abandoned after 45 days (`:20`)
- **[CODE]** It does not use the push callback, because that callback carries USPS scan data only and cannot see pieces parked in the cart (`index.ts:21-23`).
- **[CODE]** Parser notes verified against the live account (`parse.ts:3-13`):
  - `getinfo=trackx` puts fields directly on the message.
  - `getinfo=sig` once returned a bare `{"apiid": ...}`, meaning nothing yet. So `sig` and `trackx` were probed by hand at least once, but neither is wired.

### Test Mode and the shopping cart
- **[CODE]** With LetterStream's account-level Test Mode ON, a submit returns `-105` and the job "parks in the LetterStream shopping cart and mails only if a human approves AND pays". With it OFF, a submit returns `-100` and the job goes to production, subject to funding (`client.ts:23-47`).
- **[CODE]** We write a `-105` piece as `held_for_approval` (`client.ts:192`, `mail-dispatch/submit.ts` "status = result.heldForApproval ? …").
- **[CODE]** In `dry_run` mode no HTTP call is made, a synthetic `-105` is returned, and the tracking number is fake (`client.ts:227-275`).
- **[AUDIT]** Production behaviour:
  - Pipeline jobs park in the cart, nobody releases them, and they end up cancelled.
  - Three NOPFA pieces (3462849, 7271910, 7410346; LetterStream jobs 15111204, 15088735, 15147887) are still `held_for_approval` even though the notices were mailed by hand. Approving those jobs would mail a duplicate notice (audit §1 item 3, lines 32-34; flow at 138-141).

### The 403s since 2026-10-28
- **[AUDIT]** Every call has been refused with HTTP 403 **before authentication**. This includes the free `accountstatus`. The audit calls it "pre-auth, at their load balancer" and recommends asking LetterStream which egress IPs they allow, or routing through a fixed egress (audit lines 45, 63, 139, 147, 299-300).
  - Affected pieces include NOPFA 8862274 (failed 10/30) and NOITC pairs 1262566, 7664806 and 8793232. All were mailed by hand.
- **[CODE]** A non-2xx response throws `LetterStream HTTP 403 — see logs`, and the body is logged, not stored (`client.ts:155-161`). `mail-dispatch/submit.ts` marks the pieces **`failed`, not retryable**, because a throw leaves the job's fate unknown. The job record still completes, so the failure stays out of sight (audit line 139: "piece failed, job reports 'completed'").
- **[LS-API]** LetterStream reports auth failures inside the response body: `AUTHOK/IDOK/DUP/BAD` (`Letterstream_api_docs.md:62-69`) and codes `-950…-960` (`parse.ts:59`). It reports funding problems as `-911/-101`. None of these is an HTTP 403.
- **[INFERRED]** So the 403 is most likely a WAF, load-balancer or IP-reputation block on Supabase Edge Function egress, which has no fixed IP, or on this cloud container. It is probably not bad credentials, Test Mode or funding.
  - LetterStream publishes nothing about IP allowlists. A web search found nothing.
  - Confirm with LetterStream support, sending the 403 response body from the function logs.

---

## 2. What LetterStream offers per piece

| Evidence | Available? | How | Source |
|---|---|---|---|
| Certified tracking number (USPS IMpb, 20 or 22 digits) | Yes, per doc | Returned on submit (`<doc><tracking>`) and on `docstatus`. Already stored in `tracking_number` | [LS-API] lines 312-328, 411-416; [CODE] |
| Job lifecycle (cart, production, mailed, cancelled) and history | Yes | `docstatus` / `jobstatus` / `batchstatus` with `responseformat=json` | [LS-API] lines 351-367 |
| USPS tracking events (acceptance, in transit, delivered, refused, unclaimed, return to sender) | Yes, for certified | `getinfo=track` (HTML) or `getinfo=trackx` (XML; JSON with `responseformat=json`), by `cert=<tracking>` or `doc_id=`. Poll every 4-8 h; stop at Delivered | [LS-API] lines 312-328 |
| Push of tracking updates | Yes | API PUSH callback URL set under My Account → API Information. Carries certified tracking only | [LS-API] 395-397; [CODE] index.ts:21-23 |
| **Job / document proof PDF** | Yes, per doc_id | `getinfo=proof`. The response is a **base64-encoded PDF stream** that must be decoded | [LS-API] 339-345 |
| Signature / Electronic Return Receipt | **Only for `mailtype=certified`**, never `certnoerr` | `getinfo=sig` by `cert=` or `doc_id=`. Returns a PDF stream (raw `%PDF` or base64). Shows the signature, printed name and delivery date. Appears a few days after delivery. LetterStream says it stays available in the account ("you will always have access") | [LS-API] 330-337, 422-467; [LS-HELP] 430, 77, 840 |
| Job timestamps (uploaded, released to production, handed to USPS) | Yes, in the web app | Not documented as an API field | [LS-HELP] 840 |
| "Order Confirmation" and "Job Complete" emails | Yes | Sent to the account email. The audit used these as the source of truth for mailed dates | [LS-HELP] 840; [AUDIT] |
| Affidavit of Mailing (signed statement, optionally notarized) | Yes, on request | Support ticket per mailing. $49 to $99 per mailing ($24 base + $25 research, plus $25 notary and $25 expedite if wanted). 10 business days (5 expedited). Emailed. Support may decline an old job. The API batch CSV has an `Affidavit=A` column, but Method 2 (which we use) lists no such field | [LS-HELP] 1029; [LS-API] line 112 |
| Certificate of Mailing (USPS PS 3665 firm sheet / "firmbook") | First-Class only, 5 or more recipients, account must be enabled, chosen before mailing. $24.95/job + $2.40-2.45/recipient. Under Job Options → "Postal Documents" within 3 business days. **"Not available through the API at this time."** Not for certified | Web app only | [LS-HELP] 755; letterstream.com/certificate-of-mailing |
| PS 3800 postmarked certified receipt, PS 3877 firm mailing book, cash-register receipt, manifest | **No.** "LetterStream does not receive traditional USPS receipts … cannot provide PS Form 3800 postmarked receipts, USPS cash register receipts, or mailing manifests" | — | [LS-HELP] 840 |
| Image of the mail piece or envelope | Not documented | [INFERRED] the `proof` PDF is the closest equivalent | — |
| Retention period | Not stated, apart from "always have access" for signatures | [INFERRED] treat LetterStream as non-durable and copy everything to our storage | [LS-HELP] 430 |

**[INFERRED]** I have not confirmed the exact contents of the `getinfo=proof` PDF. I expect it to be the document as printed, including the coversheet, address block and certified barcode or tracking overprint. Check it with one live call once access works.

---

## 3. Recommendation

### 3a. Evidence to pull and store per piece

Order of value for a statutory "mailed by certified mail" defense (Tex. Ins. Code 651.161, NOITC cure clock):

1. **Our own PDF** of what was mailed. Already stored at `notices/mail/...` and immutable.
2. **The LetterStream proof PDF** (`getinfo=proof`). It is LetterStream's rendering of what it printed, so it ties `doc_id` to the tracking number.
3. **USPS tracking events** (`getinfo=trackx`, JSON). The acceptance scan is the independent proof of the mailing date. Store the full event list, and derive `mailed_at` from it if it is earlier and more defensible than LetterStream's "mailed" code.
4. **Delivered / returned events.** These give the missing `delivered`/`returned` statuses a producer.
5. **The signature PDF** (`getinfo=sig`). This applies only if we switch the pieces whose proof matters (NOITC and NOC to insured and agent) from `certnoerr` to `certified`. That costs about $2.62 per recipient ([LS-HELP] 77, price may be out of date).
   - Business call for Tripp/Grant: the statute requires mailing, not receipt, so ERR is optional, but it is the only proof of delivery.
6. **The Job Complete email**, saved as a PDF or `.eml` if we keep it at all.
7. **The affidavit**, only when we get a dispute. Request it by hand and upload it.

### 3b. Where to store it
- **Bucket:** a private bucket, such as the existing `notices` bucket, under `mail/evidence/<nls_loan_number>/<doc_id>/`:
  - `proof.pdf`
  - `signature.pdf`
  - `tracking-<polled_at>.json`
  - `affidavit.pdf`
  - `manual/<kind>-<n>.(pdf|jpg)`
  - Upload with `upsert:false`, as `storage.ts:26-41` already does. Store a sha256 hash of each file.
- **Table:** a new append-only table, such as `mail_evidence`, with these columns:
  - `id`
  - `mail_outbox_id` (nullable)
  - `loan_notice_id` (nullable; the obligation row proposed in audit §6, lines 245-258)
  - `nls_loan_number`
  - `recipient_role`, `recipient_entity_id`
  - `kind`: `ls_proof | ls_signature | usps_tracking | affidavit | ps3817 | ps3800_receipt | ps3877 | usps_tracking_screenshot | job_complete_email | other`
  - `storage_path`, `sha256`
  - `source`: `letterstream_api | manual_upload`
  - `tracking_number`
  - `event_at`: the mailing or delivery date the document attests to
  - `captured_at`, `captured_by`
  - `raw jsonb`

  Keying on recipient follows the `mail_outbox` grain: one row per recipient, which matters because the statutory proof is per recipient (`physical-mail-pipeline.md` "one row per recipient").
- Schema changes are ipf-portal migrations. Per the ipf-portal CLAUDE.md, adding tables and columns is ask-first.

### 3c. Can the existing tracking poll capture it?
Yes. `mail-tracking-sync` is the right place, but it needs three additions:
- **For `mailed`/`in_transit` pieces:** call `trackx` by `doc_id` once per 24 h tick (one call per piece, since there is no documented batch form). Map USPS events to `in_transit`, `delivered` and `returned`, and stamp `delivered_at`/`returned_at`. That gives `logNoticeActivity` its delivered/returned producer (`index.ts:125-134`). Stop at the terminal event, as LetterStream advises.
- **Once a piece is `mailed`:** fetch `getinfo=proof` once, then store the file and its `mail_evidence` row.
- **Only if `mailtype=certified` and after `delivered`:** fetch `getinfo=sig` daily until a PDF arrives. An empty `{"apiid":…}` means "not yet" (`parse.ts:12-13`). Give up after about 30 days.
- **Before any of this works:**
  - Fix the 403. Get a fixed egress IP that LetterStream allowlists, or ask them what is blocking us.
  - Make the transport handle binary/base64 responses. Today `post()` returns `res.text()` (`client.ts:153-162`), which corrupts a raw `%PDF` stream. Use `arrayBuffer()` and detect `%PDF` versus base64, as LetterStream's PHP sample does (`Letterstream_api_docs.md:447-458`).
  - Add `getinfo` methods to `LetterStreamTransport` (`client.ts:102-107`).
- **The callback alternative:** API PUSH could replace the tracking poll for USPS events. It cannot replace the cart/lifecycle poll ([CODE] `index.ts:21-23`).

### 3d. Hand-mailed pieces
Today these are the norm for NOPFAs, and for NOITCs since the 403s began. What to record:

- **Mailed by hand through the LetterStream web app** (Tripp's current path):
  - LetterStream job id and name, doc ids, tracking number, mailed date (from the Job Complete email).
  - The proof PDF, downloaded from the web app or later through `getinfo=proof` by `doc_id`. Our API key should see jobs made in the web UI on the same account **[INFERRED, unconfirmed]**.
  - The tracking JSON.
  - The signature, if `certified` was chosen.
  - Write a `loan_notices` row with `fulfilled_via=manual` and `mail_evidence` rows. That way the poll can keep collecting tracking and signature data for these pieces too.
- **Mailed at a post office counter:**
  - **Certified:** the scan of the postmarked **PS 3800** receipt (it carries the article number), and the PS 3811 green card or the USPS ERR PDF if bought.
  - **Several certified pieces at once:** the postmarked **PS 3877** firm mailing book page.
  - **First-Class only:** **PS 3817** (1-2 pieces) or **PS 3665** (3 or more).
  - USPS does not keep copies of PS 3817/3877 (USPS pub/DMM). Our scan is the only record.
  - Also store the USPS Tracking printout or JSON, a copy of the exact PDF mailed, and the person recording it.
  - Note: PS 3817 is a certificate of mailing for **uninsured** pieces. It does not apply to a certified piece, where the postmarked 3800 or 3877 is the mailing proof.

---

## Sources
- `ipf-servicing@origin/main`:
  - `supabase/functions/_shared/letterstream/client.ts` (lines 23-47, 102-107, 131-219, 227-275)
  - `.../letterstream/parse.ts` (3-13, 59, 97-107)
  - `.../_shared/mail/types.ts` (126-138)
  - `.../_shared/mail/outbox.ts` (27-63, 279-298, 371-433)
  - `.../_shared/mail/storage.ts`
  - `.../_shared/mail/poll-schedule.ts`
  - `.../mail-tracking-sync/index.ts`
  - `.../mail-dispatch/submit.ts` (~90-200)
  - `.../_scripts/letterstream-ping.ts`
  - `docs/Letterstream_api_docs.md` (VII tracking/sig/proof 312-345; VIII status 351-367; X push 395-397; CSV Affidavit 112; mail types 254-263; auth 62-69)
- `ipf-portal@origin/main`:
  - `docs/physical-mail-pipeline.md`
  - `supabase/migrations/0212_physical_mail_pipeline.sql` (48-120, 236-250)
  - `docs/plans/2026-11-15-post-origination-audit.md` (lines 16, 32-34, 45, 63, 138-148, 245-258, 293-307)
- LetterStream help:
  - https://help.letterstream.com/article/840-certified-mail-supporting-evidence-of-mailing
  - https://help.letterstream.com/article/1029-affidavit-of-mailing (also helphub.letterstream.com/affidavit-of-mailing, which quotes a flat $74)
  - https://help.letterstream.com/article/755-certificate-of-mailing
  - https://letterstream.com/certificate-of-mailing
  - https://help.letterstream.com/article/430-how-do-i-see-my-certified-mail-signature
  - https://help.letterstream.com/article/77-what-is-an-electronic-return-receipt-err
- USPS:
  - PS 3817 / 3665 / 3877 (https://about.usps.com/publications/pub370/pub370_v10_revision_012016_tech_003.htm)
  - https://postalpro.usps.com/com
  - https://about.usps.com/postal-bulletin/2015/pb22431/html/updt_003.htm (USPS keeps no copies)
