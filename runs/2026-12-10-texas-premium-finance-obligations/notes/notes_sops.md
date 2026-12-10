# Notes: Bridgeline / XT IPF SOPs and communications files (obligations catalogue input)

Read 2026-12-10 from Dropbox (`ns:13443448849//Operations/...`, which resolves to `/XT/Crosstimbers/XT Aspen/XT IPF/Operations/`). Read-only; nothing modified. All eight files extracted successfully (no PDF fallback needed). Quotes in "double quotes" are verbatim. Short names used below:

- **SOP-2025** = `SOPs/XT IPF SOP_2025.08.18_vInternal_v2.docx`
- **CXL-SOP** = `SOPs/Bridgeline Premium Finance_Cancellation SOP_2026.06.30.docx`
- **FOF** = `SOPs/Bridgeline Flow of Funds_2026.08.19.docx`
- **PIF** = `SOPs/Bridgeline Pay-in-Full — Payment Structure Memo.docx`
- **MAP** = `Communications/Bridgeline_Communications_Map.md`
- **COPY** = `Communications/Bridgeline_Email_Copy.md`
- **NOITC-T** = `Communications/notice_of_intent_to_cancel.html`
- **NOC-T** = `Communications/notice_of_cancellation.html`

---

## 1. Per-file summary

| File | Date | Purpose | Current or superseded? |
|---|---|---|---|
| SOP-2025 | Filename 2025-08-18 ("vInternal_v2"). "Effective Date:" is blank. Contains a reviewer comment by Tripp Stup. | Pre-launch internal SOP for "XT IPF, LLC": daily payment reconciliation, failed payments, delinquency handling (T+1/T+3/T+7/T+11), unearned premium collection (unfinished), internal reports, TAC §25.58/25.59/25.61 reference sheet. Written around a generic "LMS" and "payment processor". | **Superseded** for delinquency/cancellation by CXL-SOP (NOC moved from T+11 to T+16; ladder, systems and vendor changed). The daily reconciliation SOP and the internal-report layouts are not restated anywhere else, so they may still be the only written version. The "Unearned Premium and Commission Collections" section breaks off mid-sentence ("Upon USPS confirmation of receipt by the carrier, LMS automatically"). |
| CXL-SOP | Filename 2026-06-30. Says "This SOP describes the system as it operates as of the effective date. The procedures in this document are authoritative." | Delinquency identification, daily pipeline, T-10 to T+16 communication ladder, late fee, NOITC/NOC generation and mailing (LetterStream), reinstatement, unearned premium/return commission tracking, audit trail, statutory reference sheet. | **Most current and self-declared authoritative** servicing SOP. Note: it says the NOC is "created by the servicing team" and mailing is manual via LetterStream; the ipf-portal CLAUDE.md (repo context, not this file) says NOITC, NOC and NOPFA generators are now built in ipf-servicing and the mail pipeline is live, so the manual-NOC parts may themselves be partly out of date. Verify against code. |
| FOF | "Version 1.0 August 19, 2026" | Business logic for who collects the down payment (Axis B) and who receives the disbursement (Axis A); four flows; worked example (Kinsale / Brown & Riding / Securance). | Current as a business spec (v1.0). It describes only gross vs. a two-leg split; the repo context (spec 2 split payouts, one payout per payee incl. each billing company) has moved beyond it. |
| PIF | No date in text. Dropbox client_modified 2026-10-26, server_modified 2026-11-20. | Memo to Modern Treasury proposing a pay-in-full product run by a new sister "facilitator" entity, funds into FBO subaccounts in the agency's name; open legal questions. | **Proposal / open questions, not an SOP.** Not about financed loans; creates no per-loan obligations today. |
| MAP | No date in text. Dropbox modified 2026-02-15 (Tripp Stup). | Inventory of 27 communications (origination, reminders, delinquency, cancellation, closure), owning system, channel, recipients, NLS capability; NLS comms config. | **Partly superseded.** Predates CXL-SOP: references Stripe (now Modern Treasury + Plaid), Lob (CXL-SOP says LetterStream), only T+1/T+5/T+10/T+15 delinquency emails (CXL-SOP has a daily ladder), no T-3 reminder. Still the only source for origination comms and NOPFA trigger. |
| COPY | No date in text. Dropbox modified 2026-02-15. | Email copy for comms #1–#27 plus a field reference (defines `late_fee_deadline` = due + 11, `cure_deadline` = due + 16). | **Partly superseded** (same vintage as MAP; Stripe references; NOITC/NOC/NOPFA bodies "to be drafted separately"). Repo context says emails now render in a v4 shell, so live copy may differ. |
| NOITC-T | No date. Dropbox modified ~2026-02-15. | Mustache HTML template for the Notice of Intent to Cancel. | Template only; the live generator may differ. Contains the only statement of what the NOITC says to the insured. |
| NOC-T | No date. Dropbox modified 2026-02-15. | Mustache HTML template for the Notice of Cancellation, with "TO THE INSURED" and "TO THE INSURER" text. | Template only. Source of the 60-day unearned-premium demand on the insurer. |

