# Internal Compliance Analysis — Response to Draft Counsel Memo (§ 651.110 Three-Tier Compensation)

> **Prepared by:** Bridgeline Compliance Agent (Q&A / Interpretation / Compare verbs against the loaded TX statute library; model `claude-opus-4-7`, with a clarity-check audit pass on every answer).
> **Date:** 2026-06-30 (Q1, Q5/Q6, and Q10 re-run and corrected 2026-06-30 — see §1).
> **Re:** Draft counsel memo dated 2026-06-29 — "Permissibility and disclosure of compensation to a licensed wholesaler (QuoteWell) and the retail agency in a three-tier premium finance distribution structure — Tex. Ins. Code § 651.110."
> **Status:** INTERNAL WORK PRODUCT — analysis, not legal advice. This is Bridgeline's own pre-counsel analysis of the twelve questions, grounded only in the loaded statute library. It is intended to sharpen the questions put to outside counsel (Pipkin / Mitchell Williams), not to replace counsel's opinion. Every substantive answer below has a full verbatim analysis in a companion file in this folder; the bottom-lines here are a synthesis layer over those verbatim outputs.

---

## 0. How to read this package

| File | Covers |
|---|---|
| `Q01_interpret_structure.txt` | Q1 + working position — overall verdict, focused on the discretionary-spread question (Interpretation verb) |
| `Q02_quotewell_agent.txt` | Q2 — is QuoteWell an "insurance agent" under § 651.110 |
| `Q03_Q04_disclosure_who_2pct.txt` | Q3 (who discloses) + Q4 (2% per-payee vs. aggregate) |
| `Q05_Q06_bonus_clawback.txt` | Q5 (discretionary vs. fixed vs. tiered) + Q6 (clawback under (f)(3)) |
| `Q07_651108_scope.txt` | Q7 — does § 651.108 reach downstream compensation |
| `Q08_Q09_disclosure_form_reapproval.txt` | Q8 (form/timing/placement) + Q9 (PFA form re-approval) |
| `Q10_rate_ceiling.txt` | Q10 — combined-rate ceiling (18% floor / 28% cap structure) |
| `Q11_compare_synthesis.md` | Q11 — multi-state comparison (TX/IL/FL/GA/TN) |
| `Q12_antirebating.txt` | Q12 — anti-rebating (Ch. 1806) / unfair-practices (Ch. 541) exposure |

The companion files contain the **verbatim** agent analysis, each followed by a `## CLARITY CHECK (auditor flags)` section (a second-pass audit). The clarity-check flags are part of the deliverable; do not strip them. **Note:** the clarity-check pass does not have the source text, so it flags quotations as possible "quote drift" out of caution. I have independently verified the load-bearing quotes against the database (see §1) — they are accurate; most "quote drift" flags are precautionary false alarms.

---

## 1. Methodology, corrections, and independent verification

Each question was run against the full loaded Texas corpus (608 current sections, incl. Ins. Code Ch. 651, Fin. Code Ch. 303 & 342, 28 TAC Ch. 25, and agent-licensing chapters 981 and 4051). The Interpretation verb was used for the overall verdict (Q1); the Q&A verb for the discrete legal questions; the Compare verb for the multi-state question (Q11).

**Two corrections were made after initial review (Q1, Q5/Q6, and Q10 were re-run with sharpened prompts):**

1. **The retail agency setting its own (discretionary) spread is NOT prohibited.** The first pass overstated this as "PROHIBITED as currently structured." On a careful read, **no provision of Chapter 651 turns on *who* sets the spread or distinguishes a discretionary spread from a fixed or tiered one.** The corrected Q1 verdict is **PERMITTED** (subject to the (f) conditions and the rate ceiling). The genuine (f)(3)(B) "bonus" risk attaches to **volume-tiered** structures, not to per-loan discretion — see Q5.
2. **The commercial rate ceiling is effectively 18%, not 28%.** The first pass surfaced § 303.009(c)'s 28% as the operative cap. That is wrong: 28% is only the *maximum the commercial ceiling can reach*. The operative ceiling is the computed, T-bill-indexed annualized ceiling, which **floors at 18% under § 303.009(a)** and has effectively been 18% in low-rate conditions — consistent with outside counsel's "18% maximum allowed by law" (Pipkin 2026-01-13, Issue 3). See Q10.

**Independently verified against the database (load-bearing text):**

- **§ 651.110, § 651.108, § 651.109** block quotes are **verbatim-accurate**.
- **§ 651.001(2-a)** defines "insurance agent" by **licensure** — Ch. 981 (surplus lines) + Ch. 4051 (general P&C), among others — **not** by transactional role. Both chapters are themselves loaded (981 = 60 sections; 4051 = 34). QuoteWell's two licenses put it squarely inside the definition.
- **§ 303.009(a)** 18% floor and **§ 303.009(c)** 28% commercial cap are verbatim-accurate; **§ 342.201(d)** is the gateway to the Ch. 303 alternative ceiling; **§ 303.011** publishes the in-force rate; **§ 303.012** "JUDICIAL NOTICE" exists.
- **§ 651.152(1)** requires "the finance charge expressed as an annual percentage rate" — so Chapter 651 *does* use APR for commercial PFAs as a required PFA content; **§ 651.101** is "BOOKS, ACCOUNTS, AND RECORDS"; **28 TAC §§ 25.84/25.85** are the records/retention rules. (All cited correctly by the agents.)
- **§ 651.162(c)** — unearned commission flows to the premium finance company on cancellation (as Q5/Q6 stated).
- **28 TAC § 25.31(a)** quote is verbatim-accurate; its reference to "Chapter 24" is the **pre-2003 codification** (Ch. 651 recodified former Art. 24.01 et seq. in 2003), not an error.

**One correction to carry forward (Q8/Q9):** the Q8/Q9 answer asserts in passing that "§ 651.151(b)" contains a "PFA legend." **That is wrong.** § 651.151(b) governs **signature** (a PFA may be signed by the insured's agent if it covers non-personal/family/household policies and premiums exceed $1,000). There is no required legend there. The rest of the Q8/Q9 analysis stands.

---

## 2. Executive summary

**Overall verdict (Q1): PERMITTED**, provided the § 651.110(f) commercial-lines conditions are met on every loan and the § 651.109 rate ceiling is not exceeded. The earlier "prohibited as structured" framing for the retail leg was an overstatement and has been corrected.

- **QuoteWell leg (fixed spread):** conditionally permitted under § 651.110(f). QuoteWell is an "insurance agent" under § 651.001(2-a) **because it is licensed** (Ch. 4051 + Ch. 981), so its compensation is inside § 651.110 — the "wholesaler-in-the-middle / no insured relationship" argument does **not** remove it (Q2).
- **Retail-agency leg (discretionary, agency-set spread):** also permitted. **Nothing in Chapter 651 prohibits the agency setting its own spread, or treats a discretionary spread differently from a fixed or tiered one.** A discretionary per-loan markup computed on each loan's actual financed premium is "based only on actual premiums financed" under (f)(3) (Q1, Q5).

**Cross-cutting findings:**

1. **(f)(3) regulates the *basis and form* of compensation, not who sets it or whether it varies.** It requires comp be "based only on actual premiums financed" and forbids two *forms*: an advance on future PFAs ((f)(3)(A)) and a "bonus for the agent agreeing to place finance agreements" ((f)(3)(B)). For commercial lines the statute *inverts* the consumer rule: what (a-1)(2) prohibits (comp keyed to premium volume), (f)(3) affirmatively *requires* (comp based only on actual premiums financed). And (f)(2) — which requires disclosure of comp "as a percentage of the premiums financed" — *presupposes* percentage-of-premium compensation is allowed.
2. **The real (f)(3)(B) risk is volume tiers, not discretion.** Of fixed / discretionary / tiered, the **volume-scaling tier** is the design closest to a prohibited "bonus for agreeing to place," because it rewards *placing more* agreements. A discretionary per-loan markup and a fixed published spread carry low (f)(3)(B) exposure. The one fact pattern that fails the "based only on actual premiums financed" test is compensation **not anchored to a specific funded loan's actual premium** (e.g., sign-on payment, guaranteed minimum, quarterly bonus pool, advance on "future loans").
3. **Clawback (cancellation/prepayment/default) is consistent with (f)(3)** — it trues comp down to premium actually financed-and-retained. The residual (and avoidable) risk is paying the full spread *up front*; cleaner to earn/pay as premium is earned (Q6).
4. **The rate ceiling is effectively 18%.** § 651.109(a) caps the rate at what Ch. 342 authorizes; via § 342.201(d) → § 303.009 the commercial ceiling is the computed annualized ceiling, **floored at 18% and capped at 28%**. 28% is headroom that only materializes if the published index rises above 18%; in practice the **18% floor binds**. The stacked structure (buy rate + QuoteWell spread + retail spread) must stay within whatever ceiling is in force, so **cap the retail spread** so no loan can breach it (Q10).
5. **Disclosure is the agency's responsibility, not Bridgeline's.** (f)(1)/(f)(2) place the duty on "the insurance agent." Bridgeline is the IPFC (§ 651.001(3)), not the agent — so the retail agency (and QuoteWell, as to its own comp) makes the insured-facing disclosure. **But** the (f) carve-out only protects Bridgeline's payment "if … the agent discloses," so an agent's failure collapses *Bridgeline's* (a-1) safe harbor. Require the disclosure by contract, supply the form, and keep proof of delivery (Q2, Q3).
6. **§ 651.110(f) is a per-person carve-out.** Each compensated agent must independently satisfy (f)(1)–(3) for its own compensation; the conservative reading is that **both** QuoteWell and the retail agency owe their own (f)(1) source disclosure and (f)(2) percentage disclosure (Q2, Q3).
7. **Structural question for counsel:** Bridgeline is not "the insurance agent," yet (f)'s conditions regulate *agent* conduct and (f) lifts only "(a-1) and (e)." How a non-agent IPFC "claims" a carve-out conditioned on agent disclosure is not spelled out — practically, Bridgeline preserves its (a-1) safe harbor only by requiring and documenting agent compliance (Q3 flag #8).
8. **2% threshold (Q4):** statute is silent on per-payee vs. aggregate; text supports **per-payee** ("received by the agent," singular, no aggregation language). Given "cannot be wrong," disclose the percentage regardless of the 2% line.
9. **§ 651.108 does not reach the downstream spreads (Q7):** it polices charges *imposed on the insured*, not how Bridgeline distributes finance-charge revenue it has lawfully earned. § 651.110 is the operative restriction on producer compensation.
10. **Multi-state (Q11): silence ≠ permission.** TX is the only loaded state with an on-point premium-finance inducement statute. IL/FL/GA/TN premium-finance chapters are silent, but their general anti-rebating statutes/rules are **not loaded**. **FL is materially more restrictive** (§ 627.840(3)(c) "inclusive of all charges" cap + § 627.835 forfeiture/2×). **GA** has a unique agent-licensure trigger (§ 33-22-16(6)); **IL** an agency-deeming risk (§ 5/513a9(e)).
11. **Anti-rebating (Q12): LIBRARY GAP.** Tex. Ins. Code **Chapter 1806** (anti-rebating) and **Chapter 541** (unfair practices) are **NOT loaded** (confirmed 0 sections). § 651.110(f) lifts only "(a-1) and (e)" — it does not immunize the structure from Ch. 1806 / Ch. 541. Retrieve and analyze before relying.

---

## 3. Question-by-question bottom lines

> Each bottom line is a synthesis. The **full verbatim analysis + clarity-check** is in the companion file named at the end of each item.

### Q1 — Does § 651.110(f) permit paying finance-charge-derived compensation to BOTH the retail agency and QuoteWell (commercial-lines only)?
**Yes — PERMITTED, subject to the (f)(1)–(3) conditions and the § 651.109 ceiling.** Commercial-lines status makes (f) the operative provision and switches off (a-1). Both legs qualify if each compensated agent satisfies (f)(1)–(3) for its own compensation. Critically, **no provision of Chapter 651 prohibits the retail agency setting its own discretionary spread, or treats discretionary differently from fixed or tiered** — the statute constrains the *basis/form* of comp, not who sets it. → `Q01_interpret_structure.txt`

### Q2 — Is QuoteWell an "insurance agent" subject to (a-1) / requiring the (f) carve-out?
**Yes — QuoteWell IS an "insurance agent" and its compensation is inside § 651.110.** § 651.001(2-a) keys the definition to **licensure**, not to holding the insured relationship. QuoteWell's Ch. 4051 (P&C) and Ch. 981 (surplus lines) licenses each bring it within the definition. The wholesaler framing does not remove it; (a-1)(1) reaches "accepting an application for" and "administering" PFAs, and embedding the spread in the rate is still indirect payment "in any manner." No alternative framework displaces § 651.110. → `Q02_quotewell_agent.txt`

### Q3 — Can the retail agency make the (f)(1)/(f)(2) disclosures for the whole stack, or must QuoteWell disclose separately? Whose responsibility is it?
**The disclosure duty is the agency's (and QuoteWell's), NOT Bridgeline's** — (f)(1)/(f)(2) run to "the insurance agent." Each compensated agent owes its own (f)(1)/(f)(2) disclosure; a **single consolidated writing** discharges both only if it separately names QuoteWell, states the source of its compensation, and states its percentage when the threshold is crossed. Bridgeline cannot discharge the agent's statutory duty by disclosing itself — but Bridgeline's *own* (a-1) safe harbor collapses if the agent fails, so require it by contract and retain proof. → `Q03_Q04_disclosure_who_2pct.txt`

### Q4 — Is the 2% threshold tested per-payee or against the aggregate?
**Statute is silent; the literal text supports per-payee.** "[T]he amount of compensation received by *the agent*" (singular), with no aggregation language — so QuoteWell tests its own spread and the retail agency tests its own. A regulator applying a remedial reading could push to aggregation; no corpus authority compels it. (f)(1) source disclosure has **no threshold**. **Recommended given "cannot be wrong": disclose the percentage regardless of the 2% line.** → `Q03_Q04_disclosure_who_2pct.txt`

### Q5 — Does QuoteWell's fixed spread satisfy (f)(3); is a discretionary or tiered spread different? Which carries the most "bonus" risk?
**Fixed, discretionary, and tiered are all permitted under (f)(3) if computed on actual premiums financed — but the TIERED volume-scaling design carries the MOST (f)(3)(B) "bonus" exposure**, because it rewards *placing more* agreements. A discretionary per-loan markup and a fixed published spread carry low exposure. The only design that fails "based only on actual premiums financed" is comp **not anchored to a specific funded loan's actual premium** (sign-on, guaranteed minimum, bonus pool, advance on future loans). Best practice: express comp as a **percentage of premiums financed**, avoid volume tiers/minimums/guarantees. → `Q05_Q06_bonus_clawback.txt`

### Q6 — Does the clawback (on cancellation/prepayment/default) create tension with (f)(3)?
**No — clawback *reinforces* (f)(3).** Recapturing unearned comp trues it to premium actually financed-and-retained, which is what "based only on actual premiums financed" contemplates. Chapter 651 has no clawback regime; the right derives from the producer contract. The one avoidable risk: paying the **full** spread up front (even subject to clawback) could be argued an "advance"; cleaner to earn/pay as premium is actually earned. → `Q05_Q06_bonus_clawback.txt`

### Q7 — Does § 651.108 reach compensation paid out of the finance charge, or only charges imposed on the insured?
**§ 651.108 is insured-facing only.** Its operative verb is "imposed"; Chapter 651's charge architecture (§§ 651.109, 651.151(c), 651.159, 651.166) is framed as what is taken from / charged to the insured. Paying producer compensation out of earned finance-charge yield is not a § 651.108 "charge or fee imposed" on the insured. **§ 651.110 — not § 651.108 — governs downstream compensation.** (If the finance charge were raised above the ceiling to fund comp, § 651.109/§ 342 binds and § 651.166 gives a 2× private remedy.) → `Q07_651108_scope.txt`

### Q8 — Required form, timing, placement of the (f) disclosures; any magic language?
**"In writing" is the only requirement; everything else is unspecified.** No prescribed document, timing, magic language, or font standard. § 651.153's formatting rules apply only to §§ 651.151–651.152, not § 651.110(f). Either embedding the (f) disclosures in the PFA **or** a separate writing **before** execution is facially compliant; § 651.155 contemplates separate "disclosure statement[s]." Logic favors at/before execution, but the statute does not command it. → `Q08_Q09_disclosure_form_reapproval.txt`

### Q9 — Does adding/referencing the (f) disclosures require re-approval of the commissioner-approved PFA form?
**Loaded text does not require re-approval; confirm the amendment procedure with TDI.** § 651.151(a) requires a commissioner-approved form; 28 TAC § 25.31(a) requires TDI review of forms at the **initial license application** plus an ongoing licensee duty to keep forms compliant, with **no express re-submission requirement** for later amendments. Unloaded TDI bulletins could speak to this; don't treat silence as proof none exist. → `Q08_Q09_disclosure_form_reapproval.txt`

### Q10 — Combined-rate ceiling: aggregate vs. per-spread; what ceiling applies?
**The aggregate all-in sell rate is tested against the Chapter 342 ceiling (not each spread separately), and that ceiling is effectively 18% — not 28%.** § 651.109(a) caps what the company may "take or receive from an insured." Via § 342.201(d) → § 303.009, the commercial ceiling is the computed, T-bill-indexed annualized ceiling, **bounded by an 18% floor (§ 303.009(a)) and a 28% commercial cap (§ 303.009(c))**. **28% is only the maximum the ceiling can reach; in low-rate conditions it floors at 18%** — matching counsel's "18% maximum allowed by law" (Pipkin, Issue 3). The exact in-force number is the published OCCC rate (§ 303.011), not a static figure in the corpus. Because the structure stacks spreads, **cap the retail spread** so no loan breaches the ceiling in force. → `Q10_rate_ceiling.txt`

### Q11 — Multi-state reach: must the analysis be repeated; any state more restrictive?
**Yes, repeat it state-by-state — and silence is not permission.** TX is the only loaded state with an express premium-finance inducement statute. IL/FL/GA/TN premium-finance chapters are silent on producer compensation, but the controlling rules likely sit in **unloaded** general anti-rebating chapters / admin rules. **FL more restrictive** (§ 627.840(3)(c) "inclusive of all charges" cap + § 627.835 forfeiture/2×); **GA** § 33-22-16(6) agent-licensure trigger; **IL** § 5/513a9(e) agency-deeming. Recommended uniform design: **default every state to the TX § 651.110(f) regime**, then layer FL's inclusive-cap test, GA's licensure workaround, IL's producer-naming caution. → `Q11_compare_synthesis.md`

### Q12 — Anti-rebating (Ch. 1806) / unfair-trade-practice exposure independent of § 651.110?
**Cannot be answered from the library — Chapter 1806 and Chapter 541 are NOT loaded (0 sections).** § 651.110(f) lifts only "(a-1) and (e)"; it does not immunize the structure from Ch. 1806 (anti-rebating) or Ch. 541 (unfair methods). **Satisfying (f) does NOT discharge Ch. 1806 / Ch. 541.** These — plus Ch. 4005 (agent sanctions) and the Texas DTPA, also unloaded — must be retrieved and analyzed by counsel. Ask counsel whether Ch. 1806 has a commercial / sophisticated-insured exception and whether it treats (f)-compliant comp as outside its scope. → `Q12_antirebating.txt`

---

## 4. Library gaps — authorities to retrieve before relying (consolidated)

**Texas:**
- **Tex. Ins. Code Chapter 1806** (anti-rebating) — NOT loaded. *Q12.*
- **Tex. Ins. Code Chapter 541** (unfair methods / deceptive acts) — NOT loaded. *Q12.*
- **Tex. Ins. Code Chapter 4005** (agent conduct/sanctions) — NOT loaded (only cross-referenced). *Q12.*
- **Texas DTPA** — NOT loaded; commercial-transaction exposure is fact-specific. *Q12.*
- **Current published OCCC annualized ceiling** (§ 303.011) — a real-time Texas Register figure, not a static corpus item. Needed to confirm the in-force rate (≥ 18%). *Q10.*

**Other states (Q11) — premium-finance chapters loaded, but the controlling anti-rebating/UTP authority is not:**
- **IL:** **215 ILCS 5/151** NOT loaded; admin rules **50 Ill. Adm. Code Pts. 3201–3205 REPEALED**.
- **FL:** **Fla. Stat. § 626.9541** NOT loaded (and § 627.901(1) cross-references it); **F.A.C. Rule 69O-196** NOT loaded.
- **GA:** **O.C.G.A. Title 33 Ch. 6 / Ch. 24** NOT loaded; **§ 33-22-15 Commissioner's rules** NOT loaded.
- **TN:** **Tenn. Code Ann. Title 56 Ch. 6 / Ch. 8** NOT loaded; **TN DCI rules** NOT loaded.

> Suggested next step on the Texas gaps: add Chapter 1806 / 541 / 4005 roots to `sources_tx.py`, run `python cli.py research --jurisdiction TX`, then re-run Q12. The `audit` verb also surfaces these as bare cross-references whose targets aren't loaded.

---

## 5. Recommended actions (Bridgeline-side, before counsel sign-off)

1. **Keep the retail spread premium-based, and avoid volume tiers.** Discretionary, agency-set per-loan pricing is fine; just ensure it is computed as a function of each loan's actual financed premium (a percentage, not a premium-independent flat fee), and **do not** add volume-scaling tiers, placement minimums, or guarantees — those are the structures that implicate § 651.110(f)(3)(B) (Q1, Q5).
2. **Document QuoteWell's fixed spread** as a percentage of premiums financed, no advance, no placement bonus — to sit cleanly in (f)(3) (Q5).
3. **Require per-payee written (f)(1)/(f)(2) disclosures by the agents** — each of QuoteWell and the retail agency discloses its **own** source and (best practice) percentage regardless of the 2% line; a single consolidated writing is fine only if it separately itemizes each. The duty is the agents'; supply the form and **retain proof of delivery**, because Bridgeline's carve-out depends on it (Q3, Q4).
4. **Earn/pay compensation as premium is actually earned**, not fully up-front, to remove (f)(3)(A) "advance" risk while keeping the clawback (Q6).
5. **Cap the all-in rate at the in-force ceiling (effectively 18%; confirm the current published OCCC rate).** System control so that buy rate + QuoteWell spread + retail spread can never breach the ceiling on any loan (Q10).
6. **Confirm with TDI** whether amending the commissioner-approved PFA form to carry the (f) disclosures requires re-submission (Q9).
7. **Build the agreements** (Bridgeline↔QuoteWell; QuoteWell↔retail) with: reps/warranties of per-transaction (f)(1)–(3) compliance; delivery + evidence of insured disclosures; prohibition on advances/placement bonuses and volume tiers; flow-down clause; indemnity covering §§ 651.110, 651.108, 651.111 and Ch. 1806/541 (Q5, Q12).
8. **Retrieve and analyze the unloaded authorities in §4** before deploying in any state — especially TX Ch. 1806/541 and FL § 626.9541 / Rule 69O-196.

## 6. The sharpest questions to put to outside counsel

1. **(f) flows to a non-agent.** How does Bridgeline (not "the insurance agent") claim a carve-out whose (f)(1)–(2) conditions regulate *agent* conduct? Is contractual assurance + documentation of agent compliance sufficient to preserve Bridgeline's own (a-1) safe harbor? (Q3 flag #8)
2. **2% threshold** — per-payee or aggregate across QuoteWell + retail? (Q4)
3. **Multi-agent (f)** — does (f) cleanly permit compensating two licensed agents in one chain on one PFA, and may a single consolidated insured disclosure satisfy both? (Q2, Q3)
4. **(f)(3)(B) "bonus"** — confirm that a **volume-tiered** spread is the real exposure and that a discretionary per-loan markup is not; how far does (f)(3)(B) reach back-end tiers? (Q5)
5. **Rate ceiling** — confirm the operative commercial ceiling is the published § 303.009 annualized ceiling (≥ 18% floor), not 28%, and the current published figure. (Q10)
6. **Ch. 1806 / Ch. 541** — independent anti-rebating / UTP exposure, and any commercial carve-out? (Q12)
7. **FL inclusive cap** — does § 627.840(3)(c) convert embedded compensation into a rate-cap violation? (Q11)

