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
