# LESSONS.md

> **Carried over from legal-os** (`Rstup28/bridgeline-compliance-agent`, commit e71ac62) on 2026-12-12,
> numbers kept. References to legal-os paths (`agents/qa.py`, `run_log`, `licensing/`) describe where a
> rule was first enforced; in this repo the equivalent is `tools/corpus.py check` and Tripp's PR review.
> New rules continue from L15.

Rules this project learned the hard way. **This file grows.** When the work makes an error we
didn't have a rule for, the rule gets added here — errors become guardrails.

The `reviewer` agent (from the `claude-practices` plugin, run by `/claude-practices:check`) audits
against every rule in this file and cites rule numbers in its findings. If nothing reads this
file, it is a diary, not a loop.

**Maintenance:** never renumber — a retired rule is struck through with a date and keeps its
number. One rule per number. A rule flagged three times is a rule the model doesn't reliably
follow: promote it to a hook or a deny rule and update **Enforced by**. Prune rules that haven't
fired in six months.

Format and rationale: `canon/LOOPS.md` §2 in the `_claude` repo. Add rules with
`/claude-practices:retro`.

**Provenance note.** L4–L10 were migrated on 2026-08-24 from this project's Claude auto-memory,
where they had accumulated since 2026-06. They were real, dated lessons living somewhere the
reviewer could not read. Original dates preserved.

---

## L1 — Simplest thing that works; no unrequested abstraction. (seed)

**Failure:** Seeded, not observed here. Over-engineering is the most consistently reported
failure mode across Claude Code projects: unrequested helpers, premature refactors, speculative
interfaces, defensive code for impossible cases.

**Rule:** Build what was asked for. A new abstraction, dependency, or config surface needs a
concrete reason in the current task, not a hypothetical future one.

**Enforced by:** prompt (`CLAUDE.md`) + reviewer.

## L2 — Halt and report; never silently skip. (founding constraint)

**Failure:** No single incident — this is the constraint the retrieval pipeline was designed
around. A fetch that 404s, a citation that won't resolve, an extraction that garbles: any of
these, if skipped quietly, produces a corpus that looks complete and isn't. A compliance answer
drawn from a silently incomplete corpus is the worst output this system can produce, because
nothing about it looks wrong.

**Rule:** Every unresolvable citation, non-200 response, and failed extraction is logged to
`run_log.halted_citations` with a reason, and summarized at the end of the run. Every skipped
step, unverifiable claim, and load-bearing assumption is stated in the report. Partial work
reported honestly beats complete-looking work.

**Enforced by:** prompt + `agents/research.py` halt handling + reviewer.

## L3 — A recorded flag is not a closed flag. (seed)

**Failure:** Seeded. Review findings get written down and the artifact ships unchanged, with a
tidy audit trail attached.

**Rule:** Findings go to a review file, never into the deliverable. Work is done only when no
finding is outstanding, or the open ones are named in the final report.

**Enforced by:** prompt + `/claude-practices:check`.

> **⚠ Known open violation (2026-08-24).** `agents/qa.py` `_clarity_check()` appends its findings
> to the answer itself as a `## CLARITY CHECK (auditor flags)` section, and `agents/interpret.py`
> does the same. Partially mitigated: `_reconcile()` re-derives the answer when the check emits
> `RECONCILE_VERDICT:`, so contradictions do change the artifact. Unresolved for the
> non-reconciling flag classes. This is a change to the CLI output contract, so it needs an
> explicit decision (see L11) rather than a silent fix.

## L4 — Never paraphrase a compliance answer in chat. (2026-06-17)

**Failure:** A TX surplus-lines Q&A answer was summarized in chat as "the obligation runs to the
SL agent, not the non-admitted carrier." That was accurate about the return-of-premium piece, and
the user reasonably read it as eliminating the *separate* §651.165 duty to notify the carrier. The
agent's full output had both obligations right; the chat-level paraphrase destroyed a load-bearing
distinction. User: "The consequences for getting this wrong are serious, we can't have these."