---

*Generated by the Bridgeline Compliance Agent. Per-question answers are logged in the `questions` table (Supabase project `iizbqagskakupfduxqxp`) and are auditable via `python cli.py directory --jurisdiction TX`. The Q11 multi-state comparison PDF is at `outputs/compare/20260630-051034_in-a-commercial-lines-insurance-premium-finance-transaction-.pdf`.*



<div style="page-break-before: always;"></div>

# Part II — Full Verbatim Analyses

Each section below is the **verbatim** output of the compliance agent for that question, followed by its clarity-check audit. Console metadata has been removed; the legal analysis and all clarity-check flags are unaltered.




<div style="page-break-before: always;"></div>

# Q1 + Working Position — Overall Three-Tier Structure (Interpretation verb)

# 1. PROPOSED ACTION

Bridgeline pays the retail producing agency a per-loan "agency spread" added to Bridgeline's buy rate. The spread is (a) computed against the premium financed on each loan, (b) built into the rate the insured pays, (c) paid monthly, (d) subject to clawback on cancellation/prepayment/default, and (e) **set per loan at the agency's discretion** (the agency selects its own markup on each transaction). All financed transactions are commercial-purpose and satisfy the disclosure/percentage/non-bonus conditions of TIC §651.110(f). The narrow question: does TIC Ch. 651 — principally §651.110 — prohibit the agency from setting its own (discretionary) spread, as opposed to Bridgeline publishing a fixed or tiered spread?

# 2. VERDICT

**PERMITTED** — but with one residual area of regulator-facing risk (see §7).

No provision of Chapter 651 turns on **who sets** the spread, and no provision distinguishes a discretionary spread from a fixed or tiered spread, provided the §651.110(f) commercial-lines conditions are satisfied and the maximum interest rate ceiling in §651.109 (via Tex. Fin. Code Ch. 342) is not exceeded.

# 3. GOVERNING RULE

- **Tex. Ins. Code §651.110(a-1)** — general prohibition on inducements/profit-sharing/fee-sharing with insurance agents.
- **Tex. Ins. Code §651.110(f)** — express commercial-lines carve-out from §651.110(a-1) and §651.110(e).
- **Tex. Ins. Code §651.109** — interest rate ceiling (incorporates Tex. Fin. Code Ch. 342). See also per outside counsel memo, 2026-01-13, Pipkin (Issue 1).
- **Tex. Ins. Code §651.111** — false/misleading advertising; rates "stated fully and clearly."
- **Tex. Ins. Code §651.151–.153** — required disclosure content/form on the PFA, including the "finance charge" and "annual percentage rate."

# 4. DISTINCT OBLIGATIONS

These are SEPARATE obligations; satisfying one does NOT discharge the others.

| # | Who | What | To Whom | By When | Authority |
|---|-----|------|---------|---------|-----------|
| 1 | Bridgeline + agency | Aggregate finance charge (buy rate + spread) must not exceed the §342 ceiling incorporated by §651.109 | Borrower / regulator | Each loan, at inception and on any amendment | TIC §651.109; Tex. Fin. Code Ch. 342 |
| 2 | Agency | Written disclosure of source of compensation received as a result of insured entering the PFA | Insured (commercial) | At placement | TIC §651.110(f)(1) |
| 3 | Agency | If compensation exceeds 2% of premium financed, disclose the amount **as a percentage of the premium financed**, in writing | Insured (commercial) | At placement | TIC §651.110(f)(2) |
| 4 | Bridgeline + agency | Compensation must be based only on actual premiums financed; not paid as (A) advance on future PFAs or (B) a bonus for agreeing to place finance agreements | Each other / regulator | Continuous | TIC §651.110(f)(3) |
| 5 | Bridgeline | Accurate PFA disclosures: amount financed, finance charge, APR, schedule, etc. | Insured | At/before execution | TIC §§651.151–.153 |
| 6 | Bridgeline / agency | No false, misleading, or deceptive advertising of rates, terms, or conditions | Public | Continuous | TIC §651.111 |
| 7 | Bridgeline | Maintain books/records sufficient to demonstrate compliance, including spread calculations on each loan | TDI on examination | Continuous; retain 4 years after final entry | TIC §651.101; 28 TAC §25.84 |

# 5. REASONING

**Step 1 — The general prohibition (§651.110(a-1)) would, on its face, capture this arrangement.**

Section 651.110(a-1) prohibits a premium finance company and its affiliates from:

> "(1) directly or indirectly pay[ing], allow[ing], giv[ing], or offer[ing] to pay, allow, or give in any manner to an insurance agent ... any consideration, compensation, or inducement for soliciting, accepting an application for, delivering, or administering premium finance agreements;
> (2) pay[ing] ... an insurance agent ... to share the profits of any person ... if any portion of the share of profits is determined, either in whole or in part, by the amount of premium dollars financed or premium finance agreements placed; or
> (3) pay[ing] ... an insurance agent ... to share any portion of fees, including late fees, that are related to the premium finance agreement."

An agency spread computed as a percentage of premium financed and built into the rate would, absent more, look like profit-sharing keyed to "the amount of premium dollars financed" (§651.110(a-1)(2)) and/or sharing in interest/fees on the PFA (§651.110(a-1)(3)).

**Step 2 — §651.110(f) switches the (a-1) prohibition off for commercial lines that meet three conditions.**

The statute is explicit:

> "(f) Subsections (a-1) and (e) **do not apply** to a person, partnership, or other entity described by Subsection (a) and involved in transactions related to the financing of insurance premiums **for commercial lines of insurance** if, with respect to those transactions:
> (1) the insurance agent discloses in writing the source of any compensation to be received by the agent as a result of the insured entering into a premium finance agreement;
> (2) the agent provides in writing to the insured the amount of compensation, **as a percentage of the premiums financed**, if the amount of compensation received by the agent exceeds two percent of the premium amount financed; and
> (3) the amount of compensation is based only on actual premiums financed and is not paid as:
>   (A) an advance on future premium finance agreements; or
>   (B) a form of bonus for the agent agreeing to place finance agreements with the premium finance company."

Three observations are decisive:

(a) **Subsection (f)(2) presupposes percentage-of-premium-financed compensation.** It only requires disclosure where the percentage exceeds 2%. The Legislature could not have required the disclosure of a percentage-of-premiums-financed compensation amount unless percentage-of-premiums-financed compensation is permitted in commercial-line transactions. Put differently, the very practice that (a-1)(2) prohibits in consumer transactions is the practice (f) contemplates and conditionally permits in commercial transactions.

(b) **Subsection (f)(3)(A) and (B) carve out the only two forms of commercial compensation that remain prohibited:** (A) an advance on future PFAs, and (B) a "bonus for the agent agreeing to place finance agreements." A discretionary per-loan spread tied to actual premium financed on the specific loan is neither an advance nor a placement bonus. It is contemporaneous, transaction-specific compensation calculated only against premiums actually financed.

(c) **Nothing in (f) addresses who sets the spread.** The statute imposes a substantive constraint (the spread must derive only from actual premiums financed; no advances; no placement bonuses) and disclosure constraints (source disclosure always; percentage disclosure if >2%). It is **silent** on whether the percentage must be fixed by the finance company in a published rate sheet, tiered, or variable per-loan at agency discretion.

**Step 3 — There is no text in Chapter 651 that turns on WHO sets the spread or on whether the spread is fixed, tiered, or discretionary.**

I have searched §§651.001–.222 (the loaded text). No provision uses the words "fixed," "tiered," "uniform," "discretionary," "published," "rate sheet," or any analogue to require uniformity of compensation across loans or to require that the finance company (rather than the agent) determine the spread. The statute regulates:

- the **maximum aggregate finance charge** (§651.109, via Fin. Code Ch. 342);
- the **disclosure of the finance charge and APR** to the insured (§§651.151–.153);
- the **prohibition on misleading advertising of rates** (§651.111); and
- the **commercial-line conditions on agent compensation** (§651.110(f)).

A discretionary spread set by the agency on a per-loan basis is regulated by these provisions to the same extent — and in the same way — as a fixed or tiered spread published by Bridgeline:

- The aggregate APR disclosed on the PFA must remain within the §342 ceiling (Issue 1, per outside counsel memo, 2026-01-13, Pipkin).
- The agency must give the §651.110(f)(1) source-of-compensation disclosure on every commercial transaction, and the §651.110(f)(2) percentage disclosure whenever the spread exceeds 2% of premium financed — irrespective of whether the spread is fixed or chosen by the agency.
- The spread must remain "based only on actual premiums financed" (§651.110(f)(3)) — meaning it cannot be a flat dollar bonus untethered to a specific loan, an advance, or a placement reward.

A discretionary methodology does not, by being discretionary, transform compensation into an "advance" or a "bonus." Discretion goes to **how the percentage is selected for a given loan**, not to **what the percentage is computed against**.

**Step 4 — The two failure modes that would re-trigger prohibition.**

A discretionary agency-set spread becomes problematic only if its execution slips outside (f)(3):

(i) **If the discretion is exercised in volume tranches** ("agency keeps an extra 50 bps on all loans this quarter if it places 100 PFAs"), the compensation becomes a "bonus for the agent agreeing to place finance agreements" within (f)(3)(B). This is prohibited regardless of who labels it as a "spread."

(ii) **If the agency is paid upfront on future undefined PFAs**, the compensation is an "advance on future premium finance agreements" within (f)(3)(A). Prohibited.

A loan-by-loan discretionary markup, computed solely against actual premium on the specific loan in question, falls into neither bucket.

**Step 5 — Counsel's resolution does not contradict the statute.**

Outside counsel's January 2026 memo confirms (Issue 1) that Tex. Fin. Code §342 applies via §651.109 to commercial premium finance, which controls the **aggregate ceiling**. It does not opine on agency-set discretion specifically. Because the statute is silent on who sets the spread, and counsel has not opined that a discretionary spread is independently prohibited, the statutory text controls and permits the practice within (f).

**Step 6 — Practical equivalence among fixed, tiered, and discretionary structures.**

In legal effect under Chapter 651:

| Structure | (f)(1) source disclosure | (f)(2) %-disclosure if >2% | (f)(3) actual-premium-only test | Subject to §342 ceiling |
|---|---|---|---|---|
| Fixed spread (Bridgeline publishes) | Required | Required | Pass if no advances/bonuses | Yes |
| Tiered spread (Bridgeline publishes) | Required | Required | Pass if tiers do not function as placement bonuses | Yes |
| Discretionary spread (agency sets per loan) | Required | Required | Pass if no advances/bonuses | Yes |

Chapter 651 imposes identical obligations on all three. The statute does not single out the discretionary variant for stricter or different treatment.

# 6. CONDITIONS (PERMITTED)

For the discretionary per-loan agency-set spread to remain inside §651.110(f):

1. **Commercial only.** Apply this structure exclusively to commercial-purpose PFAs. This is consistent with Bridgeline's business profile (no consumer-purpose financing). The (a-1) prohibitions remain fully in force for any consumer transaction.
2. **Source-of-compensation disclosure (every loan).** The agency, not Bridgeline, must give the §651.110(f)(1) written disclosure to the insured at placement, identifying the source of the agency's compensation derived from the insured's entry into the PFA.
3. **Percentage disclosure when >2%.** Where the agency's selected spread (expressed as a percentage of premium financed) exceeds 2%, the agency must provide a written statement of the actual percentage to the insured (§651.110(f)(2)). For a discretionary methodology, this should be disclosed on the **specific loan** at the **specific percentage** chosen for that loan.
4. **No advances; no placement bonuses.** The compensation must be calculated only against actual premiums financed on the specific loan; Bridgeline may not pay the spread upfront in anticipation of future PFAs (§651.110(f)(3)(A)) and may not structure the spread as a reward for the agency's commitment to place a volume of PFAs (§651.110(f)(3)(B)).
5. **Aggregate rate ceiling.** The buy rate plus the discretionary spread, computed as an interest rate on the PFA, must not cause the aggregate finance charge to exceed the §342 ceiling (per §651.109; per outside counsel memo, 2026-01-13, Pipkin, Issue 1). Bridgeline's onboarding/underwriting systems must enforce a hard cap that prevents the agency from selecting a spread that, combined with the buy rate, breaches the ceiling on any individual loan.
6. **Accurate PFA disclosure.** The PFA disclosed APR/finance charge must reflect the actual rate charged to the insured, including the spread (§§651.151–.153). Bridgeline should not publish a "buy rate" to the insured; the insured sees the all-in rate.
7. **Recordkeeping.** Bridgeline must maintain, per §651.101 and 28 TAC §25.84, loan-level records showing for each PFA the buy rate, the spread selected by the agency, the resulting APR, and the agency's disclosure to the insured under (f)(1) and, where applicable, (f)(2). These records must be available on TDI examination.
8. **Advertising hygiene.** Neither Bridgeline nor the agency may advertise a "rate" that omits the spread or misleads the insured as to the all-in cost (§651.111).

# 7. RISK (ambiguity surfaces in execution, not in the text)

The statute is unambiguous that §651.110(f) does not prohibit a discretionary spread per se. The residual risk is execution-driven and reputational, not textual:

- **Regulator framing.** A TDI examiner reviewing a portfolio in which the agency exercises discretion may scrutinize the population of spreads more closely than a published fixed or tiered structure, looking for indicia that discretion is being used to reward placement volume (i.e., that the "discretion" in fact tracks production thresholds and therefore functions as a §651.110(f)(3)(B) bonus). The legal test is whether the spread on each loan was computed only against actual premiums financed on that loan; the practical test a regulator may apply is whether the pattern of spreads across loans correlates suspiciously with placement volume.
- **Disclosure mechanics.** Under a fixed or tiered structure, Bridgeline can pre-print or pre-program the (f)(2) percentage disclosure. Under a discretionary structure, the disclosure must be assembled per loan with the actual percentage chosen by the agency. Operational failure to deliver the (f)(2) disclosure on a loan where the agency selected a >2% spread is a statutory violation.
- **Anti-evasion concerns.** If a court or regulator concludes that the "discretion" is in substance an advance or a placement-volume reward dressed up as per-loan markup, §651.110(f)(3) snaps back, the carve-out is lost, and §651.110(a-1)(2)–(3) applies. This is a fact question, not a textual one.

These are risks of how a discretionary structure is operated, not of whether the statute permits one.

# 8. RECOMMENDATION

Adopt the discretionary agency-set spread for commercial-purpose PFAs only, with (a) a hard system-enforced cap that prevents the all-in rate from breaching the §342/§651.109 ceiling, (b) per-loan delivery of the §651.110(f)(1) source disclosure and the §651.110(f)(2) percentage disclosure whenever the chosen spread exceeds 2% of premium financed, and (c) a contractual prohibition in the producer agreement against any arrangement under which the spread functions as a placement bonus or advance on future PFAs (§651.110(f)(3)). The statute does not prohibit agency-set discretion as such, and a discretionary structure is not materially different in legal treatment from a fixed or tiered structure under Chapter 651 — the same disclosures, ceiling, and anti-bonus/anti-advance constraints apply identically to all three.

---

## CLARITY CHECK (auditor flags)

1. **Quote drift risk on §651.110(a-1) text.** In §5 Step 1, the draft presents block-quoted statutory text for §651.110(a-1)(1)–(3). The phrasing ("directly or indirectly pay, allow, give, or offer..."; "to share the profits of any person... if any portion of the share of profits is determined, either in whole or in part, by the amount of premium dollars financed"; "to share any portion of fees, including late fees") is plausible but presented as a verbatim quotation. The question prompt itself only paraphrases (a-1)(2) more loosely ("determined ... by the amount of premium dollars financed"). If the actual statutory wording differs (e.g., the verbs, the "in any manner" placement, the exact (a-1)(3) formulation, or whether (a-1)(1) closes with "premium finance agreements" vs. another formulation), the quote is wrong. **Corrected framing:** either verify against the current Texas Insurance Code text and confirm verbatim accuracy, or convert to a clearly-marked paraphrase ("in substance, §651.110(a-1) prohibits...") rather than a block quote.

2. **Quote drift risk on §651.110(f).** Same issue. The block quote in Step 2 is presented as verbatim ("Subsections (a-1) and (e) do not apply to a person, partnership, or other entity described by Subsection (a)..."). The prompt only quotes fragments of (f)(3). **Corrected framing:** verify the full (f) text — particularly the opening clause and the (f)(1) wording — against the code, or downgrade to paraphrase.

3. **Citation to 28 TAC §25.84 (Distinct Obligations row 7 and Conditions item 7).** The draft cites "28 TAC §25.84" for premium finance recordkeeping and a "retain 4 years after final entry" period. Texas premium finance company rules sit in 28 TAC Chapter 25 generally, but the specific section number and the four-year retention period are asserted with confidence and were not in the prompt. If §25.84 is not the correct recordkeeping rule (or if the retention period differs), this is a misstatement to a regulated client. **Corrected framing:** verify the rule citation and retention period, or replace with "applicable TDI recordkeeping rules in 28 TAC ch. 25" without a specific subsection or duration.

4. **Citation to §651.101 for recordkeeping.** Draft cites §651.101 for the books-and-records obligation in both the table (row 7) and Conditions item 7. §651.101 in Chapter 651 concerns licensing in the typical numbering; the recordkeeping obligation is generally elsewhere in the chapter. **Corrected framing:** verify the correct recordkeeping section before delivery.

5. **§§651.151–.153 disclosure citations.** Draft attributes "amount financed, finance charge, APR, schedule" disclosure content to §§651.151–.153. The Chapter 651 PFA-content provisions exist, but the exact section range and whether all four elements (especially "APR" as such, which is a TILA construct) appear in those sections should be verified. Asserting "APR" as a Chapter 651 statutory disclosure label may import a TILA/Reg Z concept into a commercial transaction where it does not apply. **Corrected framing:** confirm Chapter 651 actually uses "annual percentage rate" terminology for commercial PFAs (TILA/Reg Z does not reach commercial-purpose credit), and if not, drop "APR" from the §651.151–.153 description.

6. **Internal inconsistency between Condition 6 and the §651.110(f)(2) regime.** Condition 6 states "Bridgeline should not publish a 'buy rate' to the insured; the insured sees the all-in rate." Meanwhile, §651.110(f)(2) (as paraphrased throughout) requires the agency to disclose its compensation as a percentage of premiums financed when >2% — which inherently discloses the spread component separately from the buy rate. The two are not contradictory but a quick reader could read Condition 6 as suggesting the spread should be invisible as a discrete component, which conflicts with the (f)(2) disclosure obligation surfaced in Conditions 2–3. **Corrected framing:** clarify that the all-in finance charge/rate must be disclosed on the PFA itself (§§651.151 et seq.) AND, separately, the agency must disclose its compensation percentage to the insured under (f)(2) — these are two disclosures, not one.

7. **Aggregate-ceiling framing risks over-claiming §342's application.** The draft repeatedly states (rows 1, Condition 5, Recommendation) that "Tex. Fin. Code Ch. 342" caps the aggregate finance charge on commercial PFAs via §651.109, and attributes this conclusion to "outside counsel memo, 2026-01-13, Pipkin (Issue 1)." The user prompt did not ask the drafter to resolve the §342-applicability question and did not supply the Pipkin memo's actual conclusion. Whether Chapter 342 (a consumer-loan statute in significant part) applies to **commercial** premium finance via §651.109 is itself contested — §651.109's cross-reference may incorporate only specified subchapters or rate articles, not the whole of Ch. 342, and commercial transactions may be excluded by §342's own scope provisions. **Corrected framing:** either (a) cite the specific §342 article/subchapter that §651.109 actually incorporates and confirm it reaches commercial PFAs, or (b) state the ceiling rule as "the §651.109-incorporated ceiling (scope and applicable subchapter to be confirmed per the Pipkin memo)." Do not assert a flat "Ch. 342 ceiling applies" without identifying the operative subchapter.

8. **Reliance on uncited outside counsel memo.** The draft cites "outside counsel memo, 2026-01-13, Pipkin (Issue 1)" three times as authority for the §342 ceiling conclusion. The auditor cannot verify this memo exists or says what the draft says it says. For a "cannot be wrong" standing instruction, layering the verdict on an unverified secondary source is a risk. **Corrected framing:** either attach/quote the Pipkin memo's operative conclusion verbatim, or remove the citation and rest the ceiling point on the statute alone (with the scope caveat in flag 7).

9. **Step 4(i) example may overstate what (f)(3)(B) reaches.** The draft says "agency keeps an extra 50 bps on all loans this quarter if it places 100 PFAs" is a (f)(3)(B) "bonus for the agent agreeing to place finance agreements." That is a defensible reading, but (f)(3)(B)'s text (per the prompt) targets a bonus "for the agent agreeing to place finance agreements with the premium finance company" — arguably aimed at upfront inducements to enter an exclusive/preferred-placement arrangement, not at volume tiers on per-loan spreads. Confident characterization of the volume-tier hypothetical as "prohibited regardless of who labels it" may overstate. **Corrected framing:** present the volume-tranche hypothetical as "likely to be challenged as a (f)(3)(B) placement bonus" rather than as categorically prohibited, since the textual reach of (f)(3)(B) to back-end volume tiers is itself ambiguous.

10. **Headline "PERMITTED" understates the conditional nature.** The §2 Verdict reads "PERMITTED — but with one residual area of regulator-facing risk (see §7)." §7 in fact identifies three distinct execution risks (regulator framing, disclosure mechanics, anti-evasion), and the entire permission is contingent on eight conditions in §6 plus the unverified §342 scope point. A quick reader of the headline may take "PERMITTED" as unconditional. **Corrected framing:** "PERMITTED IF the §651.110(f) conditions and §6 operational conditions are satisfied on every loan; not permitted per se."



<div style="page-break-before: always;"></div>

# Q2 — Is QuoteWell an “Insurance Agent” Under §651.110?

> _Provenance: category: `licensing` · questions-table id: `8f4e98bb-640a-4271-bc54-a5bf5728c41f` · model `claude-opus-4-7`._

# RULE

Under Tex. Ins. Code §651.001(2-a), "insurance agent" is defined by reference to specific licensing chapters: "a person licensed under Subchapter E, Chapter 981 or Chapter 4051, 4052, 4053, 4054, 4055, 4056, or 4153." Because QuoteWell holds **both** an active Texas General Lines Agency license (Property & Casualty under Chapter 4051) **and** an active Texas Surplus Lines Agency license (under Subchapter E, Chapter 981), QuoteWell is an "insurance agent" within the §651.001(2-a) definition. The §651.110(a-1) compensation prohibitions therefore facially apply to payments made by an insurance premium finance company (IPFC) to QuoteWell in connection with financed transactions, regardless of whether QuoteWell holds the insured relationship or solicits the insured directly. The statute keys "insurance agent" status to licensure, not to functional role in the distribution chain. To avoid the §651.110(a-1) prohibition for commercial-lines transactions, the arrangement must satisfy the §651.110(f) carve-out conditions.

# STATUTORY BASIS

**Definition of "insurance agent" — Tex. Ins. Code §651.001(2-a):**
"'Insurance agent' means a person licensed under Subchapter E, Chapter 981 or Chapter 4051, 4052, 4053, 4054, 4055, 4056, or 4153."