---

## 2. Combined obligations / steps table

Abbreviations: T = installment due date; BL = Bridgeline; DPD = days past due.

| # | Stage | What must happen | Trigger | Timing / deadline (exact words) | Owner / role | Counterparty | Method | Proof / record kept | Legal citation given | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Origination | Send PFA for signature | "Agent selects pricing terms and signatory" | — | Application Portal (SignWell) | Signatory | SignWell | SignWell record | none | MAP #1; COPY #1 |
| 2 | Origination | Send borrower portal link asking for down payment | "Borrower signs PFA" | — | Application Portal | Borrower (cc borrower_cc_emails) | Email | — | none | MAP #2; COPY #2 |
| 3 | Down payment | Confirm down payment to borrower | "Borrower submits down payment" | — | Borrower Portal | Borrower | Email | — | none | MAP #3; COPY #3 |
| 4 | Down payment / origination | Confirm DP to agent and request agent's PFA counter-signature | "Borrower submits down payment" | — | Borrower Portal (SignWell) | Agent | Email + SignWell | SignWell record | none | MAP #4; COPY #4 |
| 5 | Down payment | Notify down-payment failure, borrower cc agent | "Stripe ACH failure" (MAP); CXL-SOP: failure notice "copying the agent on down-payment failures" | — | Borrower Portal / payment processor webhook | Borrower, Agent | Email | payment marked failed | none | MAP #5; COPY #5; CXL-SOP §3.1 |
| 6 | Origination | Send Notice of Acceptance with executed PFA | "Agent signs PFA" | — ; email says "acceptance is contingent upon successful processing of your down payment" | Application Portal | Borrower, cc Agent | Email (attachments: Notice of Acceptance, executed PFA) | — | none | MAP #6; COPY #6 |
| 7 | Funding / disbursement | Determine down-payment collector (Axis B) | Agency onboarding | set "at onboarding" | Agency | — | config | — | none | FOF §2 |
| 8 | Funding / disbursement | Determine disbursement party (Axis A) | Agency designation | "set by Bridgeline at the agency level, not chosen per transaction" | Bridgeline | — | config | — | none | FOF §2 |
| 9 | Funding / disbursement | Disburse: Flow 1 gross premium to retail agency; Flow 2 commission to agency + remainder to wholesaler/MGA (two legs); Flow 3 financed amount to wholesaler/MGA; Flow 4 financed amount to agency | Flow 1: "once the agreement is fully executed"; COPY #4: "Once you've signed and we've processed the down payment, the loan will be effective and the gross premium ... will be remitted to you via ACH" | no deadline stated | Bridgeline | Agency and/or wholesaler/MGA | ACH (COPY #4) | — | none | FOF §3–5; COPY #4, #6 |
| 10 | Notice to insurer (NOPFA) | Mail Notice of Premium Finance Agreement to carrier | "Loan status updated to PERFORMING AND binder receipt confirmed" | COPY #6: "A Notice of Premium Finance Agreement will be mailed to the carrier(s) within 30 days." | Application Portal (via Lob) | Carrier | USPS certified mail | — | TAC §25.64 (COPY #7) | MAP #7; COPY #6, #7 |
| 11 | Billing / reminders | Statement | "10 days before installment due date" | T–10 | NLS Statement template (MAP); servicing pipeline (CXL-SOP) | Borrower (+ additional contacts) | Email | — | none | MAP #8; COPY #8; CXL-SOP §4.1 |
| 12 | Billing / reminders | Upcoming payment reminders | before T | MAP: T-5, T-1. CXL-SOP: T–5, T–3, T–1 | Borrower Portal / pipeline | Borrower (+ additional contacts) | Email | — | none | MAP #9–10; CXL-SOP §4.1 |
| 13 | Billing | Payment confirmation; autopay enrollment / termination confirmations | "Payment received" / "Borrower enrolls in autopay" / "Borrower cancels autopay" | — | Borrower Portal | Borrower | Email | — | none | MAP #11–13 |
| 14 | Records / reporting | Daily borrower payment reconciliation (T-1 processor settlement vs bank deposits; processor vs LMS; discrepancies) | daily | "Performed daily by 10am CT" | XT IPF (internal) | — | reports | "Daily reconciliation log, including three tabs" | none | SOP-2025 "Daily Borrower Payment Reconciliation" |
| 15 | Late / delinquency | Failed payment handling: detect, notify borrower (date, amount, reason, retry date, instructions), retry once, then mark Past Due | failed ACH/card | "Scheduled retry date / time (24 hours from detection)"; "retries the payment one time" | LMS (automatic) | Borrower | Email | log of communications | TAC §25.61 | SOP-2025 "Failed Borrower Payments Handling" |
| 16 | Late / delinquency | Payment failure notification | "Stripe webhook — payment failed" (MAP); MT webhook (CXL-SOP) | — | Borrower Portal | Borrower | Email | payment marked failed | none | MAP #20; COPY #20; CXL-SOP §3.1 |
| 17 | Late / delinquency | Daily: confirm NLS Sync completed; review snapshot (past-due population and exposure); review Slack digest; confirm readiness of NOITC (T+1) / NOC (T+16) | each business morning | "Each business morning, after the sync completes and before the outbox sends" (pipeline: 9:00 sync, 9:15 scheduler, 9:35 Slack digest, 11:00 outbox, all ET) | Servicing team | — | systems | audit log; snapshot | none | CXL-SOP §2, §3.3 |
| 18 | Late / delinquency | (Old process) Daily review of Accounts Escalation Report and Delinquent Accounts Report; calculate bad debt exposure; "Obtain approval prior to sending any statutory notices" | daily | "Performed daily by 11am CT" | XT IPF | — | reports | reports | none | SOP-2025 "Delinquent Accounts Handling" |
| 19 | Late / delinquency | Delinquency determination | DPD > 0 in NLS | DPD accrues "the day after the due date" | NLS / pipeline | — | system | daily snapshot | none | CXL-SOP §1.1, §3.1 |
| 20 | Late / delinquency | T+1 delinquency email with NOITC attached | DPD = 1 | "T+1" | Pipeline | Borrower, cc Agent | Email | communications record | none | CXL-SOP §4.2; MAP #15; COPY #15 |
| 21 | Intent to cancel | Generate NOITC (auto) and mail to insured and agent; NOITC states cancellation date not earlier than 10 days after mailing | DPD = 1 | "issued at T+1"; "a cancellation date not earlier than ten days after its mailing" | Pipeline generates; servicing team mails via LetterStream (CXL-SOP). MAP: Application Portal via Lob. SOP-2025: XT IPF after approval, "Priority Express certified mail" | Insured, Agent | Certified mail (+ email attachment) | "Records the mailing date, the LetterStream tracking reference, and the recipients in the loan file"; retain evidence of mailing | TAC §25.58; COPY #14 cites Tex. Ins. Code §651.161 | CXL-SOP §5.1–5.2; MAP #14; SOP-2025 T+1 |
| 22 | Late / delinquency | Daily past-due reminders T+2 to T+10 (agent cc at T+3, T+5, T+7, T+10; late-fee warning from T+7) | DPD 2–10 | per DPD value | Pipeline | Borrower (+ Agent at milestones) | Email | communications record | none | CXL-SOP §4.2 (MAP has only T+5 and T+10) |
| 23 | Late / delinquency | (Old process) Phone contact attempts | T+3 and T+7 | "XT IPF attempts to contact the borrower via phone" | XT IPF | Borrower | Phone | §25.61 contact log | TAC §25.61 | SOP-2025 T+3, T+7 |
| 24 | Late / delinquency | Assess late fee (5% of unpaid installment), one per delinquent installment; notify borrower cc agent | uncured at T+11 | "assessed at T+11 (the eleventh day after the due date)"; "Only one late charge is assessed per delinquent installment" | NLS (Late Loan Event at 11 DPD) + pipeline email | Borrower, cc Agent | Email | NLS assessed late charge | Tex. Fin. Code §342.203 (CXL-SOP); "§324.203" (MAP) | CXL-SOP §4.3; MAP #18 and NLS config; SOP-2025 T+11 |
| 25 | Intent to cancel | Cancellation warnings T+12 to T+15 ("FINAL NOTICE — cancellation tomorrow" at T+15), agent cc | DPD 12–15 | per DPD | Pipeline | Borrower, cc Agent | Email | communications record | none | CXL-SOP §4.2; MAP #19; COPY #19 |
| 26 | Cancellation | Identify loans for cancellation and confirm uncured | "days past due of 16 and the past-due balance has not been cleared" | "T+16" | Pipeline + servicing team review | — | system | — | none | CXL-SOP §5.1, §5.2 step 1 |
| 27 | Cancellation | Prepare NOC (insured, agency, carrier, loan, policy, balance, date) and mail to carrier, insured and agent; copy to insured's permanent account file | uncured at T+16 (statutory floor: after 10-day NOITC period) | "mail the NOC at T+16 rather than at the statutory minimum"; "may not be sent to the insurer before the ten-day waiting period of the notice of intent-to-cancel has expired" | Servicing team (CXL-SOP); Application Portal via Lob (MAP); SOP-2025 had this at T+11 after authorization | Carrier, Insured, Agent | Certified mail (LetterStream / Lob / Priority Express, depending on file) | mailing date, tracking ref, recipients, delivery confirmation | TAC §25.59; COPY #21 cites Tex. Ins. Code §651.162 | CXL-SOP §5.1–5.2; MAP #21; SOP-2025 T+11 |
| 28 | Cancellation | Cancellation email with NOC attached; entire balance due; post-maturity interest | T+16, "concurrent with Notice of Cancellation" | T+16 | Pipeline / Borrower Portal | Borrower, cc Agent | Email | communications record | none | MAP #22; COPY #22; CXL-SOP §4.2 |
| 29 | Cancellation | Monitor delivery tracking to confirm carrier receipt (sets cancellation date, starts UEP collection) | NOC mailed | — | Servicing team | Carrier | USPS / LetterStream tracking | delivery confirmation | TAC §25.59 (cancellation date rule) | CXL-SOP §5.2 step 5, §6.2 step 2; SOP-2025 UEP step 1 |
| 30 | Return of unearned premium | Open receivable tracking entry (loan no., cancellation date, carrier, agent, payoff balance, expected UEP and return commission) | cancellation | "at the point of cancellation" | Servicing team | — | tracker | "Cancellation receivable record" | none | CXL-SOP §6.2 step 1 |
| 31 | Return of unearned premium | Demand UEP (incl. unearned commission) from insurer | NOC | NOC-T: "shall be paid to Bridgeline Premium Finance within 60 days from the Cancellation Date" | Bridgeline (demand on NOC) | Insurer | in NOC | — | none cited | NOC-T |
| 32 | Return of unearned premium | Follow up with carrier (and agent for return commission on agency-billed policies) for calculation and payment | after cancellation | "escalating on a defined cadence until funds are received" (cadence not defined) | Servicing team | Carrier/MGA, Agent | not stated | — | none | CXL-SOP §6.1–6.2 step 3 |
| 33 | Return of unearned premium | Apply UEP and return commission against balance in NLS; reconcile received vs expected; pursue shortfall | funds received | — | Servicing team | — | NLS | receivable record, NLS | none | CXL-SOP §6.2 steps 4–5 |
| 34 | Payoff / refund | Residual: close loan if satisfied; pursue deficiency from borrower per PFA; refund surplus to borrower | after UEP applied | — | Servicing team | Borrower | not stated (refund email #27 is v2) | NLS | none | CXL-SOP §6.2 step 6; MAP #27 |
| 35 | Reinstatement | Request reinstatement from carrier if borrower pays full balance after NOC but before UEP returned | borrower pays full balance | "handled on a case-by-case basis" | Servicing team | Carrier | MAP: USPS certified mail via Lob (v2) | — | none | CXL-SOP §5.3; MAP #23–25 |
| 36 | Payoff | Paid in Full notification | "Borrower pays off loan" | — | Borrower Portal | Borrower | Email | — | none | MAP #26; COPY #26 |
| 37 | Records / reporting | Preserve written record of each collection contact (date, method, party, initiator, essence), incl. inbound contacts | every collection contact | — | IPF company or designee | — | log | contact log | TAC §25.61 | SOP-2025 (both process sections); CXL-SOP §7 |
| 38 | Records / reporting | Keep copy/printout of NOITC if the policy is later cancelled, as evidence of mailing | NOITC mailed | — | Bridgeline | examiner | file | copy of NOITC | TAC §25.58(a) | SOP-2025; CXL-SOP §5.2, §7 |
| 39 | Records / reporting | Audit trail: job audit log, communications record, notice creation & mailing log, cancellation receivable record, NLS | ongoing | — | Pipeline / servicing team | — | systems | listed artifacts | none | CXL-SOP §6.3 |
| 40 | Records / reporting | Duplicate-send control: check existing record per loan, comm type and billing period before queuing; per-job/per-type feature flags | each scheduler run | — | Pipeline | — | system | outbox | none | CXL-SOP §2 |
| 41 | Other (TMLIUA) | Send copy of NOITC and request for cancellation to the Texas Medical Liability Insurance Underwriting Association if policy written under its authority | such a policy | — | not assigned | TMLIUA | not stated | — | TAC §25.58(b), §25.59(b) | SOP-2025 and CXL-SOP reference sheets only (no procedure) |

---

## 3. Communications timeline, exactly as the Communications Map states

(Global notes in MAP: all borrower emails also cc `{borrower_cc_emails}`; NLS can't route alert types per recipient, so most email is handled outside NLS.)

| # | Communication | Trigger / Timing (MAP wording) | System | Channel | Recipients |
|---|---|---|---|---|---|
| 1 | PFA (for signature) | Agent selects pricing terms and signatory | Application Portal (SignWell) | SignWell | Signatory |
| 2 | Borrower portal link | Borrower signs PFA | Application Portal | Email | Borrower |
| 3 | Down payment confirmation (borrower) | Borrower submits down payment | Borrower Portal | Email | Borrower |
| 4 | Down payment confirmation + PFA signature request (agent) | Borrower submits down payment | Borrower Portal (SignWell) | Email + SignWell | Agent |
| 5 | Down payment failure notification | Stripe ACH failure | Borrower Portal | Email | Borrower, cc Agent |
| 6 | Notice of Acceptance | Agent signs PFA | Application Portal | Email | Borrower, cc Agent |
| 7 | Notice of Premium Finance Agreement | Loan status updated to PERFORMING AND binder receipt confirmed | Application Portal (via Lob) | USPS certified mail | Carrier |
| 8 | Statement | 10 days before installment due date | NLS (Statement template) | Email | Borrower |
| 9 | Upcoming payment reminder (T-5) | 5 days before installment due date | Borrower Portal | Email | Borrower |
| 10 | Upcoming payment reminder (T-1) | 1 day before installment due date | Borrower Portal | Email | Borrower |
| 11 | Payment confirmation | Payment received | Borrower Portal | Email | Borrower |
| 12 | Autopay enrollment confirmation | Borrower enrolls in autopay | Borrower Portal | Email | Borrower |
| 13 | Autopay termination notification | Borrower cancels autopay | Borrower Portal | Email | Borrower |
| 14 | Notice of Intent to Cancel | T+1 day after missed installment due date | Application Portal (via Lob) | USPS certified mail | Borrower, Agent |
| 15 | Delinquent payment email (T+1) | T+1 day after missed installment due date | Borrower Portal | Email | Borrower, cc Agent |
| 16 | Delinquent payment reminder (T+5) | T+5 days after missed installment due date | Borrower Portal | Email | Borrower, cc Agent |
| 17 | Delinquent payment reminder (T+10) | T+10 days after missed installment due date | Borrower Portal | Email | Borrower, cc Agent |
| 18 | Late fee assessment notification | T+11 days after missed installment due date | Borrower Portal | Email | Borrower, cc Agent |
| 19 | Delinquent payment reminder (T+15) | T+15 days after missed installment due date | Borrower Portal | Email | Borrower, cc Agent |
| 20 | Payment failure notification | Stripe webhook — payment failed | Borrower Portal | Email | Borrower |
| 21 | Notice of Cancellation | T+16 days; borrower does not cure | Application Portal (via Lob) | USPS certified mail | Carrier, Borrower, Agent |
| 22 | Cancellation email | T+16 days; concurrent with Notice of Cancellation | Borrower Portal | Email | Borrower, cc Agent |
| 23 | Reinstatement Request (v2) | Borrower pays full balance after cancellation, before UEP refund | Application Portal (via Lob) | USPS certified mail | Carrier |
| 24 | Reinstatement Request notification (v2) | Concurrent with #23 | Application Portal | Email | Borrower, cc Agent |
| 25 | Reinstatement decision notification (v2) | Carrier approves or denies reinstatement | Application Portal | Email | Borrower, cc Agent |
| 26 | Paid in Full notification | Borrower pays off loan | Borrower Portal | Email | Borrower |
| 27 | Borrower refund notification (v2) | UEP refund exceeds outstanding balance; Bridgeline disburses refund | Application Portal | Email | Borrower |

NLS config in MAP: system-level Statement alert by email; Late Loan Event at 11 days past due = "Late Fee assessment", note "Per Texas Finance Code §324.203; email sent by Borrower Portal"; loan-level XML adds `{borrower_email}` and the Statement alert.

For comparison, the newer CXL-SOP §4 ladder (pipeline, not MAP): T–10 statement, T–5, T–3, T–1 reminders (borrower + additional contacts); daily emails T+1 to T+16, agent cc at T+1, T+3, T+5, T+7, T+10 and every day T+11 to T+16; T+7–T+9 "Urgent — late fee in N days"; T+10 "Final reminder before late fee"; T+11 "Late fee assessed"; T+12–T+14 "Urgent — cancellation in N days"; T+15 "FINAL NOTICE — cancellation tomorrow"; T+16 "Policy cancelled for non-payment".

---

## 4. Legal citations / regulatory claims made (deduplicated, for verification)

1. **28 TAC §25.58** (NOITC): titled "Notice of Intent to Cancel"; sent to insured "with a cancellation date not earlier than ten days after the mailing date"; keep printout/copy if policy later cancelled as evidence of mailing; copy to the agent; (b) TMLIUA copy. Cited in SOP-2025 and CXL-SOP (text reproduced). SOP-2025 claims it requires the NOITC "be sent to both parties".
2. **28 TAC §25.59** (NOC): titled "Notice of Cancellation"; not sent to insurer before NOITC 10-day period expires; copies to insured, agent and "insured's permanent account file"; policy cancellation date = "the day following receipt of the notice of cancellation ... or the date specified on the notice of cancellation, whichever is later, unless otherwise stated in the insurance policy or by applicable law"; (b) TMLIUA. SOP-2025 claims NOC must be "mailed to all three parties" (carrier, borrower, agent).
3. **28 TAC §25.61** (record of collection contacts: date, method, contacted party, initiator, essence; include inbound contacts). SOP-2025, CXL-SOP.
4. **28 TAC §25.64** — COPY #7 claims NOPFA content "is governed by" it.
5. **Tex. Fin. Code §342.203** — CXL-SOP claims a late charge "may not be imposed until an installment has remained unpaid for at least ten days after its due date"; Bridgeline charges 5% at T+11, one per installment. (Verify whether §342.203 applies to insurance premium finance at all; Ch. 342 is consumer loans. The IPF late-charge rule may be in Tex. Ins. Code Ch. 651. Not resolved here.)
6. **"Texas Finance Code §324.203"** — MAP NLS config; almost certainly a typo for §342.203, but flag for verification.
7. **Tex. Ins. Code §651.161** — COPY #14 claims NOITC content governed by it and "must establish a 10-day cure period".
8. **Tex. Ins. Code §651.162** — COPY #21 claims NOC content governed by it.
9. **Texas Medical Liability Insurance Underwriting Association (Insurance Code, Article 21.49-3)** — quoted within §25.58(b)/§25.59(b) text.
10. **Power of attorney in the PFA** — CXL-SOP §5: "The right to cancel arises from the power of attorney granted in the Premium Finance Agreement"; NOC-T: cancels "pursuant to the authority granted".
11. **60-day UEP payment** — NOC-T demands unearned premiums incl. unearned commission "within 60 days from the Cancellation Date" (no statute cited; verify against Tex. Ins. Code §651.163 or similar).
12. **Acceleration / post-maturity interest** — COPY #19/#22: on NOC "your entire outstanding loan balance will become due and payable immediately"; interest "at the post-maturity rate of {post_maturity_rate}% per annum" (example 18). No citation; check PFA and statutory caps.
13. **Late fee 5% of unpaid installment** — SOP-2025, CXL-SOP; CXL-SOP says "consistent with the financed Premium Finance Agreement". COPY example $104.64 on $2,092.81 (= 5%).
14. **Money transmission / insurance licensing (PIF)** — claims FBO subaccounts in the agency's name mean the facilitator never "receives" funds and so stays out of state money-transmitter licensing; insurance-agent licence and premium-trust duties being worked through with counsel. Open, not settled.

---

## 5. Manual steps, judgment calls, exceptions, TBD / open items

**Manual steps / judgment calls**
- Daily morning review: confirm NLS Sync completed, review snapshot for anomalies, review Slack digest, confirm notice readiness (CXL-SOP §3.3).
- Confirm loan "remains uncured and the timeline is correct" before each statutory notice (CXL-SOP §5.2 step 1).
- Prepare the NOC by hand with correct insured/agency/carrier/loan/policy/balance/date (CXL-SOP §5.2 step 2).
- Submit NOITC and NOC to LetterStream; record mailing date, tracking ref, recipients (§5.2 steps 3–4).
- Monitor delivery tracking for carrier receipt (§5.2 step 5).
- Entire UEP / return-commission workflow (§6.2): open receivable, follow up with carrier and agent, apply in NLS, reconcile, pursue shortfall, decide residual (close / deficiency / refund).
- Reinstatement "case-by-case" (§5.3).
- SOP-2025 (old): authorize or deny each NOITC at T+1 and each cancellation at T+11; phone attempts at T+3 and T+7; "Obtain approval prior to sending any statutory notices"; calculate bad debt exposure.
- Pausing any job or comm type via feature flag (CXL-SOP §2).

**Exceptions / edge cases mentioned**
- Weekend/holiday deferring NOITC mailing to next business day: the reason NOC is at T+16 not ~T+11 (CXL-SOP §5.1).
- Paid-off loans excluded from delinquency processing (CXL-SOP §3.2).
- Failed/returned ACH not cured before due date becomes past due (CXL-SOP §3.1).
- Down-payment failure copies agent; other payment failures borrower only (CXL-SOP §3.1; MAP #5 vs #20).
- Agency-billed policies: agent owes return commission (CXL-SOP §6.1).
- Carrier retains minimum earned premium (CXL-SOP §6.1).
- UEP shortfall (pursue borrower) vs surplus (refund borrower) (CXL-SOP §6.2 step 6; MAP #27).
- Payments after cancellation date credited to balance but "Neither the tender nor the acceptance of such funds ... shall constitute a reinstatement" (NOC-T).
- TMLIUA-written policies need extra copies (TAC §25.58(b)/§25.59(b)); no procedure exists.
- Flow 2 is the only two-leg disbursement (FOF §4); Flows 3/4 when agency collects the DP.
- Reinstatement "at the carrier(s)' sole discretion and is not guaranteed" (COPY #19, #22).

**TBD / open / incomplete**
- SOP-2025: "Effective Date:" blank; UEP section truncated mid-sentence; reviewer comment on borrower+agent T+1 email ("This isn't strictly required, but feels like a best practice").
- COPY: NOPFA (#7), NOITC (#14), NOC (#21) bodies "to be drafted separately as a formal legal notice"; #23–25 reinstatement and #27 refund are "v2" with "Copy will be drafted once the ... process is defined".
- MAP: #23–25, #27 marked (v2).
- CXL-SOP §6.2: "escalating on a defined cadence" but no cadence defined; no deadline for applying UEP or refunding a surplus; no deadline for NOPFA in any SOP (only COPY's "within 30 days").
- FOF: "expected to be the default path under the QuoteWell arrangement" (Flow 2) — forward-looking.
- PIF: three open questions for Modern Treasury (receipt/licensing per state and contract language; subaccount per agency onboarding/KYB; wires/ACH credits/virtual accounts and return-window hold); insurance-licence question with counsel.
- No SOP covers: payoff quotes, voluntary/insured-requested cancellation, borrower refund timing, NOPFA follow-up/confirmation, or reporting to TDI.

---

## 6. Contradictions between files

1. **NOC timing:** SOP-2025 sends the NOC at **T+11** (after authorization, same day as late fee). CXL-SOP, MAP and COPY say **T+16**. CXL-SOP explains the buffer.
2. **Mail vendor/method:** SOP-2025 "Priority Express certified mail"; MAP "Application Portal (via Lob) / USPS certified mail"; CXL-SOP "LetterStream, Bridgeline's mailing provider" handled by the team.
3. **Who mails/creates notices:** MAP says Application Portal sends NOITC/NOC automatically via Lob; CXL-SOP says NOITC auto-generated but team mails it, and NOC is "created by the servicing team"; SOP-2025 says XT IPF authorizes each notice.
4. **Payment processor:** MAP/COPY reference **Stripe** ("Stripe ACH failure", "Link your bank account via Stripe", "failure reason from Stripe"); CXL-SOP says **Modern Treasury + Plaid**.
5. **Delinquency email cadence:** MAP has T+1, T+5, T+10, T+11, T+15, T+16 only; CXL-SOP has a daily email T+1 to T+16; SOP-2025 has T+1, T+3, T+7 emails plus phone calls.
6. **Pre-due reminders:** MAP T-10, T-5, T-1; CXL-SOP adds T–3. COPY #6 promises "a statement 10 days prior to each payment date, and reminders 5 days and 1 day before".
7. **Statement owner:** MAP says NLS Statement template; CXL-SOP says the pipeline's Communications Scheduler generates billing statements.
8. **Agent cc on milestones:** SOP-2025: borrower and agent at T+1, T+3, T+7. MAP: agent cc on all delinquency emails (T+1, T+5, T+10, T+11, T+15, T+16). CXL-SOP: agent cc at T+1, T+3, T+5, T+7, T+10 and T+11 onward only (T+2, T+4, T+6, T+8, T+9 borrower-only).
9. **Late-fee statute number:** CXL-SOP "Texas Finance Code §342.203"; MAP "Texas Finance Code §324.203".
10. **Statutory basis for notices:** SOPs cite 28 TAC §25.58/§25.59; COPY cites Tex. Ins. Code §651.161/§651.162. Not necessarily contradictory (rule vs statute), but each file cites only one.
11. **NOC recipients:** SOP-2025 and CXL-SOP add the "insured's permanent account file" (from §25.59); MAP lists only carrier, borrower, agent. NOC-T also has a "General Agent" block, which no SOP lists as a recipient.
12. **Failed-payment retry:** SOP-2025 says the LMS retries "one time" 24 hours after detection; CXL-SOP says nothing about retry (just failure → past due if not cured). (Repo context, not these files: ipf-borrower retries only R01/R09, up to 3 attempts per installment.)
13. **Default disbursement flow (internal to FOF):** the defaults table says disbursement default is "Wholesaler / MGA", yet Flow 1 (disburse to retail agency) is called "The default path today"; Flow 2 "expected to be the default path under the QuoteWell arrangement". COPY #4/#6 also assume gross premium to the agent (Flow 1).
14. **Times/time zones:** SOP-2025 uses CT (10am, 11am); CXL-SOP uses ET (9:00–11:00 am), "adjusted for daylight saving time".
15. **What "cure_deadline" means:** COPY #15/#16 say cancellation "proceedings will begin" at `cure_deadline` (due + 16); #19 says the NOC is mailed on `cure_deadline`; the field reference sets `cancellation_date` example equal to `cure_deadline` (May 1). Under §25.59 the effective cancellation date is the later of the day after carrier receipt or the date on the NOC, so the same date cannot be both the mailing date and (in general) the effective date. The NOITC also states a "CANCELLATION DATE" which, per CXL-SOP, must be at least 10 days after mailing; the files don't say how it is computed.
16. **Reinstatement trigger wording:** CXL-SOP "pays the full balance after the Notice of Cancellation but before the carrier returns unearned premium"; MAP "after cancellation, before UEP refund". Consistent in substance; CXL-SOP treats it as live (case-by-case), MAP as v2.