**Rule:** The Q&A and Interpretation agent outputs **are** the deliverable. Present them verbatim.
Do not restate the rule in other words, do not pick which obligation leads, do not compress a
multi-party or multi-deadline answer, do not drop the DISTINCT OBLIGATIONS section. Chat additions
are limited to the `question_id`, honest meta-commentary on library state, follow-up suggestions,
and operational pointers. If a summary is genuinely needed, generate it through a separate agent
pass — never compose it at the chat layer.

**Enforced by:** prompt + reviewer. Defense in depth in code: the DISTINCT OBLIGATIONS section
requirement in `agents/qa.py` and `agents/interpret.py`, plus `_clarity_check()`.

## L5 — `full_text` is verbatim or the row is not written. (founding constraint)

**Failure:** No incident — this is the invariant the whole library rests on. Every answer quotes
stored text; if stored text is summarized, normalized, or partially extracted, every downstream
answer inherits the defect invisibly.

**Rule:** `statutes.full_text` is raw extracted source text. No summarization, compression, or
paraphrase anywhere in the pipeline. If extraction produces garbled or incomplete text, log the
failure and **do not save the row**. Texas's two-spaces-after-punctuation convention is preserved
as-is; tests whitespace-normalize before comparing, the stored text does not.

**Enforced by:** prompt + `scripts/test_fetcher_*.py` ground-truth diff + `Edit(./ground_truth/**)`
deny rule in `.claude/settings.json`.

## L6 — Over-restriction is exactly as wrong as over-permission. (2026-06-30)

**Failure:** On the QuoteWell §651.110 question, `interpret` returned PROHIBITED on a
discretionary agent spread that no statutory text prohibits. Four root causes: reasoning from
resemblance ("looks like a bonus"), resurrecting a subsection the (f) carve-out had displaced,
treating statutory silence as prohibition, and letting "a regulator could view it as…" contaminate
the verdict — all encouraged by prompt framing that made AMBIGUOUS the safe answer.

**Rule:** Four tests, all mandatory. (1) **Exact-text test** — quote the words that prohibit it,
or it is not prohibited. (2) **Silence ≠ prohibition**; enumerated carve-out conditions are
exhaustive. (3) **Displacement is total** — a switched-off subsection is not a residual "risk."
(4) **Conclusion/risk firewall** — judge the action as described, never a hypothetical worse
variant. When posing questions to `ask`/`interpret`, keep them neutral; loading them with the
client's position or suspicious adjectives primes over-restriction. Distrust any
PROHIBITED/AMBIGUOUS verdict that does not quote operative prohibiting text.

**Enforced by:** `INTERPRETIVE_DISCIPLINE` in `agents/qa.py`, shared into `agents/interpret.py`;
`RECONCILE_VERDICT:` reconciliation pass; reviewer.

## L7 — The TX commercial rate ceiling is effectively 18%, not 28%. (2026-07)

**Failure:** The Q&A agent's first pass on the TX rate-ceiling question returned **28%** as the
operative cap, reaching for §303.009(c)'s commercial ceiling-*cap* instead of the binding rate. A
human caught it; no gate did.

**Rule:** The chain is §651.109(a) → Fin. Code §342.201(d) → §303.009: a computed, T-bill-indexed
annualized ceiling **bounded by an 18% floor (§303.009(a)) and a 28% commercial cap
(§303.009(c))**. 28% is only the maximum the ceiling can ever reach. The index has historically
run below 18%, so the ceiling defaults to the floor. State it as the §303.009 ceiling with both
bounds, note 18% binds in low-rate conditions, and direct to the published OCCC rate (§303.011)
for the exact in-force figure — a Texas Register value not in the corpus. Outside counsel (Pipkin,
2026-01-13, Issue 3) independently references "the 18% maximum allowed by law."

**Enforced by:** prompt + reviewer. **Not** enforced in code — rate-ceiling reasoning remains a
known weak spot; verify independently on every rate question.

## L8 — Corpus silence is not absence of law, and verified negatives have their own channel. (2026-08-10)

