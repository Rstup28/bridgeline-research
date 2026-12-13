# TD-0018 independent review: one standing written authorization per county mutual under Tex. Ins. Code §651.165(b)

Reviewer did not open findings.md. Read: ledger-for-review.md, primary/, and live sources.

## Method

- **Quote check by script.** `review-scripts/check.py` checked all 52 ledger quotes against their cited files in `primary/`, with whitespace, HTML entities and curly quotes normalised. All 52 match word for word (52/52 OK).
- **Live spot checks (re-fetched 2026-12-13, copies in `live/`):**
  - Tex. Ins. Code ch. 651 (tcss): rows 1, 2, 7 match. The words "county mutual" appear only in §651.165(b).
  - 28 TAC §25.64 (LII): rows 9-12 match.
  - S. County Mut. v. Surety Bank, 270 S.W.3d 684 (CAP JSON): rows 47-49 match.
  - INAC (txcourts PDF): rows 51-52 match.
  - TDI Order 2022-7597: row 45 matches.
- **OCR'd documents.** I made my own OCR (tesseract, 300 dpi) of three scanned documents:
  - the 1989 session law, ch. 690;
  - the SRC enrolled bill analysis;
  - 20 TexReg pp. 61, 64 and 65.

  My OCR agrees with the ledger's operative wording for rows 20-22 and 33-35. Two ledger OCR slips are confirmed and harmless: "clarity" should read "clarify" (my OCR reads "clarify"), and the session law's "80 days" is an OCR misreading of "30 days" (the bill analysis reads 30).
- **Not re-opened live:** the bill-file OCR (rows 18-19 were checked in the saved file; the introduced §3 has no county-mutual sentence and the substitute has it), the LRL ISAF search (POST form), H.B. 1632, H.B. 2922, H.B. 2451 and the West 1984 excerpt. Row 17's 1981 text is independently corroborated by *Service Finance* (below). The official SOS TAC viewer is still unreachable (proxy 502).

## Row grades