**Core prohibitions — Tex. Ins. Code §651.110(a)–(a-1):**
Subsection (a) applies to "(1) an insurance premium finance company; (2) an insurance agent; (3) a premium finance agreement servicer; or (4) an affiliate, employee, agent, or other representative of an insurance premium finance company or a premium finance agreement servicer."

Subsection (a-1): "A person, partnership, or other entity described by Subsection (a) and involved in transactions related to the financing of insurance premiums may not:
(1) directly or indirectly pay, allow, give, or offer to pay, allow, or give in any manner to **an insurance agent or an employee of an insurance agent** any consideration, compensation, or inducement for soliciting, accepting an application for, delivering, or administering premium finance agreements;
(2) pay, allow, or offer to pay or allow an insurance agent or an employee of an insurance agent to share the profits of any person, partnership, or other entity if any portion of the share of profits is determined, either in whole or in part, by the amount of premium dollars financed or premium finance agreements placed; or
(3) pay, allow, or offer to pay or allow an insurance agent or an employee of an insurance agent to share any portion of fees, including late fees, that are related to the premium finance agreement."

**Commercial-lines carve-out — Tex. Ins. Code §651.110(f):**
"Subsections (a-1) and (e) do not apply to a person, partnership, or other entity described by Subsection (a) and involved in transactions related to the financing of insurance premiums for commercial lines of insurance if, with respect to those transactions:
(1) the insurance agent discloses in writing the source of any compensation to be received by the agent as a result of the insured entering into a premium finance agreement;
(2) the agent provides in writing to the insured the amount of compensation, as a percentage of the premiums financed, if the amount of compensation received by the agent exceeds two percent of the premium amount financed; and
(3) the amount of compensation is based only on actual premiums financed and is not paid as:
(A) an advance on future premium finance agreements; or
(B) a form of bonus for the agent agreeing to place finance agreements with the premium finance company."

# DISTINCT OBLIGATIONS

QuoteWell's wholesaler-in-the-middle posture does **not** create a separate legal framework. Two distinct compliance pathways are in play, and the answer enumerates each:

| # | Who Owes | What | To Whom | When | Authority |
|---|----------|------|---------|------|-----------|
| 1 | Bridgeline (IPFC) | Must NOT pay QuoteWell any consideration, compensation, or inducement for "soliciting, accepting an application for, delivering, or administering" PFAs; must NOT pay profit-shares tied to premium dollars financed or PFAs placed; must NOT pay any share of PFA-related fees | QuoteWell (as a licensed "insurance agent" under §651.001(2-a)) | At all times the arrangement is in effect | §651.110(a-1)(1)–(3) |
| 2 | Bridgeline + QuoteWell | If the financed transactions are commercial lines AND Bridgeline wishes to lawfully pay a per-loan spread, must satisfy ALL THREE §651.110(f) conditions: (i) written disclosure to the insured of the source of QuoteWell's compensation; (ii) written disclosure of the percentage if compensation exceeds 2% of premiums financed; (iii) compensation tied only to actual premiums financed, with no advance/bonus structure | The insured | At or before placement of the financed transaction | §651.110(f)(1)–(3) |

These are **independent** obligations in the sense that Obligation 2 is the **only** statutory mechanism by which an otherwise-prohibited Obligation 1 payment becomes lawful in the commercial context. Failing the §651.110(f) carve-out does not give rise to a separate violation — it leaves the §651.110(a-1) prohibition in force unrelieved. Conversely, satisfying §651.110(f) does NOT excuse compliance with the carve-out's literal terms; the disclosure must actually be made, in writing, to the insured.

**Critical point on substitution:** Satisfying Texas Department of Insurance licensing obligations (i.e., the fact that QuoteWell holds both a General Lines and a Surplus Lines license) does NOT discharge the §651.110(f) commercial-lines disclosure obligation. Conversely, providing the §651.110(f) disclosures does NOT cure a payment structure that would violate §651.110(a-1)(2) (profit share tied to premium dollars financed) or §651.110(a-1)(3) (sharing PFA fees) outside the carve-out's three permitted conditions.

# NUANCES / EXCEPTIONS

1. **The "fixed per-loan spread" structure must be tested against §651.110(f)(3).** A spread paid per financed loan tied to "actual premiums financed" can satisfy §651.110(f)(3) only if it is NOT structured as (A) an advance on future PFAs, or (B) a "form of bonus for the agent agreeing to place finance agreements with the premium finance company." A fixed-amount-per-loan structure that compensates QuoteWell for the act of placing loans with Bridgeline raises a real interpretive question whether it constitutes a "bonus for the agent agreeing to place finance agreements." The statute does not define "bonus." If the per-loan spread is paid only on each consummated loan and is calculated solely from the actual premiums financed on that loan (rather than as a flat placement fee independent of premium amount), it is more defensible. If it is a flat per-loan dollar amount unrelated to premium size, the §651.110(f)(3)(B) issue is sharper. The corpus is silent on the resolution.

2. **Built-into-the-rate vs. paid-by-the-IPFC is not a distinction the statute draws.** §651.110(a-1)(1) prohibits payment "directly or indirectly … in any manner." Embedding QuoteWell's spread in the rate paid by the insured does not move the payment outside the statute; it is still "indirectly" paid by Bridgeline to QuoteWell. Counsel cannot rely on the embedded-in-rate structure to avoid §651.110 analysis.

3. **Wholesaler/no-insured-relationship argument is unavailing under the statute as written.** §651.001(2-a) defines "insurance agent" by licensure, not by whether the agent holds the insured relationship or solicits the insured directly. §651.110(a-1)(1) prohibits payment for "soliciting, accepting an application for, delivering, or administering premium finance agreements" — the words "accepting an application for" and "administering" reach intermediary/wholesaler conduct, not only direct insured-facing solicitation. The corpus does not contain a wholesaler exemption.

4. **Disclosure must be made by "the agent" to "the insured."** §651.110(f)(1)–(2) places the disclosure obligation on "the insurance agent." Where the agent receiving compensation (QuoteWell) is not the same agent who holds the insured relationship (the retail/producing agent), the statute does not expressly address which agent must make the disclosure, or whether the producing agent's disclosure of QuoteWell's compensation satisfies the statute. This is a genuine textual gap. The conservative reading is that the disclosure of QuoteWell's compensation must reach the insured, in writing, regardless of which licensed person physically delivers it; the safer practice is to have both the retail agent and QuoteWell make written disclosure, or for the retail agent to disclose QuoteWell's compensation as part of a unified disclosure package.

5. **2% threshold triggers a percentage disclosure.** Under §651.110(f)(2), if QuoteWell's compensation exceeds 2% of the premiums financed, the written disclosure to the insured must state the amount "as a percentage of the premiums financed." If the per-loan spread is at or under 2%, only the source-of-compensation disclosure under §651.110(f)(1) is required (not the percentage figure).

6. **Insurance-agent ownership of an IPFC — §651.110(e) — is a different carve-out and does not apply.** §651.110(e) addresses an insurance agent being sole owner of an IPFC. Bridgeline's profile does not indicate that QuoteWell owns Bridgeline, so §651.110(e) is not the operative pathway.

7. **No alternative legal framework displaces §651.110.** The question asks whether QuoteWell's compensation is analyzed "outside 651.110 entirely or as something other than insurance-agent compensation." Under the loaded corpus, the answer is no: §651.001(2-a) supplies a licensure-based definition that captures QuoteWell, and §651.110(a) extends the prohibition's reach to "an insurance agent" without functional carve-outs for wholesalers.

# GAPS

1. **No statutory definition of "bonus" in §651.110(f)(3)(B).** Whether a fixed per-loan spread constitutes a "bonus for the agent agreeing to place finance agreements" is not addressed in the corpus. There is no commissioner rule in the loaded corpus interpreting this term.

2. **No statutory guidance on which agent makes the §651.110(f) disclosure when compensation flows to an intermediary agent rather than the producing agent.** The statute uses the singular "the agent" but the commercial wholesaler structure routinely involves multiple licensed agents in the chain. The corpus is silent.

3. **No statutory definition of "commercial lines of insurance" for §651.110(f) purposes.** The carve-out turns on the transaction being for "commercial lines," but the corpus does not contain a definition. Bridgeline's business profile confirms its book is entirely commercial-purpose, which is the relevant factual predicate, but the statutory term itself is undefined in the loaded text.

4. **No outside counsel memo in the loaded guidance addresses §651.110 wholesaler/intermediary compensation.** The Pipkin memo dated 2026-01-13 does not opine on §651.110(a-1)/(f) as applied to a wholesale intake channel like QuoteWell. The interpretive questions identified above remain unresolved by counsel guidance in the loaded corpus.

5. **No statutory guidance on whether building the spread into the APR (rather than paying it as a separate fee) affects disclosure mechanics.** §651.110(f)(2) requires disclosure as a "percentage of the premiums financed," not as a percentage of the APR. The corpus does not address how to present the disclosure when the compensation is embedded in the rate.

---

## CLARITY CHECK (auditor flags)

1. **Table Row 2 "To Whom" cell misidentifies the obligor and the recipient of disclosure relative to the narrative.** The table states the §651.110(f) obligation is owed by "Bridgeline + QuoteWell" to "the insured." But Nuance #4 explicitly concedes a textual gap: §651.110(f)(1)–(2) places the disclosure duty on "the insurance agent" (singular), and the statute does not address which agent must disclose when compensation flows to a wholesaler rather than the producing agent. The table presents as settled ("Bridgeline + QuoteWell" jointly owe the disclosure) what the narrative concedes is unresolved. Corrected framing: the table cell should read something like "the insurance agent (statutory ambiguity — see Nuance 4 / Gap 2 on which licensed agent in a wholesaler chain bears the duty)," and should not list Bridgeline as an obligor of the disclosure duty at all, since §651.110(f)(1)–(2) runs to "the agent," not to the IPFC.

2. **Table Row 2 framing "the only statutory mechanism by which an otherwise-prohibited Obligation 1 payment becomes lawful" risks reading §651.110(f) as a safe harbor for ALL three §651.110(a-1) prohibitions when it is only a carve-out from the subsection as a whole subject to its own three conditions.** The narrative immediately after the table says "satisfying §651.110(f) does NOT excuse compliance with the carve-out's literal terms" — but a quick reader of just the table could conclude that ticking the three (f) boxes legitimizes a profit-share tied to premium dollars financed (a-1)(2) or a fee-share (a-1)(3). The narrative's "Critical point on substitution" partially addresses this but is in tension with the table's blanket statement that (f) is the mechanism by which "an otherwise-prohibited Obligation 1 payment becomes lawful." Corrected framing: state explicitly that §651.110(f) lifts subsections (a-1) and (e) for commercial-lines transactions ONLY where the compensation structure itself fits within (f)(3)(A)–(B)'s permitted forms; a profit-share or fee-share structure that satisfies (f)(1) and (f)(2) disclosures but violates (f)(3) is NOT cured.

3. **Quote drift risk in §651.110(f) headline.** The draft states "Subsections (a-1) and (e) do not apply…" — this is presented as a direct quote. The auditor cannot verify, but flag for the drafter to confirm the actual statutory text says "Subsections (a-1) and (e)" and not, e.g., "Subsection (a-1)" alone, because the answer relies on this scope elsewhere (Nuance 6 distinguishes (e) as a separate carve-out, which would be inconsistent with (f) lifting (e) as well). If (f) lifts both (a-1) and (e), Nuance 6's framing of (e) as a "different carve-out [that] does not apply" is at minimum confusingly worded — (e) is a separate prohibition that (f) also lifts in the commercial context, not a parallel alternative pathway.

4. **Nuance #3 over-claims by paraphrasing statutory verbs.** The draft asserts that the words "'accepting an application for' and 'administering' reach intermediary/wholesaler conduct." This is interpretive, not textual. The statute lists the prohibited bases for compensation; it does not define those verbs or expressly state they capture wholesaler intake. Presenting this as what the statute does rather than as a defensible reading risks the client treating an unsettled construction as settled. Corrected framing: identify this as the better reading given the absence of a wholesaler exemption, and acknowledge it as an interpretive conclusion rather than statutory text.

5. **Gap #3 / commercial-lines scope assumption.** The draft says "Bridgeline's business profile confirms its book is entirely commercial-purpose, which is the relevant factual predicate." The question's facts establish QuoteWell's profile, not Bridgeline's; the draft assumes Bridgeline's book is entirely commercial without that being stated in the question. If any portion of the financed transactions are personal lines, §651.110(f) is unavailable for those and the (a-1) prohibition applies unrelieved. Flag the assumption explicitly so the client confirms the commercial-lines predicate transaction-by-transaction.

6. **Nuance #5 states the under-2% rule with unwarranted certainty.** "If the per-loan spread is at or under 2%, only the source-of-compensation disclosure under §651.110(f)(1) is required (not the percentage figure)." This is a reasonable read of (f)(2)'s "if … exceeds two percent" trigger, but the draft does not flag that (f)(2) could be read to require the percentage disclosure as a baseline with a 2% de minimis exception versus a triggered obligation. Given the client's "cannot be wrong" standing instruction, the safer framing is to note both readings or to recommend disclosing the percentage regardless.



<div style="page-break-before: always;"></div>

# Q3 + Q4 — Who Discloses, and the 2% Threshold (Per-Payee vs. Aggregate)

> _Provenance: category: `disclosures` · questions-table id: `ef28f3f6-65ca-415c-b189-d82cdbde18b4` · model `claude-opus-4-7`._

# RULE

For a commercial-lines premium finance transaction relying on the Tex. Ins. Code §651.110(f) safe harbor, the statute imposes the (f)(1) source-of-compensation disclosure and (f)(2) percentage-amount disclosure on "the insurance agent" — singular, undifferentiated as between retail and wholesale tiers. The statute does NOT expressly resolve (Q3) which agent in a two-tier distribution chain must make the disclosure, or whether a single retail-agent disclosure covering the entire compensation stack discharges the duty as to a wholesale agent's separate compensation; and does NOT expressly resolve (Q4) whether the two-percent threshold in (f)(2) is applied per-payee or to aggregate compensation. Both questions are STATUTORILY SILENT on the dispositive point.

# STATUTORY BASIS

Tex. Ins. Code §651.110(f) provides:

> "Subsections (a-1) and (e) do not apply to a person, partnership, or other entity described by Subsection (a) and involved in transactions related to the financing of insurance premiums for commercial lines of insurance if, with respect to those transactions:
> (1) the insurance agent discloses in writing the source of any compensation to be received by the agent as a result of the insured entering into a premium finance agreement;
> (2) the agent provides in writing to the insured the amount of compensation, as a percentage of the premiums financed, if the amount of compensation received by the agent exceeds two percent of the premium amount financed; and
> (3) the amount of compensation is based only on actual premiums financed and is not paid as:
>   (A) an advance on future premium finance agreements; or
>   (B) a form of bonus for the agent agreeing to place finance agreements with the premium finance company."

The persons to whom §651.110(a-1)'s anti-inducement and profit-sharing prohibitions apply are defined in §651.110(a):

> "(1) an insurance premium finance company;
> (2) an insurance agent;
> (3) a premium finance agreement servicer; or
> (4) an affiliate, employee, agent, or other representative of an insurance premium finance company or a premium finance agreement servicer."

"Insurance agent" is defined at §651.001(2-a) as "a person licensed under Subchapter E, Chapter 981 or Chapter 4051, 4052, 4053, 4054, 4055, 4056, or 4153." That definition encompasses BOTH retail general property and casualty agents (Chapter 4051) AND managing general agents/wholesalers/surplus lines agents (Chapters 4053, 981 Subch. E). The statute uses the singular "the insurance agent" / "the agent" in §651.110(f)(1)-(2) without differentiating tiers.

# DISTINCT OBLIGATIONS

| # | Who owes | What | To whom | When | Authority | Independent? |
|---|----------|------|---------|------|-----------|--------------|
| 1 | "The insurance agent" (retail) receiving compensation tied to the PFA | Written disclosure of the SOURCE of that compensation | The insured | At/before PFA execution (statute does not specify timing; see GAPS) | §651.110(f)(1) | This is the retail agent's own (f)(1) duty as to its OWN compensation |
| 2 | "The insurance agent" (wholesaler/QuoteWell) receiving compensation tied to the PFA | Written disclosure of the SOURCE of that compensation | The insured | At/before PFA execution | §651.110(f)(1) | This is the wholesaler's own (f)(1) duty as to its OWN compensation — see NUANCES on whether retail can discharge it |
| 3 | "The agent" (retail) if its compensation exceeds 2% of premium financed | Written disclosure of the AMOUNT, as a percentage of premiums financed | The insured | At/before PFA execution | §651.110(f)(2) | Triggered by retail's OWN compensation crossing 2% — see NUANCES on per-payee vs. aggregate |
| 4 | "The agent" (wholesaler/QuoteWell) if its compensation exceeds 2% of premium financed | Written disclosure of the AMOUNT, as a percentage of premiums financed | The insured | At/before PFA execution | §651.110(f)(2) | Triggered by wholesaler's OWN compensation crossing 2% — see NUANCES |
| 5 | "The insurance agent" (each of retail and wholesaler) | Ensure compensation is based only on actual premiums financed; not an advance; not a bonus | (Conduct standard; not a disclosure) | Continuously | §651.110(f)(3) | Each agent's own compliance |

**These are obligations attaching to EACH "insurance agent" that receives compensation as a result of the insured entering into the PFA.** The statute uses the singular "the insurance agent" / "the agent" but defines "insurance agent" broadly enough at §651.001(2-a) to encompass both tiers. Because the statute does not say the retail agent's disclosure substitutes for the wholesaler's, the safest reading is that each insurance agent receiving compensation through the PFA owes its own (f)(1) and (f)(2) compliance.

**Critically:** the (f) safe harbor is a per-person carve-out. §651.110(f) opens by exempting "a person, partnership, or other entity described by Subsection (a) and involved in transactions related to the financing of insurance premiums for commercial lines of insurance if, with respect to those transactions" the (f)(1)-(3) conditions are met. The carve-out runs to "a person" — meaning each agent who wants the benefit of (f) for its own compensation must individually satisfy (f)(1)-(3). If the wholesaler does not satisfy (f) as to its own compensation, the wholesaler does not get out from under §651.110(a-1)(2)'s and (a-1)(3)'s prohibitions on profit and fee sharing.

# NUANCES / EXCEPTIONS

**(Q3) Single retail disclosure covering the entire stack — sufficient?**

The statute is genuinely silent on whether one agent in the chain can make a consolidated disclosure that satisfies the (f)(1) and (f)(2) duties of another agent in the chain. Several textual signals bear on this:

- **Singular "the insurance agent" / "the agent" in (f)(1)-(2).** Read literally, the obligation runs to whichever insurance agent is receiving the compensation. There is no agency-of-disclosure provision allowing one agent to discharge another agent's duty.
- **Per-person structure of the (f) carve-out.** §651.110(f) exempts a "person … if, with respect to those transactions" the conditions are met. The conditions are framed per-person. To preserve the carve-out for the wholesaler's own compensation, the wholesaler's compensation has to be the subject of compliant (f)(1)-(3) treatment.
- **Practical/textual silence on who delivers the writing.** Nothing in §651.110(f) forbids a single written disclosure that itemizes both the retail agency's compensation AND the wholesaler's compensation, identifies the source of each, and (where applicable) states each amount as a percentage of premium financed. If that single instrument is provided in writing to the insured at or before PFA execution, both agents arguably satisfy their own (f)(1) and (f)(2) duties through that one document.

**The interpretive tension is this:** the statute does not say "the retail agent may make the wholesaler's disclosure"; it says each agent receiving compensation owes the disclosure. A consolidated disclosure prepared by the retail agency and delivered to the insured can substantively satisfy BOTH agents' duties only if (a) it identifies the wholesaler by name as a recipient and source, (b) it identifies the source of the wholesaler's compensation, and (c) it states the wholesaler's amount as a percentage of premium financed when the threshold is crossed. A retail-agency disclosure that only references "compensation to the agent" without separately surfacing the wholesaler's compensation does NOT, on the statutory text, discharge the wholesaler's separate (f)(1) and (f)(2) duties.

**TWO SEPARATE obligations: the retail agency's (f)(1)-(2) duties as to its own compensation, and the wholesaler's (f)(1)-(2) duties as to its own compensation. Satisfying the retail agency's duties does NOT discharge the wholesaler's duties unless the disclosure on its face identifies and discloses the wholesaler's compensation and source.** The statute does not expressly so provide either way; the conservative reading is that disclosure must reach each agent's own compensation.

**(Q4) Two-percent threshold — per payee or aggregate?**

The text reads: "if the amount of compensation received by the agent exceeds two percent of the premium amount financed." Three observations:

1. **"Received by the agent" — singular.** The grammatical antecedent is the same "agent" who is making the disclosure under (f)(1). On a literal reading, the threshold tests each agent's own compensation against premium financed. That favors a per-payee test.
2. **No aggregation language.** Nowhere does the statute say "the aggregate compensation received by all agents" or "the total compensation paid out of the financed premium." Compare other parts of this code that DO use aggregation language when intended. The absence of aggregation language in (f)(2) is meaningful.
3. **Consequence of per-payee reading.** Under a per-payee reading, if QuoteWell's spread is 1.5% and the retail agency's spread is 1.5%, neither agent's compensation alone crosses 2%, so neither agent owes (f)(2)'s percentage-amount disclosure — even though aggregate agent compensation extracted from the financed premium is 3%. This is a real interpretive gap and is the consumer-protection weak point of the per-payee reading.

**The statute is genuinely silent on aggregation.** The literal text supports a per-payee test. A regulator or court applying a remedial-purpose reading could push toward aggregation, but there is no textual hook to compel that result. Note also that §651.110(f)(1) — the source disclosure — has NO threshold and applies regardless of amount; so even where (f)(2)'s 2% trigger is not hit by either agent individually, both agents still owe (f)(1) source disclosures.

**Independence of (f)(1) and (f)(2):** (f)(1) is unconditional; (f)(2) is conditional on the 2% threshold. Each agent owes (f)(1) regardless of amount. Each agent owes (f)(2) only if its own (per the literal text) compensation crosses 2%. **These are TWO SEPARATE obligations within the (f) safe harbor; (f)(1) compliance does NOT discharge (f)(2) and vice versa.**

**(f)(3) is also independent and applies to BOTH agents.** Even if disclosure under (f)(1)-(2) is properly made, the (f) carve-out is forfeited as to any agent whose compensation is structured as an advance on future PFAs or a bonus for placement with the premium finance company. §651.110(f)(3). This is a conduct condition, not a disclosure condition.

**Form requirement.** Both (f)(1) and (f)(2) require disclosure "in writing." Oral disclosure does not satisfy the safe harbor.

**Consequence of failure.** If the (f) safe harbor is not satisfied as to an agent's compensation, that agent's compensation arrangement is tested under §651.110(a-1), which prohibits (i) paying or offering to pay an insurance agent any consideration "for soliciting, accepting an application for, delivering, or administering premium finance agreements," (ii) sharing profits where any portion is determined by the amount of premium dollars financed or PFAs placed, and (iii) sharing "any portion of fees, including late fees, that are related to the premium finance agreement." Loss of (f) protection therefore puts the underlying compensation flow itself at legal risk, not merely the disclosure paperwork.