**Failure:** The Arkansas Q&A run returned "the loaded Arkansas corpus does not contain the
Arkansas Insurance Premium Finance Company Act… do not price to 17%… without first pulling the
Arkansas premium finance act." There is no such act to pull — confirmed by full chapter
enumeration of Ark. Code Title 23 Subtitle 3 (44 chapters) and Subtitle 2 (26 chapters). The agent
was **right by its own discipline and wrong on the facts, simultaneously.** 15 of the ~17
no-license states are no-*statute* states, so the cheapest states to enter were the ones the
library served worst.

**Rule:** Never read corpus silence as absence of law — that discipline stays. Verified negatives
go in `negative_findings/<JUR>.md`, injected at authority rank 2.5 (below counsel guidance, above
the business profile). **Never** write a negative finding into `counsel_guidance/<JUR>.md` — that
directory is attributed outside-counsel memos at authority rank 2, and unattributed research there
misrepresents provenance. A negative finding must name the specific authority, state its method
(enumeration is acceptable; a keyword search returning nothing is **not**), enumerate scope with
counts, carry a date and provenance, and say what governs in the statute's place. Re-verify on the
research cadence — one legislative session falsifies a negative.

**Enforced by:** `_load_negative_findings()` / `build_negative_findings_clause()` in
`agents/qa.py`; `negative_findings/README.md` file contract; reviewer.

## L9 — PF-act silence on producer compensation relocates the question to law we don't have. (2026-08-11)

**Failure:** A six-state compare established that **only Texas** regulates PFC→producer
compensation inside its premium finance act (§651.110). IL, FL, GA, TN are silent; AR has no act
at all. Their PF acts govern only what the company may charge the *insured*. So for five of six
states the governing authority is the anti-rebating / unlawful-inducement law — and **no state's
anti-rebating chapter is loaded.**

**Rule:** Treat §651.110(f) as a safe harbor from §651.110 **only**, never from general
anti-rebating law. Outside Texas, do not read PF-act silence as a green light; say the question is
unanswerable from the corpus and name the missing body of law. Missing: TX Ch. 1806 / 541 / 4005 +
DTPA; FL Ch. 626 Pt. IX incl. §626.9541 and F.A.C. 69O-196; GA O.C.G.A. Ch. 33-6 / 33-24; TN Title
56 Ch. 8; IL provisions outside Art. XXXIIA; AR Title 23 producer-conduct. Loading these is the
highest-value library expansion for compensation, inducement, and marketing questions. (NY is the
opposite pole: Banking Law §566 bars any rebate, exception only for an advertising article worth
under one dollar.)

**Enforced by:** prompt + reviewer. Structural fix pending: load the anti-rebating chapters.

## L10 — §651.159's dangling "this code" is verbatim; the clarity-check false-flags it. (2026-08-12)

**Failure:** The clarity-check auditor reports suspected quote drift on §651.159 on *every*
late-fee or default-charge question, because the statutory construction reads as garbled. It is
not garbled. Re-verification cost is paid repeatedly for a known-good quote.

**Rule:** Tex. Ins. Code §651.159 reads verbatim, confirmed against the library 2026-08-12: *"A
premium finance agreement may provide for the payment of a default charge by the insured as
provided by Section 342.203, Finance Code, this code, or a rule adopted under those statutes."*
The dangling "this code" is genuinely in the statute. Do not re-verify. The chain §651.159 → Fin.
Code §342.203 (5¢/$1 cap, 10-day grace, once per installment) is sound on the quoted text.
Corroboration: 28 TAC §25.31 is **not** personal-lines-limited, so §25.31(f) reaches commercial
PFAs — but it still cites pre-recodification Article 24, see `RECODIFICATION_MAP` in
`sources_tx.py`. **Still genuinely unresolved:** whether Fin. Code §342.005's "primarily for
personal, family, or household use" scope limit gates §651.159's incorporation of §342.203. That
rests on counsel guidance (Pipkin, 2026-01-13), not statutory text — do not treat it as settled.

**Enforced by:** prompt + reviewer. This rule is a candidate for suppressing the specific
false-positive in `_clarity_check()`; see the L3 open violation.

## L11 — Compliance-output and CLI-surface changes stop for a decision; infra does not. (2026-06-16)