| Row | Grade | Note |
|---|---|---|
| 1 | VERIFIED | Live text matches. The "says nothing about form, scope, duration, revocation, repetition" part is a correct statement of silence. |
| 2 | VERIFIED | Correct reading. Add: "is authorized" is in the present tense, so the writing must already be in effect when the agent is notified or funded. (c) does not time the authorization itself. |
| 3 | VERIFIED | |
| 4 | VERIFIED | Live check shows no amendment note. |
| 5 | VERIFIED | The quote is truncated mid-list, but what it quotes supports the claim. |
| 6 | VERIFIED | |
| 7 | CORRECTED | The quote supports only "§651.151(a) prescribes a commissioner-approved form for the PFA." The contrast (expressio unius) is our own reading (Tier 4). Label it so. The absence part rests on N1, not on this quote. |
| 8 | VERIFIED | The full §651.162(e) text read in context supports the claim. |
| 9 | VERIFIED | Add that the rule also requires the PFC to have "received" the writing, and that it must come "from a county mutual insurance company." The rule's silence on "fund" does not narrow the statute: it neither prohibits nor requires anything about funding. |
| 10 | VERIFIED | |
| 11 | VERIFIED | The flag is correct. §25.64(a)'s formula matches the 1981 text (row 17, and *Service Finance*). |
| 12 | VERIFIED | Per the LII note only ("No prior version found"). The official TAC could not be re-opened, so treat this as REPORTED as to the official source. |
| 13 | VERIFIED | |
| 14 | VERIFIED | The contrast is fair: content rules exist for the NOPFA, none for the authorization. |
| 15 | VERIFIED | The rule cites repealed art. 24.22 (flagged). |
| 16 | VERIFIED | |
| 17 | VERIFIED | Corroborated by *Service Finance*, 46 S.W.3d 436, which quotes the 1981 text. |
| 18 | VERIFIED | Checked in the saved bill-file OCR, lines 240-258. |
| 19 | VERIFIED | The quote is the jacket entry only. The substitute text in the bill file (lines 442-456) carries the county-mutual sentence, which supports the claim. |
| 20 | VERIFIED | My OCR of the session law matches word for word. |
| 21 | VERIFIED | My OCR matches. |
| 22 | VERIFIED | This is a bill analysis, not law. "Appointed by the county mutual" is not in the statute. Do not read it in as a requirement (over-restriction risk). |
| 23 | VERIFIED | |
| 24 | VERIFIED | |
| 25 | VERIFIED | |
| 26 | VERIFIED | Not re-run live. Sessions 72-73 (1991, 1993) are outside the search, but harmless: the 1997 enrolled text (row 27) shows the county-mutual sentence unchanged from 1989. |
| 27 | VERIFIED | |
| 28 | VERIFIED | |
| 29 | VERIFIED | |
| 30 | VERIFIED | |
| 31 | VERIFIED | Correctly flagged as never enacted. Not law; give it no weight. |
| 32 | VERIFIED | |
| 33 | VERIFIED | My OCR of TexReg p. 61 matches. |
| 34 | VERIFIED | My OCR of p. 64 matches. The ledger quote's "§25.64()" is an OCR slip for "§25.64(b)". |
| 35 | VERIFIED | My OCR of p. 65 matches. The response is about who may be notified or funded. It says nothing about form or per-agreement repetition; the claim says so correctly. |
| 36 | VERIFIED | |
| 37 | VERIFIED | Script check: ch. 912, ch. 4053 and ch. 4001 each have 0 hits for "premium finance". |
| 38 | VERIFIED | The conditions are summarised. The full (d)(1)-(2) text is 85% ceded to reinsurers, plus a private passenger auto share of 5% or less or predominantly nonstandard. §912.056(e) treats each MGA program as a separate insurer only for chs. 544, 2251, 2253 and 2254, not ch. 651. Worth adding: an MGA is not the "insurer" for §651.165. |
| 39 | VERIFIED | |
| 40 | VERIFIED | §4053.101's full list ((1)-(4)) does not include authorizing a PFC to notify or fund. |
| 41 | VERIFIED | The second clause is a reading from silence. It is correct: an insurer-MGA contract is not a writing to the PFC (guards against over-permission). |
| 42 | VERIFIED | |
| 43 | VERIFIED | |
| 44 | VERIFIED | |
| 45 | VERIFIED | Live check matches. |
| 46 | VERIFIED | The order is dated 9/21/2023. |
| 47 | CORRECTED | The opinions never call Southern County a "county mutual insurance company" (that comes only from the name) and never mention any written authorization, given or absent. Reword: "...a PFC funded the insurer's managing agent and sent notice to the insurer the same day; the opinion does not say whether a written authorization existed." Do not cite it as approving MGA funding (over-permission risk). |
| 48 | VERIFIED | |
| 49 | VERIFIED | Live check: no mention of §651.165(b), §25.64 or "authorized in writing" beyond the PFA's own authority. |
| 50 | VERIFIED | |
| 51 | VERIFIED | Context: a Lloyd's/ILU surplus-lines case about art. 24.17(d) notice of cancellation. It says nothing about county-mutual authorizations. |
| 52 | CORRECTED | This is an alternative holding ("even if...") with a parenthetical citing *FM Properties Operating Co. v. City of Austin*, 22 S.W.3d 868, 883 (Tex. 2000). Attribute the principle to *FM Properties* as quoted in *INAC*. Also, §25.64(b) does not conflict with §651.165(b) here, so this row is background only. |

No row FAILED. No row is ungradable for want of a source: every quote was found in its saved file, and the Tier 1 statute, rule and case texts I re-opened matched.

### "Looked for, not found"