**Scoping note — Bridgeline's business profile.** Bridgeline is the premium finance company, not the insurance agent. Bridgeline's own role in this question is to ensure that the agents through whom its PFAs flow (retail and wholesale) have made the required (f)(1)-(3) disclosures and structured compensation in a (f)(3)-compliant way, because Bridgeline itself is a "person… described by Subsection (a)" under §651.110(a)(1) and the (f) carve-out is what permits Bridgeline to participate in a compensation arrangement that would otherwise violate (a-1). If the agents fail their (f) duties, Bridgeline loses the carve-out for the same arrangement. Bridgeline's contractual and operational controls — requiring agents to deliver, and produce evidence of delivering, written (f)(1)-(2) disclosures to the insured — are how Bridgeline preserves its own (a-1) safe harbor.

# GAPS

The statute does not address the following points that are material to a two-tier (retail + wholesale) commercial PFA program:

1. **Whether a single consolidated written disclosure prepared by one agent can satisfy the (f)(1) and (f)(2) duties of another agent in the chain.** Silent. The conservative compliance posture is that the disclosure must identify each agent's compensation and source, regardless of who physically delivers the document to the insured.
2. **Whether the 2% threshold in (f)(2) is per-payee or aggregate.** Silent. Literal text supports per-payee; consumer-protection logic might support aggregate; no Texas court or TDI interpretation in the loaded corpus resolves this.
3. **Timing of the (f)(1) and (f)(2) disclosures.** §651.110(f) does not specify when the written disclosure must be delivered. By analogy to §651.151 (the PFA itself is signed by the insured) and the protective purpose of the section, disclosure at or before PFA execution is the only timing that meaningfully informs the insured's decision; but the statute does not say so expressly.
4. **Form and content specifics of the (f)(1) source disclosure.** The statute says "discloses in writing the source of any compensation." It does not prescribe a form, font, conspicuousness standard, or required content elements (e.g., whether "source" means the premium finance company by name, the type of payment, or the mechanism). Compare §651.153, which prescribes form/font for §§651.151-651.152 disclosures; no equivalent form rule applies to §651.110(f).
5. **Whether the (f)(2) percentage must be stated for each individual PFA or may be stated as a typical/maximum range.** Silent.
6. **Whether the (f) carve-out applies to compensation paid to an "affiliate, employee, agent, or other representative" of the premium finance company or the agent (§651.110(a)(3), (4)) the same way it applies to the insurance agent itself.** The (f) text refers to "the insurance agent" and "the agent" — not to affiliates or employees. If a wholesaler's affiliate (rather than the wholesaler itself) is the payee, the (f) carve-out's applicability is unclear.
7. **No TDI rule, no Texas appellate opinion in the loaded corpus interprets §651.110(f).** Outside counsel guidance from Pipkin (memo 2026-01-13) does not address §651.110(f). Absent authority, Bridgeline should not extrapolate from the statute's silence.
8. **Absent authority, the only defensible posture is: (a) require BOTH the retail agency and the wholesaler to make their own written (f)(1) source disclosures as to their own compensation; (b) require each agent independently to test its own compensation against the 2% threshold and provide the (f)(2) percentage disclosure if crossed; (c) permit, but do not require, the use of a single consolidated written disclosure that on its face separately identifies and discloses each agent's compensation and source; and (d) document each agent's compliance because failure as to either agent jeopardizes Bridgeline's (a-1) safe harbor for the entire arrangement.**

---

## CLARITY CHECK (auditor flags)

1. **Quote drift / citation accuracy on §651.001(2-a) definition.** The draft states: *"'Insurance agent' is defined at §651.001(2-a) as 'a person licensed under Subchapter E, Chapter 981 or Chapter 4051, 4052, 4053, 4054, 4055, 4056, or 4153.'"* The quoted chapter list is presented as verbatim statutory text and is then used to do real work (it grounds the conclusion that wholesalers/MGAs are "insurance agents" subject to (f)). If the actual subsection number or the chapter enumeration is off by even one chapter, the entire two-tier analysis is undermined. Corrected framing: either confirm the quote against the code and pin-cite precisely, or paraphrase ("the definition encompasses surplus lines agents and MGAs in addition to retail P&C agents") without quotation marks.

2. **Internal contradiction between Table rows 1–2 and the Q3 narrative regarding consolidated disclosure.** Table rows 1 and 2 state flatly that each agent owes its own (f)(1) duty and characterize them as independent. The Q3 narrative, however, says *"both agents arguably satisfy their own (f)(1) and (f)(2) duties through that one document"* if a single consolidated writing itemizes both. A quick reader of the table alone would conclude two physically separate disclosures are required; a quick reader of the narrative alone would conclude one document suffices. Corrected framing: add a parenthetical to table rows 1–4 cross-referencing the NUANCES section ("may be satisfied via a single consolidated writing that separately identifies this agent's compensation and source — see NUANCES"), or reconcile by stating the obligations are separate but the *delivery vehicle* may be consolidated.

3. **"Arguably" in Q3 understates the uncertainty the GAPS section acknowledges.** The Q3 narrative says a consolidated disclosure *"arguably"* satisfies both agents' duties if it itemizes each. GAPS item 1 then says this point is statutorily silent and the "conservative compliance posture" requires per-agent identification. The word "arguably" in the narrative reads as a soft endorsement; under the client's standing instruction that "anything surfaced cannot be wrong," this is over-confident for a point the draft elsewhere concedes is unresolved. Corrected framing: replace "arguably satisfy" with "may, on a textual reading, satisfy — but no authority confirms this, and the conservative posture is per-agent disclosure."

4. **(f)(2) per-payee conclusion stated more firmly in places than the silence supports.** Observation 1 under Q4 says *"On a literal reading, the threshold tests each agent's own compensation against premium financed. That favors a per-payee test."* This is appropriately hedged. But Table row 3 says the (f)(2) trigger is *"Triggered by retail's OWN compensation crossing 2%"* and row 4 mirrors it for the wholesaler — stated as the operative rule, with only a "see NUANCES" tag. A reader who relies on the table will treat per-payee as settled. Given GAPS item 2 expressly says this is silent and a regulator could push to aggregation, the table overstates. Corrected framing: table cells should read "Triggered if, on the per-payee reading (which is textually supported but unresolved), this agent's compensation crosses 2%; aggregation reading not foreclosed."

5. **"Comparison to other parts of this code that DO use aggregation language" is asserted without citation.** Q4 observation 2 says: *"Compare other parts of this code that DO use aggregation language when intended. The absence of aggregation language in (f)(2) is meaningful."* No specific provision is cited. If the client or a regulator asks for the comparator, the argument collapses. Corrected framing: either cite the comparator provision(s) or drop the comparative argument and rest on the plain-text singular "the agent."

6. **§651.110(a-1) summary in "Consequence of failure" is presented as a quote-like enumeration without quotation marks but with quoted fragments.** The passage interleaves quoted phrases (*"for soliciting, accepting an application for, delivering, or administering premium finance agreements"*; *"any portion of fees, including late fees, that are related to the premium finance agreement"*) with paraphrase. A sharp reader could treat the entire (i)/(ii)/(iii) structure as the statutory structure of (a-1). If (a-1)'s actual subdivision structure differs, this misrepresents the statute. Corrected framing: pin-cite each quoted fragment to its specific (a-1) subdivision, or label the (i)/(ii)/(iii) list as a paraphrased summary.

7. **GAPS item 6 raises the affiliate/employee payee issue but the rest of the answer assumes QuoteWell is itself the licensed "insurance agent."** The question describes QuoteWell as "a wholesaler." If QuoteWell is in fact a corporate entity holding an agency license, the analysis holds; if compensation actually flows to an affiliate or unlicensed entity, GAPS item 6 flags that (f) may not be available at all — a far more serious problem than a disclosure question. Corrected framing: state upfront, as a predicate assumption, that the analysis assumes QuoteWell itself holds a license under one of the chapters enumerated in §651.001(2-a); if it does not, the (f) safe harbor analysis changes materially and (a-1) liability is the live issue.

8. **"The (f) carve-out is what permits Bridgeline to participate" — overstated as to Bridgeline's own exposure pathway.** The Scoping note says *"the (f) carve-out is what permits Bridgeline to participate in a compensation arrangement that would otherwise violate (a-1)."* This frames Bridgeline's safe harbor as derivative of agent compliance. Whether (f)'s per-person carve-out, which by its terms exempts "a person… described by Subsection (a)" who meets (f)(1)-(3), operates to exempt Bridgeline (a premium finance company, which itself does not make (f)(1)/(f)(2) disclosures because it is not "the insurance agent") is a real question the draft does not analyze. The draft elsewhere correctly notes (f)(1)-(2) are agent duties — so how does Bridgeline, who cannot itself satisfy (f)(1)-(2), claim the (f) carve-out? Corrected framing: either explain the mechanism by which Bridgeline (a non-agent) benefits from a carve-out conditioned on agent conduct, or flag this as an additional GAP — the statute does not clearly explain how the (f) carve-out flows to non-agent (a) persons whose conduct is not what (f)(1)-(3) regulate.

9. **Timing assertion in table rows 1–4 ("At/before PFA execution") is stated as the operative rule, then conceded as silent in GAPS item 3.** The table says "At/before PFA execution (statute does not specify timing; see GAPS)" in row 1 but rows 2–4 omit the parenthetical caveat and read as if the timing rule is settled. Corrected framing: repeat the "statute does not specify; see GAPS" caveat in every row, or move timing out of the table entirely.



<div style="page-break-before: always;"></div>

# Q5 + Q6 — Fixed Spread as “Bonus” Under (f)(3)(B); Clawback Tension with (f)(3)

> _Provenance: category: `other` · questions-table id: `fdcaf374-a3c6-4610-9acc-a01006f66f6c` · model `claude-opus-4-7`._

# RULE

**Q5a.** Section 651.110(f)(3) imposes substantive limits on the *basis* and *form* of agent compensation in commercial-lines premium finance transactions, but it does NOT regulate who sets the spread, and it does NOT distinguish discretionary from fixed or tiered spreads. The statute is silent on the identity of the spread-setter and on the discretionary-vs-fixed distinction.

**Q5b.** A discretionary agency-set spread computed as a markup on each loan's actual financed premium is "based only on actual premiums financed" within the meaning of §651.110(f)(3) so long as the computation is, in fact, tied to the actual premium financed on that loan. The one fact pattern that fails: compensation paid that is *not* keyed to an actually-funded loan's financed premium — e.g., a lump sum or credit paid before the loan exists or paid without reference to the financed premium of a specific funded loan (which collapses into the prohibited "advance on future" agreements or "bonus for agreeing to place" categories of (f)(3)(A) and (B)).

**Q5c.** The TIERED spread that scales with volume carries the most §651.110(f)(3)(B) "bonus for agreeing to place" exposure. A discretionary spread set per-loan and a fixed published spread are both computed on the actual premium financed for each individual loan; a volume-scaling tier, by contrast, increases compensation based on the *number or aggregate volume* of finance agreements placed, which is the paradigmatic structure of a "bonus for the agent agreeing to place finance agreements."

**Q6.** The statute is silent on clawback of unearned compensation on cancellation/prepayment/default. Section 651.110(f)(3) speaks to how compensation is *structured and paid*, not to whether previously-paid compensation may be recouped when the underlying loan unwinds. A clawback that returns the agent's compensation to the level of *actual premiums financed and retained* is consistent with — indeed reinforces — the (f)(3) requirement that compensation be "based only on actual premiums financed." The corpus does not address clawback mechanics, and there is no provision that either authorizes or prohibits the practice.

# STATUTORY BASIS

**Section 651.110(f), Insurance Code** (verbatim):

> "Subsections (a-1) and (e) do not apply to a person, partnership, or other entity described by Subsection (a) and involved in transactions related to the financing of insurance premiums for commercial lines of insurance if, with respect to those transactions:
>
> (1) the insurance agent discloses in writing the source of any compensation to be received by the agent as a result of the insured entering into a premium finance agreement;
>
> (2) the agent provides in writing to the insured the amount of compensation, as a percentage of the premiums financed, if the amount of compensation received by the agent exceeds two percent of the premium amount financed; and
>
> (3) the amount of compensation is based only on actual premiums financed and is not paid as:
>
> (A) an advance on future premium finance agreements; or
>
> (B) a form of bonus for the agent agreeing to place finance agreements with the premium finance company."

**Section 651.110(a-1)** (the consumer-lines baseline that is switched OFF in commercial transactions meeting (f)) (verbatim, in relevant part):

> "A person, partnership, or other entity described by Subsection (a) and involved in transactions related to the financing of insurance premiums may not:
>
> (1) directly or indirectly pay, allow, give, or offer to pay, allow, or give in any manner to an insurance agent or an employee of an insurance agent any consideration, compensation, or inducement for soliciting, accepting an application for, delivering, or administering premium finance agreements;
>
> (2) pay, allow, or offer to pay or allow an insurance agent or an employee of an insurance agent to share the profits of any person, partnership, or other entity if any portion of the share of profits is determined, either in whole or in part, by the amount of premium dollars financed or premium finance agreements placed; or
>
> (3) pay, allow, or offer to pay or allow an insurance agent or an employee of an insurance agent to share any portion of fees, including late fees, that are related to the premium finance agreement."

Note the structural pivot: §651.110(a-1)(2) would prohibit sharing profits "determined, either in whole or in part, by the amount of premium dollars financed or premium finance agreements placed" — but §651.110(f) expressly turns that prohibition off for commercial-lines transactions meeting the three (f) conditions, replacing it with the narrower §651.110(f)(3) standard ("based only on actual premiums financed" and not "an advance on future" or "a bonus for agreeing to place").

# DISTINCT OBLIGATIONS

| # | Who | Owes What | To Whom | By When | Authority | Independent? |
|---|-----|-----------|---------|---------|-----------|--------------|
| 1 | Producing agent | Written disclosure of the **source** of any compensation received as a result of the insured entering the PFA | Insured | At or before placement (statute does not specify; commercial-reasonable interpretation = at placement) | §651.110(f)(1) | Independent of #2 and #3 |
| 2 | Producing agent | Written disclosure of the **amount** of compensation, as a percentage of premiums financed, IF compensation exceeds 2% of the premium amount financed | Insured | At or before placement | §651.110(f)(2) | Triggered only when the 2% threshold is met; independent of #1 and #3 |
| 3 | Lender + agent (joint structural obligation) | Ensure compensation is "based only on actual premiums financed" and NOT paid as (A) an advance on future PFAs or (B) a bonus for agreeing to place | The structural integrity of the (f) exemption itself | Continuously, at the time of each transaction | §651.110(f)(3) | Independent; failure of any of #1, #2, or #3 collapses the entire (f) safe harbor, dropping the transaction back into the (a-1) prohibitions |

These are FOUR SEPARATE compliance vectors (one for each subdivision of (f), plus the (a-1) baseline that snaps back if (f) fails). Satisfying #1 (source disclosure) does NOT discharge #2 (amount disclosure when > 2%), and neither discloses obligation #3 (structural compensation design). Compliance with #3 does not excuse the disclosure duties in #1 and #2. **If any one of the three (f) conditions fails, §651.110(a-1) reattaches in full, and the broader profit-sharing prohibition in (a-1)(2) governs the transaction.**

# NUANCES / EXCEPTIONS

**On Q5a (silence on identity of spread-setter and discretionary-vs-fixed).** Section 651.110(f)(3) is written in functional terms — what the compensation is *based on* and what form it is *paid as*. The statute contains no language addressing (i) who sets the spread (lender, agent, or jointly), (ii) whether the spread is fixed by schedule or discretionary per-loan, or (iii) whether the spread is uniform across loans. The corpus is silent on these points, and no provision of §651.110 turns on these distinctions. Counsel guidance does not address spread mechanics. **State plainly: the statute does not regulate who sets the spread or distinguish a discretionary spread from a fixed spread.**

**On Q5b (the one fact pattern that fails "based only on actual premiums financed").** "Based only on actual premiums financed" means each unit of compensation must trace to a specific premium that was actually financed under a specific PFA. The discretionary-vs-fixed character of the markup is irrelevant; what matters is the *anchor*. A discretionary agency-set spread, computed as a percentage or per-dollar markup applied to the actual financed premium of each funded loan, satisfies the "based only on actual premiums financed" prong because it is mathematically tied to that loan's actual financed premium. The fact pattern that fails: **compensation paid in advance of, or untethered from, a specific funded loan's actual financed premium** — for example, a sign-on payment, a quarterly bonus pool funded by the lender without reference to specific loans' financed premiums, a guaranteed minimum payment regardless of loans funded, or a credit applied to "future loans." Each of these collapses into either (f)(3)(A) ("advance on future premium finance agreements") or (f)(3)(B) ("bonus for agreeing to place").

**On Q5c (which design has the most (f)(3)(B) exposure).**

- *Discretionary per-loan spread*: The agency sets the markup on each loan; compensation is computed on that loan's actual financed premium. There is no volume trigger and no forward-looking inducement; the agent earns only on loans actually funded. Low (f)(3)(B) exposure.
- *Fixed published spread*: The lender publishes the spread; the agent earns the same per-loan amount regardless of volume. No volume trigger, no inducement to place additional agreements. Low (f)(3)(B) exposure.
- *Tiered spread scaling with volume*: The agent earns a *higher* per-loan markup once a volume threshold is crossed. The economic effect is to reward the agent for *placing more* finance agreements, which is the exact behavioral incentive that §651.110(f)(3)(B) prohibits as "a form of bonus for the agent agreeing to place finance agreements with the premium finance company." Even though each individual loan's compensation is technically "based on" that loan's actual premium, the *structure* of the tier ties the rate of compensation to the volume of agreements placed. This is the design that most squarely implicates (f)(3)(B).

Interpretive tension to flag: §651.110(f)(3)(B) prohibits compensation "paid as ... a form of bonus for the agent agreeing to place finance agreements." A literal reading targets compensation that is *paid as* a bonus (i.e., a discrete bonus payment). A purposive reading — consistent with the structure of §651.110, which was clearly designed to police inducements to steer financing — would reach a tiered spread that functions economically as a volume bonus, even if each individual loan's payment is computed on that loan's premium. The statute does not resolve this tension, and the corpus contains no commissioner interpretation or appellate decision on it. **A tiered volume-scaling spread should be treated as carrying material (f)(3)(B) risk until resolved.**

**On Q6 (clawback tension).** Section 651.110(f)(3) governs how compensation is structured and paid going *in*. It does not address the recoupment of compensation when a loan unwinds. Two readings are possible:

- *Clawback is consistent with (f)(3)*: The phrase "based only on actual premiums financed" is naturally read to refer to premiums actually financed *and retained* in the transaction. When a borrower cancels or defaults and the carrier returns unearned premium, the financed premium that ultimately existed is less than the originally contracted amount. Clawing back agent compensation to the level of premium actually financed-and-retained is precisely what "based only on actual premiums financed" would require if read in the present-perfect sense. Under this reading, clawback *enforces* (f)(3) rather than violating it.
- *Clawback as creating an "advance" problem*: One could argue that paying full commission at origination and then clawing back creates a transient state in which the agent has received an "advance" relative to the ultimately-earned amount. But (f)(3)(A) prohibits advances "on future premium finance agreements" — that is, advances against agreements not yet made — not advances within a single agreement that are later trued up. The corpus does not collapse intra-agreement trueups into the (f)(3)(A) prohibition, and reading it to do so would be in tension with ordinary commission-accounting practice.

**The statute is silent on clawback mechanics.** The corpus contains no provision either authorizing or prohibiting agent compensation clawback on cancellation/prepayment/default in the commercial premium finance context. Counsel guidance does not address this issue. The better-supported reading is that clawback to the level of premium actually financed-and-retained is consistent with (f)(3), but this is an interpretive inference, not a textual resolution.

**Reminder of (a-1) inapplicability.** Per the express terms of §651.110(f), Subsection (a-1) does NOT apply to Bridgeline's commercial-lines transactions that satisfy (f)(1), (f)(2), and (f)(3). This means the broader (a-1)(2) prohibition on profit-sharing "determined, either in whole or in part, by the amount of premium dollars financed or premium finance agreements placed" does NOT govern Bridgeline's commercial-lines agent compensation arrangements, provided the (f) conditions are continuously satisfied. Should any one of the (f) conditions fail for a given transaction, (a-1) reattaches in full, and the more restrictive profit-sharing prohibition applies retroactively to that transaction.

**Client profile scoping.** Bridgeline finances only commercial-purpose premiums. The (a-1) consumer-lines baseline is therefore not the operative rule for Bridgeline's transactions, and the (f) exemption is the controlling framework. The TILA/Reg Z disclosure regime does not bear on §651.110(f); the (f)(1) and (f)(2) disclosures are stand-alone state-law obligations and are not satisfied by TILA disclosures.

# GAPS

1. **Statutory silence on spread mechanics.** Section 651.110 does not address (i) who sets the spread, (ii) whether spreads may be discretionary or must be fixed, (iii) whether spreads may scale with volume, or (iv) the maximum permissible spread. The statute regulates the *basis* and *form* of compensation, not its *amount* (except that (f)(2) triggers an amount-disclosure duty when compensation exceeds 2% of financed premium).

2. **No commissioner interpretation in the corpus on tiered volume-scaling spreads.** Whether a volume-tiered per-loan markup constitutes a prohibited "bonus for agreeing to place" under (f)(3)(B) is unresolved in the loaded materials. There is no TDI rule, advisory bulletin, appellate decision, or counsel memo on this specific structure. **This is a live risk area where Bridgeline should obtain outside counsel guidance before deploying a tiered-spread program.**

3. **No statutory or regulatory text on clawback of agent compensation on cancellation/prepayment/default.** The corpus does not address whether clawback is required, permitted, or prohibited. Industry practice and the natural reading of "based only on actual premiums financed" support clawback to the level of premium actually retained, but this is not textually resolved.

4. **No guidance on what "actual premiums financed" means in the context of mid-term endorsements or premium adjustments.** When an endorsement increases or decreases the financed premium during the term of the PFA, the corpus does not specify whether agent compensation should be re-computed on the adjusted financed premium.

5. **No guidance on the timing or form of the (f)(1) and (f)(2) disclosures.** Section 651.110(f) requires "written" disclosure but does not specify whether the disclosure must be (i) a stand-alone document, (ii) integrated into the PFA, (iii) provided before, at, or after PFA signing, or (iv) signed/acknowledged by the insured. Best practice (and the conservative reading) is a separate or clearly-segregated written disclosure delivered at or before PFA execution, but the statute does not compel a specific form.

6. **No guidance on disclosure of the source of compensation when the agent receives compensation from multiple sources** (e.g., both a commission from the carrier and a spread from the lender). Section 651.110(f)(1) requires disclosure of "the source of any compensation to be received by the agent as a result of the insured entering into a premium finance agreement," which textually targets PFA-related compensation only. Whether the carrier-paid commission must also be disclosed under (f)(1) is not addressed; it likely is not, because that commission is not received "as a result of the insured entering into a premium finance agreement," but the corpus does not resolve the point.

7. **No appellate construction in the loaded corpus of "a form of bonus for the agent agreeing to place finance agreements."** The phrase "a form of bonus" could be read narrowly (only discrete bonus payments) or broadly (any compensation structure that functions as an inducement to place additional agreements). The choice between readings materially affects the legality of tiered-spread programs.

---

## CLARITY CHECK (auditor flags)