**Failure:** Stated by the user verbatim: "anything surfaced by this agent cannot be wrong, you are
effectively serving as my outside counsel." The failure being prevented is a well-intentioned
change to how an answer reads or how the CLI behaves, made unilaterally, that alters what a
regulator would read.

**Rule:** Proceed without asking on doc updates, sub-surface architecture, public-source data
pulls, library installs, and schema-consistent Supabase operations. **Stop and surface** for: (1)
anything affecting the correctness of compliance output — citation-relevance rules, prompt phrasing
that changes how an answer reads, halt-vs-substitute decisions on recodified statutes, conflicts
between sources; (2) changes to the CLI surface — commands, options, exit codes, output format,
the directory structure the user navigates; (3) anything destructive or hard to reverse. When
building anything that produces a compliance answer, prefer conservative behavior: quote exact
text, halt on ambiguity, refuse gracefully rather than fabricate.

**Enforced by:** prompt + reviewer + `ask` rule on `cli.py research` in `.claude/settings.json`.

## L12 — Certificates expire between applications; reorder, never reuse. (2026-08-24)

**Failure:** The Delaware Certificate of Good Standing and Certified Articles used for the Texas
application were dated 2025-08-21. Florida's OIR-C1-958 §§ II-1 and II-2 each require them "dated
within the last year." At review on 2026-08-24 they were three days expired, and had been carried
forward as though still usable.

**Rule:** Every certificate, status document, and dated attestation reused from a prior filing is
checked against the new regulator's recency rule **before** it enters a checklist as satisfied.
Reordering is a scheduled task in the plan, not an assumption. Applies to `licensing/**`.

**Enforced by:** prompt + `licensing/_playbook/PF_LICENSE_PLAYBOOK.md` §4 + reviewer.

## L13 — The regulator's own checklist controls; reconcile every other checklist against it. (2026-08-24)

**Failure:** Three Florida checklists were in play — the official OIR-C1-958 packet, an internal
AI-generated checklist, and outside counsel's punchlist. Form **OIR-C1-144** (Service of Process
Consent and Agreement) appears on OIR's own checklist page with **no corresponding instruction
section** in the packet narrative, so it was missed by *both* other checklists. Also caught in the
same pass: the packet cites OIR-C1-955 where the internal checklist said 957, and counsel routed an
entity net-worth showing onto a **Personal** Financial Statement form prescribed for a different
requirement.

**Rule:** The regulator's own submitted checklist is the controlling document. Reconcile every
internal and counsel checklist against it item by item, and write down each disagreement — a
disagreement usually means someone missed something. Verify that each prescribed form actually fits
the requirement it is being used for. Applies to `licensing/**`.

**Enforced by:** prompt + `licensing/FL/CHECKLIST.md` structure + reviewer.

## L14 — Never port a statutory analysis across states; read each state's text. (2026-08-24)

**Failure:** The BL AP1 affiliate-receivables analysis concluded the acquirer needs no license,
resting on Tex. Ins. Code §651.051(b), which exempts an acquirer where the licensee retains the
**servicing right** and continuing responsibility. Florida's parallel exemption, Fla. Stat.
§627.826(2), additionally requires the licensee retain **possession**. The Texas conclusion does not
transfer, and the memo was being carried into Florida planning as though it did.

**Rule:** A conclusion reached under one state's text is evidence about that state only. For each
new state, read the operative provision and ask what specifically must be retained, whether the
application demands any affirmation about the arrangement (Florida requires affirming assignments
are "with recourse," which cuts against a true-sale contribution), whether there are limits on who
may take the collateral, and whether the arrangement encumbers assets counted toward a net-worth
floor. Applies to `outputs/**/counsel_memo/**` and `licensing/**`.

**Enforced by:** prompt + `licensing/_playbook/PF_LICENSE_PLAYBOOK.md` §6 + reviewer.

---

<!--
Add new rules below, numbered sequentially. Template:

## L<n> — <the rule in one line>. (YYYY-MM-DD)

**Failure:** <the specific thing that happened>

**Rule:** <stated as a constraint, scoped to where it applies>

**Enforced by:** <prompt | reviewer | hook | deny rule | test>
-->