| Item | Status | Note |
|---|---|---|
| N1 | Confirmed | Live ch. 651: "county mutual" occurs only in §651.165(b). chs. 912, 4053 and 4001 have no "premium finance". |
| N2 | Not re-run in full | Consistent with what I saw. |
| N3 | Confirmed | My searches found no TDI bulletin or FAQ. |
| N4 | Not re-run | |
| N5 | Confirmed | My searches found no court decision on the clause. *Service Finance* (below) is on the pre-1989 rule, not the clause. The two 2025 mandamus matters (*In re Bridger*, *In re Home State*) involve county mutual MGAs but are procedural. |
| N6 | Now partly found | The proposal is at 19 TexReg 9276-9282 (below). |
| N7 | Now partly found | The pre-1989 rule was former 28 TAC §25.509 (below). |
| N8 | Not checked | |
| N9 | Not pursued | |
| AG opinions | None found | No Texas AG opinion on art. 24.22 or §651.165 surfaced. |

## New authority (saved in `review-primary/`, quotes copied and checked by script)

1. **1994 proposal of 28 TAC ch. 25, 19 TexReg 9276-9282 (Nov. 22, 1994, Vol. 19 No. 86).**
   - Portal item metapth176943, `https://texashistory.unt.edu/ark:/67531/metapth176943/m2/1/high_res_d/1122is.pdf`.
   - File: `review-primary/TexReg_19TexReg9276_1994-11-22_ch25_proposal_OCR.txt` (my OCR; PDF saved as `review-primary/tr1122.pdf`).
   - Preamble (p. 9276): "The Texas Department of Insurance pro- poses new §§25.1-25.13, 25. 21-25.33, 25.41-25.65 ..."
   - The preamble says nothing about county mutual authorizations.
   - Proposed §25.64(b) (p. 9282) had **no county-mutual sentence**: "It does not mean an insurance agent. Accordingly, Notice to an insurance agent or to a manag- ing general agency of the insurer is not Notice under the Insurance Code, Article 24.22. If the insurance premium finance company gave notice"
   - So the written-authorization sentence was added at adoption in response to comment (consistent with rows 33-35). The proposal gives no guidance on form or scope.
2. **Former 28 TAC §25.509 (11 TexReg 188, adopted 11 TexReg 3355 (1986); repealed 1995), the pre-1989 rule.**
   - As quoted in *Service Finance v. Adriatic Ins. Co.*, 46 S.W.3d 436 (Tex. App.-Waco 2001), from `https://static.case.law/sw3d/46/cases/0436-01.json`.
   - File: `review-primary/Court_ServiceFinance_v_Adriatic_46SW3d436_Waco2001.txt`.
   - Quote: "Accordingly, notice to an insurance agent or to a managing general insurance agency of the insurer is not notice under the Insurance Code, Article 24.22." Citation: "11 Tex. Reg. 188 (1986), adopted 11 Tex. Reg. 3355 (1986) (former 28 Tex. Admin. Code § 25.509) (repealed 1995)".
   - This shows the baseline that S.B. 1302 (1989) relaxed for county mutuals only. It also corroborates row 17's 1981 statute text.
3. **28 TAC §25.63(b) (in force, 1995).**
   - File: `review-primary/28TAC_25.63.txt` (LII). It was in `primary/` but no ledger row used it.
   - Quote: "(b) Each premium financing check delivered to an insurance company shall contain with it a statement officially notifying the insurance company that the insurance policy has been financed and that the financier holds a power of attorney enabling it to recover monies in case of default by the insured."
   - When funding the county mutual directly, the check must carry this statement. By its words it applies only to checks "delivered to an insurance company". It imposes nothing on the county-mutual authorization.
4. **General agency law (not saved; not relied on as authority).** I found no Texas authority specific to whether an MGA or agent can sign a county mutual's §651.165(b) authorization. This is a counsel item; see (c) below.

## Short answers (independent)