1. **Q5b "one fact pattern that would FAIL" — answer gives multiple, not one.** The question asks for THE one fact pattern. The RULE section names a single category ("compensation paid that is not keyed to an actually-funded loan's financed premium") but then the NUANCES section expands to a list ("a sign-on payment, a quarterly bonus pool…, a guaranteed minimum payment…, a credit applied to 'future loans'"). A sharp reader comparing the two sections will see inconsistency on what the "one" failing pattern is. Corrected framing: state the single unifying fact pattern (compensation not anchored to a specific funded loan's actual financed premium) and present the examples explicitly as illustrations of that one pattern, not as separate failure modes.

2. **Q5c — internal contradiction between confident headline and conceded interpretive openness.** The RULE answer to Q5c states flatly that the tiered spread "carries the most §651.110(f)(3)(B) 'bonus for agreeing to place' exposure" and treats this as settled. But the NUANCES section concedes that "[a] literal reading targets compensation that is *paid as* a bonus (i.e., a discrete bonus payment)" and that under a literal reading a per-loan tiered markup might NOT be reached, and that "[t]he statute does not resolve this tension." Under the client's "cannot be wrong" standard, the Q5c headline overstates certainty. Corrected framing: the RULE-level answer should itself flag that the conclusion depends on a purposive reading and that a literal reading is textually available.

3. **Q6 — "better-supported reading" language exceeds what the corpus supports.** The NUANCES section concludes "[t]he better-supported reading is that clawback to the level of premium actually financed-and-retained is consistent with (f)(3)." But the answer also states the corpus is silent and contains no commissioner interpretation, no appellate decision, and no counsel guidance. Calling one reading "better-supported" without any cited support is an over-claim. Corrected framing: state both readings as textually available, identify which is more consistent with ordinary commission-accounting practice, and stop short of ranking them as "better-supported" by the corpus.

4. **Q6 — quoted phrase "based only on actual premiums financed *and retained*" risks quote drift.** The NUANCES section says the phrase "is naturally read to refer to premiums actually financed *and retained*." A quick reader may carry away "financed and retained" as statutory language. The statute says only "actual premiums financed." Corrected framing: make explicit that "and retained" is an interpretive gloss, not statutory text, and italicize or bracket it as such.

5. **DISTINCT OBLIGATIONS table, Row 1 and Row 2 "By When" column — invented deadline presented as compliance guidance.** Both rows state "At or before placement" as the deadline; Row 1 parenthetically concedes "statute does not specify; commercial-reasonable interpretation = at placement." Row 2 omits even that hedge and states "At or before placement" without qualification. GAP #5 confirms the statute does not specify timing. Under the client's standard, the table cell as written reads like a statutory deadline. Corrected framing: in both rows, the "By When" cell should read "Statute does not specify timing; conservative practice = at or before PFA execution" — and Row 2 must carry the same hedge as Row 1.

6. **DISTINCT OBLIGATIONS table introduction — arithmetic inconsistency.** The narrative immediately below the table states "These are FOUR SEPARATE compliance vectors (one for each subdivision of (f), plus the (a-1) baseline…)." But the table contains only three rows, and (f) has three subdivisions, not four. The "(a-1) baseline" is not an independent affirmative obligation — it is the default that snaps back if (f) fails. A reader counting obligations will be confused about whether there is a fourth duty being under-described. Corrected framing: "three separate (f) compliance vectors, with (a-1) as the snap-back default if any (f) condition fails."

7. **Row 3 "Owes What … To Whom = 'The structural integrity of the (f) exemption itself.'"** This is not an obligation owed to a party; it is a structural condition. Framing it as an "obligation … to" a concept blurs the fact that (f)(3) is a safe-harbor condition rather than a duty running to an identifiable obligee. A sharp reader may misread Row 3 as creating a private right of action or a discrete disclosure duty parallel to Rows 1–2. Corrected framing: identify (f)(3) as a structural safe-harbor condition (not a duty owed to a counterparty) whose failure forfeits the (f) exemption.

8. **"Retroactively" in the (a-1) snap-back reminder — over-claim.** The closing reminder states that if any (f) condition fails, "(a-1) reattaches in full, and the more restrictive profit-sharing prohibition applies *retroactively* to that transaction." The statute's text quoted in the answer does not establish retroactive application; it establishes that (f) "do[es] not apply" only when the conditions are met. Whether a failed (f) condition voids the exemption ab initio (retroactive) or only prospectively is not resolved by the quoted text. Corrected framing: drop "retroactively" or flag it expressly as an inference not compelled by the statutory text.

9. **Q5a — "ANY other provision of 651.110" scope not fully addressed.** The question asks whether (f)(3) OR ANY OTHER provision of 651.110 regulates who sets the spread. The answer addresses (f)(3) and references (a-1), but does not affirmatively confirm a sweep of the other subsections of §651.110 (e.g., (a), (b)–(e), (g) and beyond). A reader may assume the sweep was done. Corrected framing: state explicitly that no subsection of §651.110 — having reviewed (a) through the end of the section — regulates spread-setter identity or discretionary-vs-fixed character, OR narrow the answer to the subsections actually surveyed.



<div style="page-break-before: always;"></div>

# Q7 — Does §651.108 Reach Compensation Paid Out of the Finance Charge?

> _Provenance: category: `fees` · questions-table id: `6375aa90-6351-457d-a016-3ed543fa1bad` · model `claude-opus-4-7`._

## RULE

Texas Insurance Code §651.108 prohibits charges or fees "imposed" on the insured "in connection with a premium finance agreement" unless authorized by Chapter 651. The provision regulates what may be charged to the insured (the principal balance plus permitted finance charge, administrative add-ons, and default/cancellation-related charges) — it does not, by its terms, regulate how a licensed premium finance company distributes finance-charge revenue it has lawfully earned. Bridgeline's election to pay compensation to a wholesaler or retail agent out of its own finance-charge yield is not, on the face of §651.108, a "charge or fee" "imposed" in connection with the PFA. However, a separate provision — §651.110 — specifically regulates inducements, profit-sharing, and fee-sharing between premium finance companies and insurance agents, and that statute (not §651.108) is where the corpus does impose substantive restrictions on Bridgeline's downstream compensation arrangements.

## STATUTORY BASIS

**§651.108 — text and scope.** Texas Insurance Code §651.108 provides in full: "In connection with a premium finance agreement entered into under this chapter, an insurance charge or any other charge or fee may not be imposed unless the charge or fee is authorized by this chapter."

The operative verb is **"imposed."** The statute does not say "paid," "received," "distributed," or "shared." It speaks to what is laid upon the counterparty to the PFA — i.e., the insured.

**Chapter 651's charge architecture confirms the insured-facing scope.** The "charges" Chapter 651 authorizes and regulates are uniformly framed as charges the insured pays:

- §651.109(a): "An insurance premium finance company may not take or receive **from an insured** a greater rate or charge than is authorized by Chapter 342, Finance Code."
- §651.109(c): "The finance charge is computed on the balance of the premiums due after subtracting any down payment made by **the insured** in accordance with the premium finance agreement."
- §651.151(c)(9): the PFA must disclose "the total amount of the finance charge, which must describe each amount included and use the term 'finance charge'."
- §651.151(c)(10): the PFA must disclose "the balance payable by the insured."
- §651.159: a "default charge by the insured."
- §651.166(a): "Taking or receiving from an insured or the charging of an insured by an insurance premium finance company of a charge greater than authorized…"
- §651.166(c): the private cause of action runs to "[a] person who pays an unauthorized charge."

Every operative anti-overcharge mechanism in Chapter 651 is framed in terms of what is taken from or imposed on the insured.

**§651.110 — the provision that DOES govern downstream compensation.** Texas Insurance Code §651.110(a-1) prohibits an insurance premium finance company (and its affiliates, employees, agents, and representatives) and premium finance agreement servicers from:

> "(1) directly or indirectly pay, allow, give, or offer to pay, allow, or give in any manner to an insurance agent or an employee of an insurance agent any consideration, compensation, or inducement for soliciting, accepting an application for, delivering, or administering premium finance agreements;
> (2) pay, allow, or offer to pay or allow an insurance agent or an employee of an insurance agent to share the profits of any person, partnership, or other entity if any portion of the share of profits is determined, either in whole or in part, by the amount of premium dollars financed or premium finance agreements placed; or
> (3) pay, allow, or offer to pay or allow an insurance agent or an employee of an insurance agent to share any portion of fees, including late fees, that are related to the premium finance agreement."

§651.110(f) provides a **commercial-lines safe harbor**: subsections (a-1) and (e) "do not apply to a person, partnership, or other entity described by Subsection (a) and involved in transactions related to the financing of insurance premiums for commercial lines of insurance if, with respect to those transactions:
(1) the insurance agent discloses in writing the source of any compensation to be received by the agent as a result of the insured entering into a premium finance agreement;
(2) the agent provides in writing to the insured the amount of compensation, as a percentage of the premiums financed, if the amount of compensation received by the agent exceeds two percent of the premium amount financed; and
(3) the amount of compensation is based only on actual premiums financed and is not paid as: (A) an advance on future premium finance agreements; or (B) a form of bonus for the agent agreeing to place finance agreements with the premium finance company."

## DISTINCT OBLIGATIONS

The question conflates two analytically separate compliance regimes. They must be enumerated separately.

| # | Provision | Who is regulated | What is regulated | Scope |
|---|---|---|---|---|
| 1 | §651.108 | Premium finance company vis-à-vis insured | Charges/fees **imposed on the insured** in connection with the PFA | Caps what the insured can be required to pay; does NOT speak to lender's internal distribution of earned revenue |
| 2 | §651.109 | Premium finance company vis-à-vis insured | Rate the lender may **take or receive from an insured** | Maximum finance-charge rate ceiling (incorporates Ch. 342, Finance Code) |
| 3 | §651.110 | Premium finance company vis-à-vis insurance agent | Compensation, profit-sharing, and fee-sharing **paid by the PFC to the agent** | Regulates downstream distribution of revenue/profits to producing agents; this is where the embedded-spread question actually lives |

**These are distinct regulatory regimes. Compliance with §651.108 (insured-facing) does NOT discharge §651.110 (agent-facing), and vice versa.** The statute expressly addresses different sides of the transaction.

## NUANCES / EXCEPTIONS

**1. What §651.108 resolves vs. leaves open.**

The corpus resolves that §651.108 polices the **charge stack imposed on the insured**. The mandatory PFA disclosures in §651.151(c) — principal balance, down payment, finance charge, total balance payable by the insured — define the universe of what is "imposed" on the insured in connection with the PFA. If Bridgeline charges the insured a finance charge that is within the §651.109/Ch. 342 ceiling, and does not charge the insured any additional unauthorized fee, the amount that ends up on the insured's PFA is statutorily authorized.

The corpus does **not** contain language treating a lender's downstream payment of compensation out of earned finance-charge revenue as itself a "charge or fee imposed" on the insured. There is no provision saying that economic incidence (i.e., the lender's election to pay producer compensation out of its yield rather than as a separately invoiced item) converts that compensation into an unauthorized §651.108 charge.

**2. Why §651.110 — not §651.108 — is the operative restriction on producer compensation.**

The Legislature addressed lender-to-agent compensation in a dedicated provision (§651.110). That statute would be largely superfluous if §651.108 already prohibited any compensation paid by the PFC to an agent out of finance-charge revenue. The proper reading is: §651.108 governs what the insured is charged; §651.110 governs what the lender pays to producers from its own revenue. Counsel guidance is silent on this specific question, so this conclusion rests on the statutory architecture itself.

**3. The commercial-lines safe harbor under §651.110(f) is the operative compliance pathway for Bridgeline.**

Bridgeline finances exclusively commercial premiums (business profile). Section 651.110(f) creates a safe harbor specifically for commercial-lines transactions. Under that safe harbor, Bridgeline may pay compensation to the producing agent (and the analysis extends to wholesalers acting as agents) **if**:

- (a) the agent discloses in writing to the insured the **source** of compensation received as a result of the PFA;
- (b) if the compensation exceeds 2% of premium financed, the agent discloses to the insured **in writing** the compensation as a percentage of premiums financed; and
- (c) compensation is based only on actual premiums financed (not as an advance on future PFAs or as a bonus for placement).

The general prohibitions in §651.110(a-1) — including the bar on profit-sharing tied to premium volume and the bar on sharing PFA fees — do **not** apply to commercial transactions that satisfy this safe harbor.

**4. Wholesaler (QuoteWell) treatment — ambiguity.**

Section 651.110 regulates payments to "an insurance agent or an employee of an insurance agent." Chapter 651 does not define "insurance agent" except by reference (§651.001(2-a)) to a person licensed under Subchapter E, Chapter 981 or Chapter 4051, 4052, 4053, 4054, 4055, 4056, or 4153. A surplus lines wholesaler is typically licensed under Chapter 981, Subchapter E (surplus lines agent license) and/or Chapter 4053 (managing general agent). On the face of §651.001(2-a), a Chapter 981 or Chapter 4053 licensee falls within "insurance agent" for §651.110 purposes. **Therefore, payments to QuoteWell as a wholesaler are within §651.110's scope and must satisfy the commercial-lines safe harbor in §651.110(f) just as payments to a retail agent must.**

**5. Disclosure burden falls on the agent, not Bridgeline — but Bridgeline bears the consequence of noncompliance.**

The §651.110(f) safe harbor disclosures are framed as the agent's obligations ("the insurance agent discloses…"; "the agent provides in writing to the insured…"). However, the consequence of the agent's failure to make those disclosures is that the safe harbor does not apply, which would expose the **lender's** payment to the §651.110(a-1) prohibitions. As a practical matter, Bridgeline should obtain documentation that the producing agent and wholesaler have made the required §651.110(f) disclosures to the insured. The statute does not specify how the lender confirms this.

**6. Statutory silence on "embedded spread" terminology.**

Chapter 651 does not use the term "embedded spread" or expressly address structures in which producer compensation is funded out of the finance-charge yield rather than from a separately invoiced fee. The compliance analysis proceeds entirely by analogy from the statute's structural distinction between insured-facing charges (§§651.108, 651.109, 651.151) and producer-facing compensation (§651.110). The corpus is silent on whether economic substance (i.e., the insured ultimately bears the cost through a higher finance charge) ever collapses the §651.108/§651.110 distinction.

**7. Limit on the rate ceiling.**

Even if the §651.108 question is correctly answered on the insured-facing side, the finance charge from which Bridgeline pays producer compensation must remain within the §651.109/Chapter 342 ceiling. If Bridgeline raised the finance charge specifically to fund producer compensation and that resulted in a rate exceeding the ceiling, §651.109 (not §651.108) is the binding constraint — and §651.166 supplies the private cause of action and forfeiture remedy for overcharge.

## GAPS

**1. No statutory definition of "imposed."** Chapter 651 does not define what it means for a charge or fee to be "imposed" in connection with a PFA. The conclusion that "imposed" reaches only insured-facing charges is the most natural reading given the surrounding sections, but the statute does not foreclose an aggressive interpretation that economic incidence on the insured is enough to trigger §651.108. The corpus is silent on which view controls.

**2. No express coordination clause between §651.108 and §651.110.** The statute does not say "compensation governed by §651.110 is not a 'charge or fee' for purposes of §651.108." The two-track reading is structurally compelled but not textually stated.

**3. No counsel guidance addressing this question.** The outside counsel memorandum (Pipkin, 2026-01-13) addresses refund methods, post-default interest, POA adequacy, perfection of carrier-side rights, 28 TAC §25.63 mechanics, and other operational issues. It does **not** address §651.108's scope, §651.110's application to wholesaler/retail-agent compensation funded from finance-charge yield, or the §651.110(f) commercial-lines safe harbor. The compliance answer here therefore relies on the statutory text alone and is not buttressed by an authoritative interpretive memo.

**4. No regulatory rule on point.** 28 TAC Chapter 25 (the operational rules for Texas premium finance companies in the corpus) addresses recordkeeping, cancellation, notices of premium finance agreements, unearned-premium return mechanics, and advertising. It does not address the embedded-spread question or interpret §651.108 as reaching downstream compensation.

**5. No express treatment of wholesaler payments distinct from retail agent payments.** §651.110 speaks of "an insurance agent." Whether a managing general agent or surplus lines wholesaler is on identical footing with a retail producing agent for safe-harbor disclosure purposes is structurally implied by the §651.001(2-a) definition but not explicitly confirmed in the statute. The corpus is silent on operational mechanics — e.g., whether the wholesaler's disclosure to the retail agent (which in turn discloses to the insured) satisfies §651.110(f), or whether each tier of compensation requires separate disclosure to the insured.

**6. No corpus treatment of whether a single insured-facing disclosure encompassing both wholesaler and retail compensation satisfies §651.110(f) for both recipients.** The statute requires "the insurance agent" to make disclosures; it does not address multi-tier compensation structures.

**Recommendation for outside counsel review:** Given the absence of counsel guidance directly addressing the §651.108 / §651.110 boundary and the wholesaler-tier disclosure question, Bridgeline should seek a written counsel opinion confirming (i) that finance-charge-funded compensation to QuoteWell and retail agents is governed by §651.110, not §651.108; (ii) the operational form of §651.110(f) disclosures sufficient to preserve the commercial-lines safe harbor across both tiers; and (iii) that the lender bears no independent §651.110(f) disclosure obligation beyond confirming agent compliance.

---

## CLARITY CHECK (auditor flags)

1. **Quote drift in §651.108 text.** The draft quotes §651.108 as: *"In connection with a premium finance agreement entered into under this chapter, an insurance charge or any other charge or fee may not be imposed unless the charge or fee is authorized by this chapter."* The question stem quotes the same provision without the word "imposed" appearing in that form — the question's quote reads *"an insurance charge or any other charge or fee may not be imposed"* as well, so the quoted text is internally consistent with the question. However, the entire analytical weight of the answer rests on the verb "imposed" being the operative term. If the actual statutory text uses a different verb (e.g., "charged," "contracted for," "received") or includes additional qualifiers, the rule-construction argument collapses. Confirm the quote against the official text before relying on the "imposed = insured-facing only" reading.

2. **Quote drift / paraphrase risk in §651.109(a).** The draft quotes §651.109(a) as referring to "Chapter 342, Finance Code." Verify — §651.109's cross-reference to the Finance Code rate ceiling has a specific chapter/subchapter designation, and a wrong chapter number would propagate into the §651.166 overcharge analysis.

3. **Over-claim by omission: §651.110(a-1) quoted but §651.110(a) and (e) referenced without text.** The safe harbor in §651.110(f) is described as exempting transactions from "(a-1) and (e)," but subsection (e) is never quoted or summarized. A reader applying the safe harbor would not know what (e) prohibits and thus cannot confirm that the safe harbor actually covers Bridgeline's full exposure. Either summarize (e) or state expressly that (e)'s scope was not analyzed.

4. **Ambiguity hidden in confident phrasing — wholesaler as "insurance agent."** The NUANCES §4 states: *"Therefore, payments to QuoteWell as a wholesaler are within §651.110's scope and must satisfy the commercial-lines safe harbor in §651.110(f) just as payments to a retail agent must."* This is stated as a conclusion. But GAPS §5 concedes: *"Whether a managing general agent or surplus lines wholesaler is on identical footing with a retail producing agent for safe-harbor disclosure purposes is structurally implied by the §651.001(2-a) definition but not explicitly confirmed in the statute."* These two passages contradict each other in tone. The NUANCES section should be softened to match the GAPS concession (e.g., "likely within scope, but the statute does not expressly confirm wholesaler treatment").

5. **Internal contradiction on Bridgeline's disclosure obligation.** NUANCES §5 states the §651.110(f) disclosures are "the agent's obligations" and that "Bridgeline should obtain documentation" — i.e., practical/prudential only. But the Recommendation asks counsel to confirm "that the lender bears no independent §651.110(f) disclosure obligation beyond confirming agent compliance." The draft simultaneously asserts the lender has no direct disclosure duty and flags it as an open question requiring counsel sign-off. Pick one framing: either the statute is clear that the obligation runs to the agent (in which case the recommendation should be framed as confirming a known position), or the allocation is unsettled (in which case NUANCES §5 should not assert that the burden "falls on the agent, not Bridgeline").

6. **Over-claim by omission: §651.110(f)(1) "source of compensation" disclosure trigger.** The draft summarizes (f)(1) as requiring disclosure of "the **source** of any compensation." It does not address whether this disclosure obligation is triggered at any compensation level (i.e., even below 2%) — the 2% threshold in (f)(2) governs only the percentage-amount disclosure. A quick reader could conflate the two and assume no disclosure is required below 2%. Clarify that (f)(1) source disclosure is required regardless of amount; only (f)(2) percentage-amount disclosure is gated by the 2% threshold.

7. **False-alternative risk — §651.108 / §651.109 boundary in NUANCES §7.** The passage states: *"If Bridgeline raised the finance charge specifically to fund producer compensation and that resulted in a rate exceeding the ceiling, §651.109 (not §651.108) is the binding constraint."* The parenthetical "(not §651.108)" presents these as mutually exclusive, but §651.108's prohibition on unauthorized "charges or fees" arguably overlaps with §651.109's rate ceiling for an above-ceiling finance charge (the excess could be characterized as an unauthorized charge under §651.108 AND a ceiling violation under §651.109). The "not §651.108" parenthetical understates Bridgeline's exposure. Reframe as "§651.109 supplies the rate ceiling and §651.166 the remedy; §651.108 may also be implicated to the extent the excess is treated as an unauthorized charge."

8. **Table row 1 — substitute-language risk.** The table cell for §651.108 reads: *"Caps what the insured can be required to pay; does NOT speak to lender's internal distribution of earned revenue."* The "does NOT speak to" formulation is stated as settled, but GAPS §1 concedes the statute "does not foreclose an aggressive interpretation that economic incidence on the insured is enough to trigger §651.108." The table should not state the negative as categorical when the narrative concedes the point is textually open. Suggest: "Best read as capping insured-facing charges only; aggressive economic-incidence reading not foreclosed by text."

9. **Omission: relationship between §651.110(f)(3) and yield-funded compensation.** Section (f)(3) requires that compensation be "based only on actual premiums financed and is not paid as . . . a bonus for the agent agreeing to place finance agreements with the premium finance company." If Bridgeline's embedded-spread compensation varies based on the finance-charge yield (rather than strictly on premium amount financed), there is a real question whether (f)(3) is satisfied. The draft does not analyze whether yield-based compensation (as opposed to premium-volume-based compensation) fits within "based only on actual premiums financed." This is the core operational question for the embedded-spread structure and is unaddressed.



<div style="page-break-before: always;"></div>

# Q8 + Q9 — Form/Timing/Placement of (f) Disclosures; PFA Form Re-Approval

> _Provenance: category: `disclosures` · questions-table id: `d576015a-be5a-4585-9ce3-f3e2536e0e42` · model `claude-opus-4-7`._

# RULE

**Q8 — Form, Timing, and Placement of §651.110(f) Disclosures.** Section 651.110(f) requires two written disclosures from the insurance agent to the commercial-lines insured when relying on the carve-out: (1) the source of any compensation the agent will receive as a result of the insured entering into the PFA, and (2) if the agent's compensation exceeds 2% of the premium amount financed, the amount of compensation expressed as a percentage of the premiums financed. The statute requires both disclosures to be "in writing" but **does not prescribe** the document in which they must appear, the timing relative to PFA execution, any "magic language," or any prescribed format. The statute is silent on whether the disclosures must appear in the PFA itself or may be made in a separate writing.

**Q9 — Form Re-Approval Consequences.** Section 651.151(a) requires a premium finance agreement to be "in writing on a form approved by the commissioner." The loaded corpus does not expressly address whether adding §651.110(f) compensation disclosures to (or referencing them within) a previously approved PFA form triggers a re-approval obligation. The statute is silent on this specific question.

# STATUTORY BASIS

**Section 651.110(f)** (verbatim, in relevant part):

> "Subsections (a-1) and (e) do not apply to a person, partnership, or other entity described by Subsection (a) and involved in transactions related to the financing of insurance premiums for commercial lines of insurance if, with respect to those transactions:
> (1) the insurance agent discloses in writing the source of any compensation to be received by the agent as a result of the insured entering into a premium finance agreement;
> (2) the agent provides in writing to the insured the amount of compensation, as a percentage of the premiums financed, if the amount of compensation received by the agent exceeds two percent of the premium amount financed; and
> (3) the amount of compensation is based only on actual premiums financed and is not paid as:
>   (A) an advance on future premium finance agreements; or
>   (B) a form of bonus for the agent agreeing to place finance agreements with the premium finance company."

Section 651.110(f) does not specify: (a) the document in which the writing must appear; (b) when the writing must be delivered relative to PFA execution; (c) any prescribed wording; (d) any font, size, or conspicuousness requirement; or (e) whether the writing must be signed or acknowledged by the insured.

**Section 651.151(a)** (verbatim): "A premium finance agreement must be in writing on a form approved by the commissioner."

**Section 651.151(c)** enumerates ten required contents of the PFA (parties, policy descriptions, premium amounts, down payment, principal balance, finance charge, balance payable). Compensation source/percentage to the agent is **not** among the enumerated items.

**Section 651.152** enumerates additional required PFA contents (APR, installments, default-charge method, prepayment refund method). Agent compensation disclosure is **not** among them.

**Section 651.153** prescribes the form of the §651.151/§651.152 disclosures (clear, conspicuous, meaningful sequence; "finance charge" and "APR" more conspicuous; 10-point type or equivalent). By its terms, §651.153 governs only the disclosures required by §§651.151 and 651.152 — it does not by its terms reach §651.110(f).

**Section 651.155** (responsibilities of insurance agent): "An insurance agent shall: (1) prepare a premium finance agreement; and (2) deliver to the insured each disclosure statement required by law." This contemplates that "disclosure statement[s]" may exist as separate documents from the PFA itself.

# DISTINCT OBLIGATIONS

The question implicates the following distinct obligations. **These are separate obligations; satisfying one does NOT discharge the others unless the statute expressly so provides.**

| # | Who Owes | What | To Whom | By When | Authority | Notes on Independence |
|---|----------|------|---------|---------|-----------|----------------------|
| 1 | Insurance agent | Written disclosure of **source of compensation** receivable as a result of the insured entering the PFA | Commercial-lines insured | Statute is silent on timing | Tex. Ins. Code §651.110(f)(1) | Independent statutory condition for the carve-out from §651.110(a-1) and (e). |
| 2 | Insurance agent | Written disclosure of **compensation as a percentage of premiums financed**, IF compensation exceeds 2% of the premium amount financed | Commercial-lines insured | Statute is silent on timing | Tex. Ins. Code §651.110(f)(2) | Independent of obligation #1. Conditional on the 2% threshold; the source disclosure (#1) is unconditional. |
| 3 | Insurance agent / premium finance company | Compensation must be based only on actual premiums financed (no advances on future PFAs; no bonus for placement) | (Substantive structural requirement) | At all times the carve-out is relied on | Tex. Ins. Code §651.110(f)(3) | Independent substantive condition; not a disclosure obligation. Even perfect disclosure does NOT cure a §651.110(f)(3) structural violation. |
| 4 | Insurance premium finance company (Bridgeline) | Use a PFA "on a form approved by the commissioner" | Commissioner / TDI | Before use | Tex. Ins. Code §651.151(a) | Independent of §651.110(f). The §651.110(f) disclosures are obligations of the **agent**, not Bridgeline; whether they appear in the PFA form Bridgeline files is a separate question (see GAPS). |
| 5 | Insurance agent | Deliver each disclosure statement required by law to the insured | Insured | At/before PFA delivery (implied by §651.155) | Tex. Ins. Code §651.155 | Treats "disclosure statement[s]" as a category potentially distinct from the PFA itself, supporting (but not requiring) separate-writing delivery. |

**Critical distinction.** Obligation #1 (source disclosure) is unconditional; obligation #2 (percentage disclosure) is triggered only if the >2% threshold is met. A compliant program must handle both. Disclosing only source while compensation exceeds 2% fails §651.110(f)(2); disclosing only percentage without source fails §651.110(f)(1).

**Critical distinction on whose obligation this is.** §651.110(f)(1) and (2) impose duties on the "insurance agent," not on the premium finance company. Bridgeline as the licensed premium finance company is not the statutorily designated discloser, though as a practical matter Bridgeline has a strong commercial interest in ensuring the agent complies because non-compliance defeats the carve-out and exposes the entire compensation arrangement to §651.110(a-1)'s anti-inducement prohibitions.

# NUANCES / EXCEPTIONS

1. **Statutory silence on placement.** §651.110(f) requires the disclosures to be "in writing" but does not specify whether they must appear in the PFA, in a separate writing, in the application, in a cover letter, or elsewhere. Either approach — embedding the disclosures in the PFA or delivering them in a separate writing — appears facially compliant with the literal text of §651.110(f). The statute is silent.

2. **Statutory silence on timing.** §651.110(f) does not specify whether the disclosures must be made before the insured signs the PFA, contemporaneously with PFA execution, or after. Practical compliance logic — and the language "as a result of the insured entering into a premium finance agreement" — strongly suggests the disclosures should be made before or at PFA execution so the insured has the information when making the financing decision, but the statute does not say so expressly. §651.155(2)'s duty to "deliver to the insured each disclosure statement required by law" implies delivery contemporaneous with PFA delivery, but this provision does not itself fix §651.110(f) timing.

3. **Statutory silence on magic language and format.** Unlike §651.151(b) (which prescribes the verbatim "This insurance contract is with an insurer not licensed…" surplus lines legend — wait, that is from Chapter 981, not 651; the §651.151(b) reference here is to PFA form, not magic language) — the loaded corpus contains **no prescribed wording, no required font size, no required conspicuousness standard, and no signature/acknowledgment requirement** for the §651.110(f) disclosures. §651.153's conspicuousness and 10-point-type rules apply by their terms only to §§651.151 and 651.152 disclosures, not to §651.110(f).

4. **Interaction with §651.153 if disclosures are placed in the PFA.** If Bridgeline (via the agent) chooses to embed the §651.110(f) disclosures within the PFA document itself, §651.153 does not by its terms govern them, but as a practical matter mixing differently-formatted disclosures within a single document creates clarity risk. The statute does not require §651.153 formatting for §651.110(f) disclosures, but nothing prohibits applying that formatting voluntarily.

5. **Form re-approval — statutory silence.** §651.151(a) requires the PFA to be "on a form approved by the commissioner" but the loaded corpus does not address:
   - Whether amendments to a previously approved form trigger re-approval;
   - What constitutes a "material" change requiring re-filing;
   - Whether adding optional disclosures (such as §651.110(f) language) constitutes an amendment requiring re-approval;
   - Whether the form-approval requirement is triggered each time the form is materially modified or only on initial use.

   28 TAC §25.31(a) (in the loaded corpus) provides: "The Department shall review and approve, prior to use, all insurance premium finance business forms submitted as part of the initial application for license. Thereafter, each licensee shall insure that any business form used complies with the requirements of the Insurance Code, Chapter 24, and this chapter." The regulatory text suggests initial-application review by TDI, with ongoing licensee responsibility for compliance — but does not expressly require TDI re-approval for subsequent form amendments. There is interpretive tension between §651.151(a)'s "form approved by the commissioner" language and 28 TAC §25.31(a)'s "thereafter, each licensee shall insure that any business form used complies" language. The corpus does not resolve this tension.

6. **Inapplicability of consumer-lines provisions.** Because Bridgeline finances only commercial premiums, §651.110(f) is the operative carve-out track. The personal-lines anti-inducement regime of §651.110(a-1) is the general rule that §651.110(f) carves Bridgeline out of, conditional on satisfying (f)(1)–(3). The §651.151(b) PFA legend and §651.153 formatting rules still apply to the PFA itself (those are not consumer-specific) — what is consumer-specific is §651.151(b)'s personal/family/household reference within the PFA context, which is not at issue here.

7. **Counsel guidance.** The loaded outside-counsel memo (Pipkin, 2026-01-13) does not address §651.110(f) disclosure form, timing, placement, or form re-approval. No counsel resolution is available on these questions, so the statutory silence stands unresolved by counsel.

# GAPS

The loaded statutory corpus does NOT address the following points relevant to the question:

1. **Document placement.** Whether the §651.110(f) disclosures must appear in the PFA itself or may be made in a separate writing is not specified.

2. **Timing.** Whether the disclosures must be delivered before, at, or after PFA execution is not specified, though §651.155(2) supports contemporaneous delivery.

3. **Prescribed wording.** No "magic language" is prescribed; the agent appears free to use any wording that accurately discloses the source and (if applicable) the percentage.

4. **Format requirements.** No font size, conspicuousness standard, signature requirement, separate-acknowledgment requirement, or boldface/capitalization requirement applies to §651.110(f) disclosures under the loaded corpus.

5. **Form re-approval consequence.** Whether adding or referencing §651.110(f) disclosures in a previously commissioner-approved PFA form triggers re-approval under §651.151(a) is not addressed. 28 TAC §25.31(a) requires initial review of business forms submitted with the license application and imposes an ongoing licensee duty to ensure form compliance, but does not expressly require re-submission for subsequent amendments. **Note on potentially relevant unloaded authority:** TDI bulletins, commissioner orders, or §651.151-implementing regulations may exist that address form-amendment re-submission procedures; if so, they are not in the loaded corpus, and Bridgeline should not rely on the absence of an answer here as evidence that no obligation exists. Recommend confirming with TDI directly whether material PFA amendments require re-submission.

6. **Recordkeeping of §651.110(f) disclosures.** The corpus does not specify whether the agent (or Bridgeline) must retain copies of the §651.110(f) disclosures, though general PFA recordkeeping under 28 TAC §25.84 and §25.85 (four-year retention of premium finance agreements and related documents) would likely capture them if they are embedded in or attached to the PFA.

7. **Allocation between agent and finance company.** The corpus does not address whether Bridgeline can shift the §651.110(f) disclosure duty to the agent by contract, or whether Bridgeline retains residual responsibility (or exposure) if the agent fails to make the required disclosures. Because the carve-out itself is conditional on the disclosures being made, a failure by the agent likely defeats the carve-out and exposes the underlying compensation arrangement to §651.110(a-1), regardless of any contractual indemnity between Bridgeline and the agent. This is a practical risk-allocation gap that the statute does not directly address.

8. **Counsel guidance is silent.** As noted, the loaded outside-counsel memo does not interpret §651.110(f) on these points.

---

## CLARITY CHECK (auditor flags)

1. **Quote drift / fabricated regulatory citation in §651.151(a) and 28 TAC §25.31(a) treatment.** The draft quotes 28 TAC §25.31(a) as: *"The Department shall review and approve, prior to use, all insurance premium finance business forms submitted as part of the initial application for license. Thereafter, each licensee shall insure that any business form used complies with the requirements of the Insurance Code, Chapter 24, and this chapter."* The reference to "Chapter 24" is facially suspect — the premium finance statute is Chapter 651 of the Insurance Code (the draft cites it as such throughout), and Chapter 24 (if it exists) is not the premium finance chapter. Either the quote is drifting or the chapter cross-reference is wrong. Corrected framing: verify the regulation text and chapter number against the loaded corpus before relying; if the chapter reference is a transcription artifact, correct it; if the quote cannot be verified, present the substance without quotation marks.

2. **Quote drift / self-corrected aside left in the answer at NUANCES ¶3.** The passage *"Unlike §651.151(b) (which prescribes the verbatim 'This insurance contract is with an insurer not licensed…' surplus lines legend — wait, that is from Chapter 981, not 651; the §651.151(b) reference here is to PFA form, not magic language)"* contains a visible mid-draft self-correction ("— wait, that is from Chapter 981, not 651"). This is unprofessional in a compliance deliverable and signals the writer was unsure what §651.151(b) actually says. Corrected framing: delete the aside and either (a) accurately state what §651.151(b) provides from the loaded corpus, or (b) omit the comparison.

3. **Internal contradiction between NUANCES ¶6 and the question's premise re §651.151(b).** NUANCES ¶6 states: *"The §651.151(b) PFA legend and §651.153 formatting rules still apply to the PFA itself (those are not consumer-specific)."* But ¶3 just disclaimed knowledge of what §651.151(b) prescribes (the "wait, that is from Chapter 981" aside). The answer cannot simultaneously not-know what §651.151(b) says and assert that its "legend… still appl[ies]." Corrected framing: either accurately describe §651.151(b) from the loaded corpus or remove the assertion that its "legend" applies.

4. **Over-claim by omission re §651.151(c) enumerated contents.** The draft states §651.151(c) *"enumerates ten required contents of the PFA (parties, policy descriptions, premium amounts, down payment, principal balance, finance charge, balance payable)."* The parenthetical lists seven items, not ten. Either the count is wrong or three items are silently dropped. A reader designing a PFA from this answer could miss required contents. Corrected framing: list all ten or do not assert the count.

5. **Ambiguity hidden in confident phrasing — "facially compliant" conclusion at NUANCES ¶1.** *"Either approach — embedding the disclosures in the PFA or delivering them in a separate writing — appears facially compliant with the literal text of §651.110(f)."* Given the client's "anything surfaced cannot be wrong" standing instruction and the acknowledged statutory silence, the "facially compliant" framing over-claims. The honest framing is that the statute does not prohibit either approach, but TDI interpretive guidance (not in the loaded corpus) could constrain the choice. Corrected framing: state that the loaded corpus does not prohibit either placement and flag that TDI guidance outside the corpus could narrow the options.

6. **False-alternative / scope creep at NUANCES ¶6.** The paragraph imports §651.151(b) and §651.153 formatting rules into the analysis ("still apply to the PFA itself") without establishing they are in the loaded corpus as described or that their scope reaches the question asked. If §651.151(b) is in fact a different provision than the draft assumes (see flag 2), the entire ¶6 reassurance is unsupported. Corrected framing: ground each cited subsection in the loaded corpus text before asserting its application.

7. **Conflation risk in DISTINCT OBLIGATIONS row 4 ("To Whom: Commissioner / TDI").** Row 4 lists Bridgeline's §651.151(a) form-approval obligation as running "To Whom: Commissioner / TDI." The Commissioner and TDI are not interchangeable parties for filing purposes — the Commissioner is the approving official; TDI is the agency. A reader could read the slash as "either is sufficient." Corrected framing: state that approval is by the Commissioner (with filings administered through TDI), not that the obligation runs to "Commissioner or TDI" as alternatives.

8. **Recordkeeping citation unverified (GAPS ¶6).** The draft cites *"general PFA recordkeeping under 28 TAC §25.84 and §25.85 (four-year retention…)"* without quoted text and without confirming these sections are in the loaded corpus. Given the questionable §25.31(a) quote (flag 1), the §25.84/§25.85 references should also be verified before the client relies on a four-year retention figure. Corrected framing: quote or cite-check; if not in the loaded corpus, say so.

9. **Over-claim by omission re Q9 form-filing consequences.** Q9 expressly asks about "form-filing consequences in the loaded corpus (e.g., under 651.151 or related TDI filing provisions)." The draft addresses re-approval but does not separately address whether mere *referencing* of §651.110(f) disclosures in collateral materials (vs. embedding them in the PFA form itself) has any filing consequence — a distinction the question explicitly draws ("ADDING or REFERENCING"). The answer collapses "adding" and "referencing" into a single silence finding. Corrected framing: address the two scenarios separately, even if the conclusion for both is statutory silence.



<div style="page-break-before: always;"></div>

# Q10 — Combined-Rate Ceiling: Aggregate vs. Per-Spread Testing

> _Provenance: category: `rates` · questions-table id: `fdccecad-2db3-48c2-821f-6a566a3bf9d2` · model `claude-opus-4-7`._

# RULE

The operative maximum finance-charge rate Bridgeline may take or receive from an insured on a commercial premium finance agreement is the **computed, T-bill-indexed annualized ceiling** under Tex. Fin. Code Subchapter A, Chapter 303, **bounded by an 18% per annum floor and, for commercial transactions, a 28% per annum cap**. The 28% figure is NOT the rate in force; it is the upper bound the computed ceiling cannot exceed for commercial transactions. The 18% figure is the floor below which the ceiling cannot fall. The actual operative ceiling at any given time is the rate published by the Consumer Credit Commissioner in the Texas Register under Tex. Fin. Code §303.011.

# STATUTORY BASIS

**Insurance Code routing to Chapter 342:**
- Tex. Ins. Code §651.109(a): "An insurance premium finance company may not take or receive from an insured a greater rate or charge than is authorized by Chapter 342, Finance Code."

**Chapter 342 routing to Chapter 303:**
- Tex. Fin. Code §342.201(d): "A loan contract under this chapter that is not secured by real property may provide for a rate or amount of interest computed using the true daily earnings method or the scheduled installment earnings method that does not exceed **the alternative interest rate as computed under Subchapter A, Chapter 303**."

**Chapter 303 floor/cap structure:**
- Tex. Fin. Code §303.009(a): "If the rate computed for the weekly, monthly, quarterly, or annualized ceiling is **less than 18 percent a year, the ceiling is 18 percent a year**."
- Tex. Fin. Code §303.009(b): "Except as provided by Subsection (c), if the rate computed for the weekly, monthly, quarterly, or annualized ceiling is more than 24 percent a year, the ceiling is 24 percent a year."
- Tex. Fin. Code §303.009(c): "For a contract made, extended, or renewed under which credit is extended for a business, commercial, investment, or similar purpose, **the limitation on the ceilings determined by those computations is 28 percent a year**."
- Tex. Fin. Code §303.009(f): "In this chapter, 'weekly ceiling,' 'monthly ceiling,' 'quarterly ceiling,' or 'annualized ceiling' refers to that ceiling **as determined after the application of this section**."

**Publication of the in-force ceiling:**
- Tex. Fin. Code §303.011(a): "The consumer credit commissioner shall send the rate ceilings computed under this subchapter to the secretary of state for publication in the Texas Register."

**Counsel reference to 18% maximum:**
- Per outside counsel memo, 2026-01-13, Pipkin (Issue 3): "You are permitted to collect interest at the lawful rate specified in the policy [PFA] (subject to the **18% maximum allowed by law**) or if no rate is specified then the rate is the 6% default rate."

# DISTINCT OBLIGATIONS / DISTINCT NUMERICAL ROLES

The question asks about three numbers playing three different roles. They are NOT coequal alternatives; they are floor, cap, and in-force rate.

| Number | Statutory Role | Source | What It Means Operationally |
|---|---|---|---|
| **18% per year** | **FLOOR** on the ceiling | §303.009(a) | If the T-bill-indexed computation produces a number below 18%, the ceiling is deemed to BE 18%. The operative ceiling cannot drop below 18%. |
| **Computed T-bill-indexed ceiling** | **The actual in-force ceiling** when between 18% and 28% | §§303.003, 303.005, 303.008, 303.011 | This is the published rate. It floats with 26-week T-bill auction averages. |
| **28% per year** | **CAP** on the ceiling for commercial credit | §303.009(c) | The computed ceiling cannot exceed 28% for business/commercial credit. It is a ceiling-on-the-ceiling, not the rate Bridgeline charges. |

**These are three distinct concepts; they do NOT substitute for one another.** Stating "the rate is 28%" misstates the law because 28% is the maximum the ceiling can reach, not the operative ceiling itself. Stating "the rate is 18%" is correct ONLY when the T-bill computation actually falls below 18% (or as the practical minimum reference rate counsel relies on). Stating "the rate is the computed annualized ceiling" is the operative truth, with 18% and 28% as the boundary conditions.

# NUANCES / EXCEPTIONS

**(1) Direct answer to the question:** The operative ceiling is the **computed, T-bill-indexed annualized (or weekly/monthly/quarterly) ceiling, bounded by an 18% floor and a 28% commercial cap** — NOT a flat 28%. The chain of authority is §651.109(a) → §342.201(d) → Subchapter A, Chapter 303 → §303.009 as applied to the computed rate under §§303.003–303.008.

**(2) Role of 28% under §303.009(c):** Section 303.009(c) is captioned within "Maximum and minimum weekly, monthly, quarterly, or annualized ceiling." It operates as a **limitation on the ceilings determined by those computations** — i.e., it caps how high the computed ceiling can go for commercial credit. It is not a free-standing authorization to charge 28%. Per §303.009(f), the operative "ceiling" referenced elsewhere in Chapter 303 "refers to that ceiling as determined after the application of this section" — meaning after applying the 18% floor and the 24%/28% cap to the underlying T-bill computation.

**(3) Role of 18% under §303.009(a):** When the underlying T-bill-indexed computation produces a rate below 18%, §303.009(a) raises it to 18%. In low-interest-rate environments this floor is the effective binding constraint, and the operative ceiling is 18%.

**(4) The published rate controls in real time:** Under §303.011, the actual numerical ceiling in force at any moment is the rate published by the Consumer Credit Commissioner in the Texas Register. The corpus does not contain the current published figure; that is information external to the loaded statutory text. A court may take judicial notice of the published rate under §303.012.

**(5) Counsel's "18% maximum" reference:** Outside counsel memo (Pipkin, 2026-01-13, Issue 3) refers to "the 18% maximum allowed by law" in the context of post-default/post-cancellation interest accrual under 28 TAC §25.54 and Tex. Fin. Code §302.002. Counsel's "18%" reference appears to track the §303.009(a) floor as a conservative reference point, not to assert that 18% is a static cap. In current low-rate conditions the §303.009(a) floor commonly IS the operative ceiling, which would explain counsel's phrasing. The corpus does not resolve whether counsel was (a) treating 18% as the practical operative maximum because the computed ceiling currently floors there, or (b) referring to a different statutory anchor. Treat counsel's "18% maximum" as consistent with the §303.009(a) floor operating as the binding constraint when the T-bill-indexed computation is low.

**(6) Method-specific application:** §342.201(d) authorizes interest computed using the **true daily earnings method or scheduled installment earnings method**. Per Issue 2 of the Pipkin memo, Bridgeline uses §342.351 (sum of the periodic balances / Rule of 78) for refund calculations, which is consistent with a regular-installment PFA structure. The rate ceiling under Chapter 303 applies regardless of computation method.

**(7) Acquisition charge separate:** Under Issue 1 of the Pipkin memo, Ch. 342's other provisions apply to commercial PFAs via §651.109 incorporation. Note that §342.201(f) administrative fees and any other authorized charges under Ch. 342 are separate from the interest-rate ceiling analysis; they are not "interest" for §303.009 ceiling purposes.

**(8) What the corpus resolves vs. leaves open:**
- **Resolved by the corpus:** The chain of authority (§651.109 → §342.201(d) → Ch. 303 Subchapter A); the existence of an 18% floor and a 28% commercial cap; the rule that the operative ceiling is the computed, published rate within those bounds.
- **Not resolved by the corpus:** The current numerical value of the published annualized/quarterly/weekly ceiling at any given moment (that is a Texas Register lookup under §303.011). The corpus is silent on the specific published rate as of any particular date.

**(9) Bridgeline-specific scoping:** All Bridgeline transactions are commercial-purpose. Therefore §303.009(c)'s 28% commercial cap applies, NOT the §303.009(b) 24% consumer cap. The §303.009(a) 18% floor applies to both consumer and commercial because subsection (a) is not limited by purpose.

# GAPS

- **Current published rate:** The corpus does not contain the current numerical value of the annualized, quarterly, weekly, or monthly ceiling published under §303.011. Bridgeline must consult the Texas Register or the OCCC website to determine the in-force ceiling at any moment.
- **Counsel's "18% maximum" basis:** The corpus contains counsel's reference to "18% maximum allowed by law" but does not explain whether counsel was (a) referring to §303.009(a) operating as the floor that is currently binding, (b) referring to a different industry convention, or (c) referring to a contractual cap typically used in Bridgeline's PFAs. Bridgeline should request clarification from counsel if precision is needed for a specific transaction.
- **PFA rate-disclosure mechanics:** Section 303.015(c) requires a specific 24% conspicuous-disclosure notice in variable-rate consumer credit agreements; that requirement is for personal/family/household use and does NOT apply to Bridgeline's commercial transactions. The corpus does not impose an analogous commercial-credit conspicuous-notice requirement tied to the 28% cap.
- **Interaction with §303.013 (renewals/extensions):** For PFA amendments financing additional premium or extending term, the operative ceiling is the ceiling in effect when the renewal/extension contract is made, not when the original PFA was entered. The corpus is clear on this, but Bridgeline should track effective dates carefully.