**(a) Yes, under the text, one standing written authorization per county mutual is enough.**
- §651.165(b) requires only that the PFC "is authorized in writing by the county mutual insurance company to notify or fund an agent or managing general agent."
- Nothing in ch. 651, ch. 25, ch. 912 or ch. 4053 requires a writing per premium finance agreement, per policy or per agent, or a prescribed form, naming or duration (rows 1, 7 as corrected, 9, 14, 37, 41; N1, N2).
- Where the Legislature and TDI wanted per-agreement or form requirements, they wrote them (the PFA form, §651.151(a); the NOPFA contents, §25.31(e)).
- Requiring a fresh writing per loan would read in a requirement the text does not contain. The writing covers a later loan only if its own terms reach that loan (which agents or MGAs, which acts, which period).
- Each county mutual must give its own writing; one county mutual's writing does not cover another.
- The current position (refuse agent or MGA payout without a writing on file) is consistent with the text and is not over-restrictive.

**(b) Limits the text itself imposes:**
- **Signatory.** The writing must be "by the county mutual insurance company" (§651.165(b)), and the PFC must have "received" it "from a county mutual insurance company" (§25.64(b)) (rows 1, 9).
  - A writing signed by the MGA or agent in its own name is not on its face the county mutual's.
  - The insurer-MGA contract (§4053.102) and the MGA's statutory powers (§4053.101) are not an authorization running to the PFC (rows 40, 41).
- **Payees.** Only "an agent or managing general agent" (row 1). The writing reaches whoever its terms reach; the statute does not require naming them. An MGA is not the "insurer" (rows 10, 13; §912.056(e) is limited to other chapters).
- **Acts covered.** "Notify or fund" is disjunctive. The default ("notify and fund all premiums to a county mutual") stays for any act the writing does not cover.
  - A writing that authorizes funding only does not authorize notice to the agent. The PFC must still notify the county mutual directly. The reverse also holds.
  - §25.64(b) speaks only to notice. It does not restrict a funding authorization, which rests on the statute (rows 1, 9, 35).
- **Timing.** The authorization must be in effect, and per the rule received, before the PFC notifies or funds the agent ("is authorized", "has received") (rows 1, 2, 9).
  - Notice is still due before the 31st day after acceptance (§651.165(c), row 2), and funding within 5 working days (§25.44, row 16).
- **Revocation.** The text is silent. Because "is authorized" is present tense, a revoked writing stops covering later acts (our reading). How and when revocation takes effect is not in the text.
- **Consequence of non-compliance.** The PFC loses the protection of §651.162(e). The insurer may satisfy its unearned-premium duty by paying the producing agent (§651.162(f); row 8).

**(c) Genuinely ambiguous; needs counsel:**
1. Whether a writing signed by an MGA (or agent) as the county mutual's agent, with actual authority, counts as "by the county mutual". General agency law suggests it might, but the statute treats the MGA as the payee being authorized. That self-authorization tension is unresolved; no Texas authority found.
2. Whether "agent" means only agents appointed by that county mutual. The bill analysis says "appointed" (row 22, legislative history only); the statute does not.
3. Whether a writing that names no agents ("any of our agents or MGAs") is sufficient. The text does not require naming.
4. Effect of revocation or expiry on loans already accepted but not yet funded or noticed.
5. Whether an electronic writing or e-signature satisfies "in writing" (likely yes under Texas UETA, but not verified here).
6. How the *Southern County* pattern fits the text: the PFC funded the MGA and notified the county mutual directly, and the opinion is silent on authorization (rows 47-49 as corrected). By the text, funding the MGA needed a writing even though notice went to the insurer.

Rests on rows 1, 2, 8, 9, 10, 14, 16, 22, 35, 37-41, 47-49, N1, N2, and new items 1-3.

## Confidence

Medium-high on (a) and on the (b) limits.
- The statute and rule text are short and clear, the absence of any form or per-agreement requirement is verified across chs. 651, 912, 4053 and ch. 25, and the history is consistent with the text: 1986 rule, 1989 amendment, 1994 proposal, 1995 adoption.
- It is not high because no court decision, AG opinion or TDI guidance has construed the county-mutual clause, and the signatory and scope questions in (c) are open.