---

## CLARITY CHECK (auditor flags)

1. **Quote drift / fabricated quotation in §342.201(d).** The draft presents §342.201(d) in quotation marks as: *"A loan contract under this chapter that is not secured by real property may provide for a rate or amount of interest computed using the true daily earnings method or the scheduled installment earnings method that does not exceed the alternative interest rate as computed under Subchapter A, Chapter 303."* The question itself paraphrases §342.201(d) more narrowly ("routes a non-real-property loan to 'the alternative interest rate as computed under Subchapter A, Chapter 303'"). The draft's longer quoted formulation may not match the statute verbatim and should not be presented as a direct quote unless verified. Corrected framing: paraphrase, or quote only the verified fragment.

2. **Quote drift in §303.009(c).** The draft quotes §303.009(c) as: *"For a contract made, extended, or renewed under which credit is extended for a business, commercial, investment, or similar purpose, the limitation on the ceilings determined by those computations is 28 percent a year."* The question's framing of (c) is shorter ("for business/commercial purposes the limitation on the ceilings is 28 percent a year"). Confirm verbatim text before presenting in quotes; if unverified, paraphrase.

3. **Quote drift in §303.009(f).** The draft quotes §303.009(f) verbatim. The question does not supply (f) text. If §303.009(f) text was not in the loaded corpus, the quotation is unsupported. Verify or remove the quotation marks.

4. **Internal contradiction on the §303.009(b) 24% cap and the "24/28" framing.** The question's framing posits an "18 percent floor and a 24/28 percent cap" structure, and §303.009(b) ("more than 24 percent ... the ceiling is 24 percent") applies *except as provided by subsection (c)*. The draft's RULE statement and table say the commercial cap is 28% — correct for commercial — but the §303.009(c) quoted language ("the limitation on the ceilings determined by those computations is 28 percent") is ambiguous as between (i) replacing the 24% cap with a 28% cap for commercial and (ii) imposing 28% as an outer limit on top of (b)'s 24%. The draft assumes interpretation (i) without flagging that ambiguity. Corrected framing: explicitly note that the corpus does not unambiguously resolve whether commercial credit is capped at 28% in lieu of 24%, or whether (b)'s 24% still applies with (c) as a further outer limit; the prevailing reading is the former, but the statutory text as quoted is not self-resolving.

5. **Over-claim by omission on the 6% default rate reference.** The Pipkin quote includes "if no rate is specified then the rate is the 6% default rate." The draft surfaces this quote but does not address whether the 6% default is consistent with, or in tension with, the Chapter 303 ceiling analysis for commercial PFAs. A quick reader could infer 6% is an alternative operative figure. Corrected framing: state that the 6% reference (likely Tex. Fin. Code §302.002) is the *default contract rate when no rate is specified*, not a ceiling, and is unrelated to the §303.009 ceiling analysis.

6. **Scope-mismatch flag is correct but buried.** GAPS bullet 3 correctly notes §303.015(c)'s 24% conspicuous-disclosure notice is consumer-only and does NOT apply to Bridgeline. Good. No correction needed — flagging only to confirm this is the right treatment.

7. **Ambiguity in NUANCE (5) presented with mixed confidence.** The draft says counsel's "18% maximum" reference is "consistent with the §303.009(a) floor operating as the binding constraint" but also concedes the corpus "does not resolve" counsel's basis. The closing sentence ("Treat counsel's '18% maximum' as consistent with...") nudges toward a resolution the prior sentence disclaims. Given the standing instruction that "anything surfaced cannot be wrong," the directive to "treat" counsel's reference a particular way overclaims. Corrected framing: stop at "the corpus does not resolve" and recommend confirming with counsel rather than instructing the reader how to treat it.

8. **Potential over-claim in NUANCE (6) regarding §342.351 / Rule of 78.** The draft asserts "The rate ceiling under Chapter 303 applies regardless of computation method." That is a legal conclusion not directly supported by the quoted statutory text in the answer (§342.201(d) authorizes only true daily earnings or scheduled installment earnings methods at the alternative ceiling; the relationship between §342.351's sum-of-periodic-balances method and the §303 ceiling is not established in the surfaced corpus). Corrected framing: note that §342.201(d)'s alternative-ceiling authorization is tied to specific computation methods, and the corpus does not expressly confirm that the same ceiling caps a §342.351-style computation; flag as open.

9. **Table cell labeled "Computed T-bill-indexed ceiling … §§303.003, 303.005, 303.008, 303.011."** These section citations are introduced for the first time in the table without any supporting quotation or paraphrase in the STATUTORY BASIS section. A reader relying on the table will treat these as established authorities. Corrected framing: either surface the operative text/role of §§303.003, 303.005, 303.008 or remove the pinpoint cites and state the mechanism generically.

10. **§303.012 judicial-notice claim unsupported.** NUANCE (4) states "A court may take judicial notice of the published rate under §303.012." §303.012 is cited without quotation or paraphrase elsewhere in the answer. Verify the section actually addresses judicial notice; if not in the corpus, do not assert it.



<div style="page-break-before: always;"></div>

# Q11 — Multi-State Reach: TX / IL / FL / GA / TN Comparison

## Multi-State Compliance Comparison

> **Status:** DRAFT — review each jurisdiction's underlying Q&A answer (via `cli.py directory --jurisdiction <X>`) before relying on this synthesis.  
> **Compiled at:** 2026-06-30T05:13:48Z  
> **Jurisdictions compared:** TX, IL, FL, GA, TN  
> **Model (per-state Q&A and synthesis):** claude-opus-4-7  
> **Guardrails active:** DISTINCT OBLIGATIONS prompt structure + clarity-check audit pass on each per-state answer; synthesizer instructed to preserve disagreement and library-gap disclosures.

**Question asked:** In a commercial-lines insurance premium finance transaction, may the licensed premium finance company pay compensation derived from the finance charge to BOTH (a) a wholesaler/intermediary that is itself a licensed insurance agency sitting between the finance company and the retail agency, and (b) the retail producing agency that holds the insured relationship and executes the premium finance agreement — where both forms of compensation are a function of premiums financed and are embedded in the rate the insured pays? Specifically: is such inducement/compensation to producing agents and to a wholesaler-in-the-middle permitted, prohibited, or conditionally permitted (e.g., subject to written insured disclosure and limits on how compensation is structured)? Identify each state's controlling premium-finance inducement/anti-rebating provision, and flag any state where this wholesaler-in-the-middle, finance-charge-derived compensation structure is prohibited or materially more restrictive than the others.


## 1. Question

In a commercial-lines premium finance transaction, may the licensed premium finance company (PFC) pay finance-charge-derived compensation to BOTH a wholesale/intermediary licensed insurance agency AND the retail producing agency, where both compensation flows are a function of premiums financed and embedded in the rate the insured pays? The synthesis identifies each state's controlling premium-finance inducement/anti-rebating provision (or its absence) and flags any state where this wholesaler-in-the-middle structure is prohibited or materially more restrictive.

## 2. Headline comparison

| Jurisdiction | Rule / Treatment | Trigger / Conditions | Authority | Notes |
|---|---|---|---|---|
| **TX** — General prohibition | Direct/indirect compensation, profit-share, or fee-share with an "insurance agent" tied to premium dollars financed or PFA fees is **prohibited** | Applies to any payment to an "insurance agent" as defined (includes both wholesale Ch. 4053/Subch. E Ch. 981 and retail Ch. 4051 licensees) | Tex. Ins. Code §651.110(a)–(a-1); §651.001(2-a) | Definition broad enough to cover both wholesaler and retail agent |
| **TX** — Commercial-lines carve-out | **Conditionally permitted** for commercial lines if disclosure + structural conditions met | (1) Written disclosure of source of compensation; (2) written %-of-premiums-financed disclosure if compensation >2%; (3) compensation based only on actual premiums financed (no advance, no placement bonus) | Tex. Ins. Code §651.110(f)(1)–(3) | Conservative reading: each agent recipient (wholesaler + retail) must independently satisfy (f)(1)–(3); statute is silent on whether disclosures stack or substitute (TX answer flagged this ambiguity) |
| **TX** — Structural floor | Even with full disclosure, compensation may **not** be an advance on future PFAs or a "bonus for agreeing to place finance agreements" | Volume-tier grids carry material §651.110(f)(3) interpretive risk (unresolved) | Tex. Ins. Code §651.110(f)(3) | Identified by TX answer as the highest-risk operational issue |
| **IL** | **Statute is silent.** Article XXXIIA contains no express anti-inducement, anti-rebate, or producer-compensation provision | Statute regulates service-charge caps, disclosure, books/records, cancellation, licensing only | 215 ILCS 5/Art. XXXIIA; specifically §§5/513a9, 5/513a10 | General anti-rebating statute (215 ILCS 5/151) and all admin rules (50 Ill. Adm. Code Pts. 3201–3205, repealed) **not loaded / repealed**. Cannot confirm permitted, prohibited, or conditioned. |
| **IL** — Rate cap (potential leakage) | Service charge to insured capped at $10/$100/yr + tiered allowable charge; "any other charges shall be disclosed in the premium finance agreement" | Applies to charges to insured; statute silent on internal allocation of finance charge | 215 ILCS 5/513a10(c), (f) | Ambiguous whether "any other charges" reaches internal allocation to wholesaler/retail agent (IL answer flagged) |
| **IL** — Producer agency-deeming risk | Where PFC pays principal premium check to "producer" in commercial lines, that producer is deemed agent of the PFC for payment/return premium | If wholesaler is the named "producer," may be deemed PFC's agent | 215 ILCS 5/513a9(d), (e) | Unintended consequence flagged for wholesaler-in-the-middle (IL answer) |
| **FL** | **No express anti-rebating provision in the premium finance subchapter.** Only express "inducement" rule is anti-stacking | Cannot induce insured into multiple PFAs to multiply minimum service charges | Fla. Stat. §627.840(3)(e) | Narrow; does not reach the compensation structure at issue |
| **FL** — Service-charge "inclusive" cap | Service charge capped at $12/$100/yr + $20 add'l, expressly "inclusive of all charges incident to the premium finance agreement" | Applies regardless of internal labeling; forfeiture + 2x recovery for overcharge | Fla. Stat. §§627.840(3)(b)–(c); 627.835 | Compensation embedded in the rate the insured pays IS a "charge incident to the PFA" — squarely within the inclusive cap |
| **FL** — Anti-rebating cross-reference | §627.901(1) (agent-as-financer) expressly disapplies §626.9541 "notwithstanding," signaling §626.9541 anti-rebating could otherwise reach premium-finance-adjacent compensation | §626.9541 text **NOT loaded**; cannot opine | Fla. Stat. §627.901(1) (cross-reference); §626.9541 (not loaded) | F.A.C. Rule 69O-196 (19 sub-rules) also not loaded — possible controlling authority |
| **FL** — Wholesaler licensure risk | Wholesaler that contracts with insureds or services PFAs without satisfying §627.826(2)(b) servicing-retention exemption is itself an unlicensed PFC | Conditional on intermediary's actual functions | Fla. Stat. §§627.826(1), 627.826(2)(b), 627.828 | Separate exposure independent of inducement analysis |
| **GA** | **Statute is silent** on whether PFC may pay finance-charge-derived compensation to retail agent or wholesaler | Chapter 22 contains no anti-rebate/anti-inducement provision | O.C.G.A. Title 33 Ch. 22 generally | General anti-rebating provisions (Title 33 Ch. 6 and Ch. 24) and Commissioner's rules under §33-22-15 **NOT loaded** |
| **GA** — Commercial service charge | Freely negotiable for commercial PFAs; usury defense unavailable | Commercial only | O.C.G.A. §33-22-9(e) | Addresses size of charge to insured only; no bearing on downstream sharing |
| **GA** — Licensure trigger for fee-receiving agent | Agent that "charge[s], contract[s] for, receive[s], or collect[s] the service charges, delinquency charges, and other fees or charges" must itself become a licensed PFC | Ambiguous whether a retail agent merely receiving a share from a third-party licensed PFC is triggered | O.C.G.A. §33-22-16(6) | Conservative reading sweeps retail agent into licensure; GA answer flagged as unresolved |
| **GA** — Single-agent assumption | PFA must name one "insurance agent or insurance broker"; no statutory mechanism for tiered disclosure | Wholesaler-in-the-middle wholly unaddressed | O.C.G.A. §33-22-8(a)(2) | |
| **TN** | **Statute is silent.** Chapter 37 contains no anti-rebating, anti-inducement, or producer-compensation provision | Chapter regulates charge caps, disclosure, licensing only | Tenn. Code Ann. Title 56 Ch. 37 generally | General anti-rebating (likely Title 56 Ch. 6 / Ch. 8) and DCI rules **NOT loaded** |
| **TN** — Closed list of permissible charges | Licensee may charge only items in §56-37-109; 4% service charge is "in lieu of all other compensation for services, expenses, detriments or commitments directly incident to the loan"; effective rate cap 24% APR | Applies to charges to insured | Tenn. Code Ann. §§56-37-108(a), (d); 56-37-109 | TN answer: this is rate-cap language, not anti-rebate language — does not on its face address downstream sharing |
| **TN** — No disclosure carve-out | Chapter 37 contains no "may pay if disclosed" provision | n/a | Tenn. Code Ann. §56-37-107(a) (required PFA content) | Question's hypothesized "written insured disclosure" cure has no Chapter 37 hook |

## 3. Material differences

**TX is the only loaded state with an express, on-point premium-finance inducement statute.** Texas §651.110(a-1) flatly prohibits PFC-to-agent compensation tied to premiums financed or PFA fees, then provides a commercial-lines carve-out at §651.110(f) conditioned on written source-of-compensation disclosure, percentage-of-premiums-financed disclosure above a 2% trigger, and a structural floor (no advances, no placement bonuses). By contrast, **IL, FL, GA, and TN premium finance statutes are silent** on PFC-to-producer compensation — none contains an express anti-inducement or producer-compensation provision in its premium finance chapter. TX is therefore both the most articulated regime and, on the face of the loaded corpora, the most restrictive in its baseline (prohibition with a conditional carve-out) — though IL/FL/GA/TN may be equally or more restrictive once their general anti-rebating provisions (not loaded) are applied.

**FL is materially more restrictive than IL/GA/TN on the "embedded in the rate" structural point.** Florida's §627.840(3)(c) makes the service-charge cap "inclusive of all charges incident to the premium finance agreement," and §627.835 imposes forfeiture plus 2x recovery for any overcharge. The FL answer states that compensation "structured as a percentage of premiums financed and embedded in the rate the insured pays … IS a 'charge incident to the premium finance agreement' regardless of whether the PFC characterizes it as paid 'out of' its own revenue." IL's parallel "any other charges shall be disclosed" language (§5/513a10(f)) is, per the IL answer, "ambiguous" and could be read either narrowly (other charges to insured) or broadly (internal allocations). GA's §33-22-9(e) deregulates commercial service charges entirely, and TN's §56-37-109(1) "in lieu of all other compensation" language is, per the TN answer, "rate-cap language, not anti-rebate language." FL is therefore the only loaded state whose loaded text plausibly converts an embedded-in-rate compensation structure into a rate-cap violation with statutory forfeiture exposure.

**GA is uniquely restrictive on agent-side licensure for fee receipt.** O.C.G.A. §33-22-16(6) provides that any agent that "wishes to charge, contract for, receive, or collect the service charges, delinquency charges, and other fees or charges" must itself become a licensed PFC. The GA answer concedes this is genuinely ambiguous as applied to a retail agent merely receiving a share from a third-party PFC, but flags the conservative reading: any retail-agent payment denominated as or derived from the service charge triggers Chapter 22 licensure. No other loaded state has an analogous licensure trigger keyed to the agent's receipt of finance-charge revenue.

**Disclosure-to-insured: TX requires it (conditionally); no other loaded state does.** TX §651.110(f)(1)–(2) is the only express requirement among the loaded states for written disclosure to the insured of the source (and, above 2%, the percentage amount) of producer compensation derived from premium finance. IL, FL, GA, and TN's premium finance disclosure regimes (215 ILCS 5/513a9; Fla. Stat. §627.839; O.C.G.A. §33-22-8; Tenn. Code Ann. §56-37-107) all require itemization of the finance charge to the insured but, per each state's answer, do **not** require disclosure of internal allocation among the PFC, wholesaler, and retail agent.

**Wholesaler-in-the-middle treatment: all states' statutes are silent; consequences differ.** TX, IL, FL, GA, and TN each speak only of a single "insurance agent" or "producer." TX's broad §651.001(2-a) definition arguably reaches both wholesale and retail agents, but the statute does not address tiered disclosure obligations — TX flagged this as ambiguous. IL §513a9(e) creates an agency-deeming risk (the named "producer" may be deemed PFC's agent) if a wholesaler is the named producer. FL §627.826(1)/(2)(b) creates a separate unlicensed-PFC exposure if the wholesaler services PFAs. GA's single-agent naming requirement (§33-22-8(a)(2)) has no statutory mechanism for disclosing tiered compensation. TN simply does not address the structure. The states diverge on the *type* of risk a wholesaler-in-the-middle creates, but agree (by silence) that the structure is unregulated as such.

**Permissive ordering on the loaded corpus alone (most permissive → most restrictive):** TN ≈ GA ≈ IL (all silent on inducements, premium finance statute does not on its face prohibit) > FL (silent on inducements but "inclusive of all charges" cap creates rate-leakage risk for embedded compensation) > TX (express prohibition with conditional commercial carve-out and structural prohibition on bonus/advance structures). **This ordering is provisional** — it ignores each state's general anti-rebating statutes (215 ILCS 5/151; Fla. Stat. §626.9541; O.C.G.A. Title 33 Ch. 6/Ch. 24; Tenn. Code Ann. Title 56 Ch. 6/Ch. 8), none of which are loaded in any state's corpus and any of which could reverse the ordering.

## 4. Common ground

- **All five loaded states require itemization of the finance charge / service charge to the insured on the face of the PFA**, but **none requires disclosure of internal allocation of that charge to wholesalers or retail producers** as a premium-finance-statute matter. (TX §651.110(f)(1)–(2) is the sole exception — and it operates as a condition on an exception to a prohibition, not as a generally applicable disclosure rule.)
- **All five loaded states' premium finance statutes contemplate a single "agent" or "producer" relationship** and are silent on tiered wholesaler/retail structures.
- **None of the five loaded states' premium finance statutes contains an express anti-rebating provision that addresses PFC-to-producer compensation generically** — TX is the only state with an express PFC-to-agent compensation prohibition, and it includes a commercial carve-out.
- **In all five loaded states, the federal TILA/Regulation Z does not apply to commercial premium finance** (15 U.S.C. §1603(1); 12 C.F.R. §1026.3(a)) and is not an inducement/disclosure source for the structure at issue.
- **In all five loaded states, the general insurance anti-rebating regime potentially reaches PFC-to-producer compensation but is not in any loaded corpus.** Each state's per-state answer flagged this.

## 5. Library gaps to disclose

This memo is operating against materially incomplete corpora in four of five states. The reader must treat the synthesis as provisional pending retrieval of the following:

- **TX:** General Title 13 (agent licensing chapters) anti-rebating provisions are not loaded in a form that directly addresses premium finance inducements; the relationship between §651.110(f) compliance and general anti-rebate law is unresolved. TX answer also flagged interpretive gaps on (i) aggregation of the 2% threshold across multiple recipients, (ii) form/timing of disclosure, (iii) volume-tier vs. placement-bonus characterization under (f)(3)(B), and (iv) wholesaler-in-the-middle stacking.
- **IL:** General anti-rebating statute (**215 ILCS 5/151**) **NOT loaded**. All Illinois premium finance administrative rules (**50 Ill. Adm. Code Parts 3201–3205**) **REPEALED** — no current administrative regulation in force. No statutory definition of "wholesale intermediary."
- **FL:** Florida Unfair Insurance Trade Practices anti-rebating statute (**Fla. Stat. §626.9541**) **NOT loaded** — and §627.901(1)'s express "notwithstanding §626.9541" cross-reference is strong textual evidence the legislature considered §626.9541 applicable to premium-finance-adjacent compensation. **F.A.C. Rule 69O-196's 19 sub-rules NOT loaded** (likely the most directly controlling administrative authority). Fla. Stat. Ch. 626 (agent licensing) beyond the §627.901(1) cross-reference not loaded.
- **GA:** General anti-rebating provisions in **O.C.G.A. Title 33 Ch. 6** and **Ch. 24** **NOT loaded**. **Commissioner's rules under §33-22-15 NOT loaded** (phase_2_pending; Georgia SOS rules portal returns 403 to automated requests). GA answer cautioned that parenthetical citations to §33-6-4 et seq. and §33-24-30 et seq. were recollected, not verified.
- **TN:** General anti-rebating provisions (likely **Tenn. Code Ann. Title 56 Ch. 6** producer-licensing and **Ch. 8** unfair trade practices) **NOT loaded**. **Tennessee Department of Commerce & Insurance rules NOT loaded** (specific chapter under §56-37-115 rulemaking authority not yet identified). No TN-specific guidance on wholesaler-in-the-middle structures.

**Net effect:** For IL, FL, GA, and TN, the controlling anti-rebating provisions almost certainly reside in unloaded general-insurance-code chapters or in unloaded administrative rules. The premium-finance-chapter silence in those four states is **not** a clean bill of health — it is an absence of evidence in the loaded text and must not be marketed to the client as a permission.

## 6. Recommendations / open items

**Outside-counsel validation is required before this structure may be deployed in any of the five states.** The loaded corpora do not support an opinion that the wholesaler-in-the-middle, finance-charge-derived dual-compensation structure is permissible in IL, FL, GA, or TN. In TX, the loaded corpus supports a qualified opinion (conditionally permitted under §651.110(f)) but the TX clarity check flagged interpretive ambiguities on independent-disclosure stacking, the 2% threshold's calculation method, the §651.110(e) ownership-disclosure displacement question, and volume-tier vs. placement-bonus characterization that require counsel resolution before launch.

**TX has the highest interpretive ambiguity that affects multi-state compliance design**, because TX is the only state with an articulated rule and that rule's application to the wholesaler-in-the-middle structure (each agent's independent disclosure duty; aggregation of the 2% threshold; permissibility of volume-tiered grids under (f)(3)(B)) is genuinely unsettled on the text. Conversely, **FL has the highest operational risk** because §627.840(3)(c)'s "inclusive of all charges" language plausibly converts embedded-in-rate compensation into a rate-cap violation triggering §627.835 forfeiture and 2x recovery — and that risk exists on the loaded text without need to reach §626.9541.

**For a uniform multi-state operational policy that defaults to the most restrictive loaded state**, the design should:

1. **Default to the TX §651.110(f) regime** for every commercial PFA in every state: written disclosure to the insured of (i) the source of producer compensation and (ii) the percentage-of-premiums-financed amount where compensation exceeds 2%, made independently by each compensated party (wholesaler and retail agent), and a structural prohibition on advances against future PFAs and on placement bonuses. This is the only loaded regime with an articulated permission, and adopting it nationwide satisfies TX and is unlikely to conflict with the silent regimes (subject to validation against unloaded anti-rebating law).
2. **In FL specifically, additionally ensure that producer/wholesaler compensation does not cause the total charge to the insured to exceed §627.840(3)(b)**, treating any embedded compensation as a "charge incident to the PFA" within the inclusive cap.
3. **In GA specifically, treat the retail agent's receipt of finance-charge-derived compensation as a potential §33-22-16(6) licensure trigger** and either obtain a Commissioner determination, retrieve the (unloaded) Commissioner's rules, or restructure to avoid the agent "receiv[ing]" the "service charge" as such.
4. **In IL specifically, avoid naming the wholesale intermediary as the "producer" in §513a9(d)–(e) routing** to avoid the agency-deeming consequence; itemize internal allocations defensively under §513a10(f)'s ambiguous "any other charges" language.
5. **In TN, no statute-driven structural change is identifiable from the loaded text**, but the absence of any TN guidance argues for retrieving Tenn. Code Ann. Title 56 Ch. 6/Ch. 8 and TN DCI rules before relying on Chapter 37's silence.

**CLARITY CHECK cross-state read-across concern carried forward.** The TX clarity check flagged that the "Independent" labeling of each agent's disclosure duty is a *conservative reading of a silent statute*, not a settled rule. A uniform multi-state policy adopting the TX-default approach (item 1 above) is appropriately conservative even on that ambiguity, but counsel should not represent to producers that the dual-disclosure stack is statutorily commanded — it is a conservative compliance design, not a rule.

**Bottom line for the client:** Do not deploy the wholesaler-in-the-middle, dual finance-charge-derived compensation structure in any of the five states without (a) retrieving and analyzing each state's general anti-rebating statute and administrative rules listed in §5 above, and (b) outside-counsel sign-off on the TX §651.110(f)(3) volume-tier/placement-bonus question and the FL §627.840(3)(c) "inclusive of all charges" question. The premium-finance-chapter silence in IL, GA, and TN is the most dangerous finding in this memo because it invites the inference of permission — an inference the loaded record cannot support.



<div style="page-break-before: always;"></div>

# Q12 — Anti-Rebating (Ch. 1806) / Unfair-Practices (Ch. 541) Exposure

> _Provenance: category: `other` · questions-table id: `4720a4b2-38b1-46ab-ac0a-43a34b5d66c2` · model `claude-opus-4-7`._

# RULE

The loaded corpus does NOT contain Texas Insurance Code Chapter 1806 (anti-rebating) or Chapter 541 (unfair methods of competition and unfair or deceptive acts or practices in the business of insurance). Without those primary authorities loaded, I cannot render outside-counsel-grade guidance on whether Bridgeline's three-tier compensation structure (Bridgeline → QuoteWell wholesaler → retail producing agency) creates exposure under those chapters. Those statutes must be retrieved and reviewed by counsel before any reliance.

What I CAN say based on the loaded corpus: TIC §651.110 is the only anti-inducement / compensation-sharing statute governing premium-finance-derived compensation that is in the loaded corpus, and it operates as a specific limit on the very practice the question raises. That section, plus the unauthorized-charge prohibitions in TIC §§651.108 and 651.111, are the in-corpus authorities that bear on this question. I address those below and flag Chapter 1806 and Chapter 541 as unloaded but plainly relevant.

# STATUTORY BASIS

**1. TIC §651.110 — Limitations on Certain Inducements or Sharing of Profits and Fees (LOADED).**

Section 651.110(a)/(a-1) provides that an insurance premium finance company, an insurance agent, a premium finance agreement servicer, or "an affiliate, employee, agent, or other representative of an insurance premium finance company or a premium finance agreement servicer" "involved in transactions related to the financing of insurance premiums may not:

> "(1) directly or indirectly pay, allow, give, or offer to pay, allow, or give in any manner to an insurance agent or an employee of an insurance agent any consideration, compensation, or inducement for soliciting, accepting an application for, delivering, or administering premium finance agreements;
> (2) pay, allow, or offer to pay or allow an insurance agent or an employee of an insurance agent to share the profits of any person, partnership, or other entity if any portion of the share of profits is determined, either in whole or in part, by the amount of premium dollars financed or premium finance agreements placed; or
> (3) pay, allow, or offer to pay or allow an insurance agent or an employee of an insurance agent to share any portion of fees, including late fees, that are related to the premium finance agreement."

Section 651.110(f) provides a **commercial-lines exception**:

> "Subsections (a-1) and (e) do not apply to a person, partnership, or other entity described by Subsection (a) and involved in transactions related to the financing of insurance premiums for commercial lines of insurance if, with respect to those transactions:
> (1) the insurance agent discloses in writing the source of any compensation to be received by the agent as a result of the insured entering into a premium finance agreement;
> (2) the agent provides in writing to the insured the amount of compensation, as a percentage of the premiums financed, if the amount of compensation received by the agent exceeds two percent of the premium amount financed; and
> (3) the amount of compensation is based only on actual premiums financed and is not paid as:
>   (A) an advance on future premium finance agreements; or
>   (B) a form of bonus for the agent agreeing to place finance agreements with the premium finance company."

**2. TIC §651.108 — Certain Charges Prohibited (LOADED).** "In connection with a premium finance agreement entered into under this chapter, an insurance charge or any other charge or fee may not be imposed unless the charge or fee is authorized by this chapter."

**3. TIC §651.111 — Deceptive Advertising Prohibited (LOADED).** "A license holder may not advertise or cause to be advertised in any manner any false, misleading, or deceptive statement or representation with regard to the rates, terms, or conditions of a premium finance agreement."

**4. Chapter 1806 (Anti-Rebating) and Chapter 541 (Unfair Methods/Unfair or Deceptive Acts) — NOT LOADED.** Neither chapter appears in the corpus. I cannot quote, paraphrase, or apply their contents.

# DISTINCT OBLIGATIONS

The question asks whether the three-tier structure creates exposure under Chapter 1806 or unfair-trade-practice provisions, **independent of §651.110**. I treat each potential source of exposure as a separate obligation/risk vector. **These are independent inquiries; satisfying one does NOT discharge the others.**

| # | Statutory source | Who is potentially exposed | What is restricted | Status in loaded corpus |
|---|---|---|---|---|
| 1 | TIC §651.110(a-1) | Bridgeline (IPF co.), QuoteWell (if an "agent" — see Nuances), retail producing agency, and any "affiliate, employee, agent, or other representative" of Bridgeline | Paying/allowing/giving any consideration, compensation, or inducement to an agent for soliciting/accepting/delivering/administering PFAs; sharing profits tied to financed premium volume; sharing PFA-related fees including late fees | **LOADED** — fully analyzable, subject to the §651.110(f) commercial-lines safe harbor |
| 2 | TIC §651.108 | Bridgeline as license holder | Imposing on the insured any "charge or fee" not authorized by Chapter 651 (relevant to how the spread is funded — if built into APR or fees charged to the insured, must be authorized) | **LOADED** |
| 3 | TIC §651.111 | Bridgeline as license holder | False/misleading/deceptive advertising or representations about rates, terms, or conditions of the PFA — relevant if compensation flows are disclosed misleadingly or not at all to the insured | **LOADED** |
| 4 | **TIC Chapter 1806 (anti-rebating)** | Potentially Bridgeline, QuoteWell, retail agent — depending on whether Chapter 1806 applies to premium-finance-derived compensation (a question Chapter 1806's loaded text would resolve) | Generally prohibits rebates, inducements, and special favors in connection with the sale of insurance; specific scope unknown without the loaded text | **NOT LOADED — cannot analyze** |
| 5 | **TIC Chapter 541 (unfair methods/unfair or deceptive acts)** | Potentially Bridgeline, QuoteWell, retail agent | Unfair methods of competition and unfair or deceptive acts/practices in the business of insurance; specific scope unknown without the loaded text | **NOT LOADED — cannot analyze** |

**Independence note:** Obligation 1 (§651.110) and Obligations 4–5 (Chapters 1806 and 541) are independent statutory regimes. The §651.110(f) commercial-lines exception is, on its face, an exception to **§651.110(a-1) and (e)** only. Nothing in the loaded text of §651.110 purports to immunize compensation arrangements from Chapter 1806 or Chapter 541. **Satisfying §651.110(f) therefore does NOT, on the loaded record, discharge any obligation under Chapter 1806 or Chapter 541.** Whether those chapters in fact apply to PFA-derived compensation — and whether they contain their own commercial-purchaser carve-outs — cannot be determined without the loaded text.

# NUANCES / EXCEPTIONS

1. **§651.110 IS in the corpus and IS in play even though the question says "independent of" it.** The question asks about exposure independent of §651.110, but the in-corpus authority that most directly governs PFA-derived compensation flows to agents is §651.110. The proper answer is that §651.110 — through its commercial-lines exception in §651.110(f) — is Bridgeline's primary in-corpus compliance pathway, and the three-tier structure must satisfy §651.110(f)'s three conditions:
   - (1) the retail agent must disclose **in writing** the source of any compensation received as a result of the insured entering into the PFA;
   - (2) if the retail agent's compensation exceeds **2% of premiums financed**, the agent must disclose to the insured **the amount as a percentage** of premiums financed; and
   - (3) the compensation must be based **only on actual premiums financed** and must NOT be paid as an advance on future PFAs or as a bonus for placing finance agreements with Bridgeline.

   A "three-tier finance-charge-derived spread" — Bridgeline retaining its margin, paying a spread to QuoteWell, paying a spread to the retail agency — is *facially capable* of fitting within §651.110(f) **if and only if** each of those three conditions is satisfied for the retail agent leg. The wholesaler leg (Bridgeline → QuoteWell) is analyzed separately below.

2. **Is QuoteWell an "insurance agent" for §651.110 purposes?** §651.001(2-a) defines "insurance agent" as "a person licensed under Subchapter E, Chapter 981 or Chapter 4051, 4052, 4053, 4054, 4055, 4056, or 4153." If QuoteWell holds a license under any of those chapters (Chapter 981 surplus lines agent, Chapter 4051 general property & casualty agent, Chapter 4053 managing general agent, etc.), then QuoteWell is an "insurance agent" under §651.110, and the prohibitions in §651.110(a-1)(1)–(3) apply to compensation flowing from Bridgeline to QuoteWell — subject to the §651.110(f) commercial-lines exception. The business profile describes QuoteWell as a "licensed wholesaler," which strongly suggests Chapter 981 surplus lines licensure or Chapter 4053 MGA licensure. **The corpus does not resolve whether QuoteWell's licensure status brings it within §651.001(2-a); this must be verified.** If QuoteWell is an "insurance agent" within §651.001(2-a), then every leg of the three-tier compensation flow is subject to §651.110 and must satisfy §651.110(f) at each tier where an "insurance agent" receives compensation.

3. **The §651.110(f) carve-out is narrowly drafted.** Three textual constraints:
   - It applies only to "commercial lines of insurance." Bridgeline's profile confirms 100% commercial — so the line-of-business gate is satisfied.
   - It does not exempt the conduct from §651.110 as a whole; it exempts the conduct only from "Subsections (a-1) and (e)." It is not, by its terms, a safe harbor against §651.108 or §651.111, nor against any external regime (Chapter 1806, Chapter 541, deceptive trade practices).
   - The disclosure obligations under §651.110(f)(1)–(2) are **the retail agent's obligations**, not Bridgeline's. But because Bridgeline cannot lawfully pay or allow the compensation without the carve-out being satisfied, Bridgeline has a strong **contractual** interest in requiring the agent to make the disclosure and in obtaining written evidence of compliance.

4. **Compensation paid to the wholesaler (QuoteWell) versus the retail producing agent.** §651.110(a-1) prohibits payments "to an insurance agent or an employee of an insurance agent." If both QuoteWell and the retail agent are "insurance agents" under §651.001(2-a), then *both* legs of the compensation chain must satisfy §651.110(f) — meaning **both** must (i) make the source-of-compensation disclosure to the insured in writing, (ii) disclose the percentage if it exceeds 2% of premiums financed, and (iii) take compensation based only on actual premiums financed without forward advances or volume bonuses. The corpus is silent on whether the disclosures from each tier may be consolidated into a single disclosure to the insured. Counsel should confirm.

5. **"Bonus for placing finance agreements" — §651.110(f)(3)(B).** A finance-charge-derived spread that varies with the *rate* of finance charge (rather than being a fixed percentage of premiums financed) raises a question whether the structure is being used as a "form of bonus for the agent agreeing to place finance agreements with the premium finance company." The corpus does not define "bonus" for this purpose. The safest design under the loaded text is to structure agent compensation as a flat percentage of *premiums financed* — not a share of *finance charges earned* — to stay clearly within §651.110(f)(3)(A)–(B).

6. **Charges to the insured (§651.108).** If the three-tier spread is funded out of the finance charge built into the APR (and therefore ultimately borne by the insured), the APR itself must remain within the Chapter 342, Finance Code ceilings incorporated through §651.109 (per outside counsel memo, 2026-01-13, Pipkin). Spreads built into the APR are not separate "charges or fees" so long as the APR conforms to §651.109. If, however, any portion of the spread is structured as a separate identifiable fee charged to the insured outside the APR, §651.108 prohibits it unless authorized by Chapter 651 — and Chapter 651 does not authorize wholesaler or producer compensation fees as standalone insured charges.

7. **Disclosure adequacy (§651.111).** The PFA disclosure under §§651.151–651.153 must reflect actual rates, terms, and conditions. If the PFA's finance-charge box understates or obscures the economics because of how the spread is allocated, that risks a §651.111 deceptive-advertising claim and/or a misrepresentation claim. The §651.110(f)(1) "source of any compensation" disclosure is the affirmative cure for this on the agent side, but Bridgeline should ensure the PFA itself accurately states the finance charge and APR.

8. **The counsel memo does not address §651.110 or the three-tier structure.** The Pipkin memo (2026-01-13) addresses refund methodology, post-default interest, POA, perfection, 28 TAC §25.63, and P.O. Box addresses. It does not opine on three-tier compensation, §651.110, or anti-rebating exposure. Bridgeline should not assume the existing counsel guidance covers these issues.

9. **Ambiguity on aggregation across tiers.** The corpus does not address whether, for the §651.110(f)(2) 2% threshold, the percentage is measured (i) per tier (each agent's own compensation), or (ii) cumulatively (combined wholesaler + retail compensation). Conservative reading: each agent computes its own percentage against premiums financed and discloses if its share exceeds 2%. But the consumer-protection purpose of the disclosure suggests cumulative disclosure may be required. The statute is silent.

# GAPS

1. **Chapter 1806 (Anti-Rebating) is NOT in the loaded corpus.** I cannot determine whether Chapter 1806's prohibitions reach (i) PFA-derived compensation to agents, (ii) compensation flowing from a premium finance company to a wholesaler, (iii) compensation flowing through a multi-tier distribution chain, or (iv) commercial-purchaser transactions at all. Counsel must retrieve and review Chapter 1806 before Bridgeline relies on this answer. A specific question to put to counsel: does Chapter 1806 contain a commercial-purchaser or sophisticated-insured exception, and does Chapter 1806 treat §651.110(f)-compliant compensation as outside its scope? The loaded text of §651.110 does not say so.

2. **Chapter 541 (Unfair Methods of Competition and Unfair or Deceptive Acts) is NOT in the loaded corpus.** I cannot assess whether the three-tier structure could be characterized as an unfair method of competition (e.g., tied selling, coercion of agents, undisclosed compensation) under Chapter 541. Counsel must retrieve and review Chapter 541.

3. **Chapter 4005 (Sanctions for Agent Conduct) and Chapter 4054 limits on agent compensation are NOT in the loaded corpus** in any provision that would directly govern PFA-derived agent compensation. The corpus contains references to Chapter 4005 (Section 981.221) but not its substantive content. Counsel should confirm whether agent licensing law contains additional restrictions on compensation source or disclosure.

4. **Texas DTPA exposure is NOT addressable from the corpus.** The Texas Deceptive Trade Practices–Consumer Protection Act is not loaded. Although Bridgeline finances only commercial transactions, DTPA exposure for commercial transactions is fact-specific (e.g., business-consumer below the $500,000 threshold). Counsel should review.

5. **No definition of "bonus" in §651.110(f)(3)(B).** The statute does not specify whether finance-charge-derived spreads constitute a prohibited "bonus." The loaded corpus does not resolve this. Counsel should opine.

6. **No guidance on consolidated vs. tier-by-tier disclosure under §651.110(f)(1)–(2).** The loaded corpus does not specify the form, timing, or aggregation of the source-of-compensation disclosure. Counsel should provide a recommended disclosure form.

7. **Specific items to address in agreements and insured disclosures (based on the loaded corpus only):**
   - **Agency/wholesaler agreements** (Bridgeline ↔ QuoteWell; QuoteWell ↔ retail agency): (a) representation and warranty that each agent leg complies with §651.110(f)(1)–(3) at every transaction; (b) requirement that the retail agent deliver the §651.110(f)(1) written source-of-compensation disclosure to each insured at or before PFA execution; (c) requirement that the retail agent deliver the §651.110(f)(2) percentage disclosure when compensation exceeds 2% of premiums financed; (d) prohibition on advances against future PFAs and on volume bonuses (§651.110(f)(3)); (e) compensation structured as a fixed percentage of premiums financed, not as a share of finance charges, to avoid the "bonus" risk; (f) indemnification for §651.110, §651.108, §651.111, and Chapter 1806/541 violations; (g) a flow-down clause ensuring QuoteWell binds the retail agent to the same obligations.
   - **Insured disclosures** (in or accompanying the PFA): (a) the §651.110(f)(1) source-of-compensation statement identifying Bridgeline as the source of any agent compensation derived from the financing; (b) the §651.110(f)(2) percentage disclosure if triggered; (c) ensure the §651.151/§651.152 PFA disclosures accurately state the finance charge and APR after taking the compensation spread into account; (d) avoid any statement that could be characterized as misleading under §651.111.
   - **Internal controls:** (a) recordkeeping under §651.101 sufficient to demonstrate §651.110(f) compliance on audit; (b) annual report under §651.102 reflecting the compensation structure if requested by TDI; (c) examination cooperation under §651.201.

8. **Counsel sign-off needed before the structure goes live.** Because Chapters 1806 and 541 are NOT in the loaded corpus and because §651.110(f) is, by its express terms, an exception only to §651.110(a-1) and (e), the loaded corpus is insufficient to clear the three-tier compensation structure of anti-rebating and unfair-trade-practice risk. The unloaded chapters must be retrieved and reviewed by counsel of record before Bridgeline relies on any answer here.

---

## CLARITY CHECK (auditor flags)

1. **Quote drift / fabricated subsection label in §651.110(a-1) lead-in.** The draft prefaces the block quote with "Section 651.110(a)/(a-1) provides that…" and then quotes a lead-in clause ending in "involved in transactions related to the financing of insurance premiums may not:". The reader cannot tell whether the quoted prohibitions sit in (a), (a-1), or both, and whether the "affiliate, employee, agent, or other representative" language is part of the same subsection as the (1)–(3) prohibitions. Corrected framing: identify the exact subsection that contains each quoted clause, or remove the conjunctive "(a)/(a-1)" label and quote only the subsection actually being reproduced. This matters because §651.110(f) is described as exempting only "(a-1) and (e)" — if the prohibitions are in (a), the carve-out does not reach them at all, and the entire commercial-lines pathway analysis collapses.

2. **§651.001(2-a) definition quoted without confirmation it is in the loaded corpus.** Nuance 2 quotes a precise statutory definition of "insurance agent" and a list of chapters (981, 4051–4056, 4153). The draft elsewhere states Chapters 4005, 4054, etc. are NOT loaded. If §651.001(2-a) is loaded but the cross-referenced licensing chapters are not, the draft should say so; if §651.001(2-a) itself is not loaded as quoted, the quotation is unsupported. Corrected framing: confirm §651.001(2-a) is in the loaded corpus and flag that the cross-referenced licensing chapters are not, so the QuoteWell-status analysis depends on facts (license type) plus unloaded licensing statutes.

3. **Nuance 6 cites §651.109 and a Pipkin memo dated 2026-01-13 — verify these are real loaded items.** The draft references "Chapter 342, Finance Code ceilings incorporated through §651.109" and an "outside counsel memo, 2026-01-13, Pipkin." If either citation is to material not actually in the loaded corpus, this is quote drift / unsupported authority. Corrected framing: confirm §651.109 text is loaded and confirm the memo is a real corpus item; otherwise remove or flag as unverified.

4. **Gap item 3 internal inconsistency on Chapter 4005.** The draft says "Chapter 4005 … [is] NOT in the loaded corpus" and then immediately says "The corpus contains references to Chapter 4005 (Section 981.221) but not its substantive content." The reader is told both that it is not loaded and that it is referenced. Corrected framing: state plainly that only cross-references to Chapter 4005 appear in the loaded corpus and that the substantive provisions of Chapter 4005 are not loaded.

5. **Nuance 1 reframes the question in a way that risks contradicting the client's instruction.** The question expressly asks for analysis "independent of §651.110." Nuance 1 responds that "§651.110 … IS in play even though the question says 'independent of' it" and pivots most of the answer back to §651.110(f). A sharp reader may take the §651.110(f) compliance roadmap as the answer to the Chapter 1806 / 541 question. Corrected framing: keep the §651.110(f) discussion clearly segregated as background, and state explicitly that §651.110(f) compliance is neither necessary nor sufficient to address Chapter 1806 / 541 exposure, which remains un-analyzable on the loaded corpus.

6. **Table row 1 "Status: LOADED — fully analyzable, subject to the §651.110(f) commercial-lines safe harbor" overstates certainty.** The narrative (Nuances 5, 9) concedes ambiguity on (i) whether finance-charge spreads are a prohibited "bonus" and (ii) whether the 2% threshold is per-tier or cumulative. "Fully analyzable" in the table row contradicts those concessions. Corrected framing: in the table, qualify as "loaded; analyzable subject to interpretive ambiguities identified in Nuances 5 and 9."

7. **Gap item 4 raises a consumer/personal-vs-commercial scope issue.** The draft flags DTPA exposure and notes "business-consumer below the $500,000 threshold." The business profile is described as 100% commercial. Without confirming Bridgeline's insureds fall above the DTPA business-consumer threshold (or do not), the bare flag may either over-warn or under-warn. Corrected framing: state that DTPA generally excludes business consumers with assets over $25M (or applicable threshold) and that the applicability turns on each insured's size — counsel must confirm the threshold figure from the unloaded DTPA text rather than relying on the "$500,000" figure stated in the draft, which appears unsupported by any loaded authority.

8. **Gap item 7(a) "source-of-compensation statement identifying Bridgeline as the source" — potential over-claim about what §651.110(f)(1) requires.** §651.110(f)(1) as quoted requires the agent to disclose "the source of any compensation to be received by the agent." The draft's recommendation phrases this as identifying "Bridgeline as the source," which assumes the answer to a question the statute's loaded text does not clearly resolve (i.e., whether "source" means the ultimate payor, the immediate payor, or the transactional origin). Corrected framing: recommend that the disclosure identify each upstream source in the compensation chain (Bridgeline and, if applicable, QuoteWell) until counsel confirms the statutory meaning of "source."

9. **"Independence note" is correct but the table's framing of Chapters 1806 and 541 as "Potentially Bridgeline, QuoteWell, retail agent" could be misread as a substantive conclusion.** The table rows 4 and 5 identify exposed parties despite the draft's repeated statement that the chapters are not loaded and cannot be analyzed. Listing parties as "potentially exposed" implies a degree of analysis the draft elsewhere disclaims. Corrected framing: in rows 4 and 5, replace the "Who is potentially exposed" cell with "Cannot be determined without loaded text" to maintain consistency with the narrative.
