# Servicing knowledge corpus: specification

**Status:** draft for review, 2026-12-12. Decided by Tripp in the design interview of 2026-12-12; the
decision log is section 13.

## 1. What this is and why

Bridgeline needs a servicing system that does everything the law requires on every loan, scales to
new states, and never makes us work out the same legal reasoning twice. Today that reasoning lives in
people's heads, in email threads with counsel, in legal-os (a statute Q&A tool), in the obligations
catalogue and in the code.

This repo becomes the one place that holds the **whole trail**, from the words of the law to the
action a loan needs, with the reason for every step:

```
Source text  →  Provision  →  Requirement  →  Business rule  →  Action
(the law,       (one piece     (what the law    (what we do,      (what happens on a loan or
 verbatim)       of it, and     asks of us, in   and why, within   for the company, which job
                 whether it     plain English)   the law)          does it, what proof it leaves)
                 applies to us)
```

A developer, product manager or ops person about to change servicing behaviour should be able to open
this repo and, in a few minutes, see what the law requires, what we decided, and why. Claude is the
first reader: it answers questions by reading these files, and drafts every change to them.

**It replaces legal-os** (`Rstup28/bridgeline-compliance-agent`). One home for the law and our
reasoning about it, so the two can't drift (section 11).

### Servicing priorities

Every rule records how it serves these, in this order:

1. **Legal and financial protection.** Full compliance, and protection of our money and collateral.
   Non-negotiable: a rule may never trade this away.
2. **The agency's experience.**
3. **The insured's experience.**

Every trigger (a reminder, an escalation, a void, a cancellation) is justified against these. A
trigger is one of three kinds:

- **legal deadline:** fixed by a state's law;
- **financial exposure:** keyed to a money or collateral event;
- **experience reminder:** to the insured first, then the agency. Ops is involved only for a legal
  or financial trigger.

## 2. Scope

**In:**
- Plain Markdown files with YAML headers, in git.
- One small Python script that checks the corpus and builds the summaries (section 9).
- Claude drafts; Tripp approves by merging the PR.
- Three sections of output:
  - **A. Loan actions**, the main deliverable;
  - **B. Company obligations** (licensing, reporting, records, complaints);
  - **C. Forms compliance:** what each of our forms (PFA, NOPFA, NOITC, NOC and the insured emails)
    must contain and do, and whether the current form does.

**Out:**
- Examiner-grade rigour.
- Tags or comments in the product repos (ipf-portal, ipf-borrower, ipf-servicing).
- Recording a rule version on each loan.
- Scrapers that watch for changes in the law.
- An AI evaluation programme.
- Formal sign-off gates.
- The credit facility: not final, and not a legal source.
- The one-time audit and true-up of past manual actions. It comes after this, and will run off the
  action list and its evidence fields.
- Choosing the LetterStream replacement. The corpus states what any mailing process must do; the
  vendor choice is judged against that.

**Not legal advice.** It's internal, and it isn't shared outside the company as it stands, because
the counsel folder is privileged. An auditor or lender gets extracts.

## 3. Who reads it

The readers over the next six months are Adam and other developers, a product manager, and ops staff.
None of them has the context of the conversations that produced this. So:

- every record says what it means in plain English;
- every citation prints the human-readable section beside the ID (`TX-P-0412 (Tex. Ins. Code
  §651.161(b))`);
- the summary pages are organised by **stage of the loan**, not by statute.

Counsel isn't a reader. When counsel is needed, the `counsel-memo` workflow carried over from legal-os
produces a memo.

## 4. The layers

### 4.1 Sources: the law, word for word

- **What counts as a source:** statutes and government rules only.
  - In: state codes, state administrative rules, federal statutes and regulations.
  - Not sources: our own forms, vendor terms and the credit facility. Forms and vendors are judged
    *against* the rules (section C, and vendor selection).
  - Private rule sets such as NACHA's: recorded as a constraint inside the business rule they shape
    (e.g. the ACH retry limit), not as a source. *(Proposed; confirm.)*
- **Federal law:** included only where a Texas loan action depends on it (e.g. E-SIGN for the signed
  PFA, Reg B adverse-action when we decline), and dispositioned section by section. Reg Z follows
  legal-os's rule: Part 226 as §651.001(9) cites it, not Part 1026.
- **Storage:** one file per section under `sources/<ST>/`. The YAML header holds:
  - the official citation;
  - the URL;
  - the retrieval date;
  - the effective date, where known;
  - a fingerprint (sha256 of the whitespace-normalised text);
  - the fetcher that produced it.

  The body is the text exactly as published, including Texas's two spaces after a full stop. Text
  that didn't extract cleanly is never saved (legal-os L5).
- **Retrieval:** legal-os's fetchers and their ground-truth tests move here (section 11). Re-fetching
  is deliberate, not scheduled.

### 4.2 Provisions: every piece of the law, and whether it applies

A provision is a subsection, or a whole section or subchapter where it plainly doesn't touch us.
**Every** provision in a source we hold gets one, so there is no unread text. Subsection-level detail
goes only where the law touches us.

Each provision has:
- **A permanent ID** (`TX-P-0412`), never reused. If the legislature renumbers a section, the ID stays
  the same and only the printed citation changes.
- The **citation**, and the **quoted text** it covers.
- A **disposition**, exactly one of:

  | Disposition | Meaning |
  |---|---|
  | `loan_obligation` | requires something on each loan |
  | `company_obligation` | requires something of the company |
  | `form_requirement` | governs what a form says or does |
  | `pricing_constraint` | limits rates, fees or charges |
  | `third_party_duty` | binds an insurer, agent or other party, and affects us |
  | `definition` | defines a term used elsewhere |
  | `not_applicable` | doesn't apply to us; the reason is required (e.g. personal lines only, §651.151(b)) |
  | `unclear` | can't tell without a judgment call; an open question is required |

- The **reviewer status**:
  - `drafted`;
  - `checked`, meaning it passed the quote check and the second reader;
  - `approved`, meaning merged by Tripp.

**Scoping rules, inherited from legal-os:**
- Every loan is commercial. A consumer-only provision is `not_applicable` and says so.
- Over-restriction is as wrong as over-permission (L6): a provision prohibits only what its quoted
  words prohibit.
- An analysis made under one state's text is never copied to another state (L14).

### 4.3 Requirements: what the law asks of us, in plain English

A requirement fills a **slot in a shared list of requirement types**, the same list for every state.
Examples:
- `cancellation.noitc.min_days`
- `cancellation.noitc.copy_to_agent`
- `nopfa.deadline_days`
- `charges.late.max`
- `refund.method`

Each state's requirement record holds its value for that slot, the provisions it rests on, and any
interpretations it uses. That's what makes the state matrix possible, and it makes a gap visible:
an empty slot is an explicit record, never a missing file.

For each state, a slot holds one of:
- **law:** the state's own provisions, cited;
- **no statute:** a verified absence, stating how it was established. Enumerating the chapters is
  acceptable; a keyword search that found nothing is not (legal-os L8). Each gets a re-check date;
- **not yet researched:** the honest default for a new state.

**Values** (days, caps, methods) live in the requirement records. The script writes them all to
`views/values.json`, which the product code can read later. The code doesn't read it yet.

### 4.4 Interpretations

An interpretation is our reading of an unclear provision, kept as its own record (`TX-I-0007`). It
holds:
- the provision it reads;
- the reading itself;
- why;
- who decided: Tripp, or counsel with the memo cited;
- its status (`working`, `counsel-confirmed`, `superseded`).

Requirements cite interpretations; they never restate them. Counsel's own words are quoted in full
from `counsel/` (section 7).

### 4.5 Business rules

A business rule (`BR-0031`) is behaviour, not wording. It says what we do, within the law, for each
state it covers. It holds:
- the requirements it satisfies;
- its trigger kind (legal deadline / financial exposure / experience reminder);
- how it serves each of the three priorities;
- any outside constraint (e.g. NACHA);
- **decider:** Tripp, for every rule for now;
- the date decided;
- the alternatives rejected, and why.

A superseded rule is never edited. It gets `superseded_by`, and the new rule says what changed.

**Set points** (the 7/30-day unsigned-PFA window, the 5/10-day down payment, the countersignature
wait, the NOITC approval step) each get a **decision record** (`DEC-0004`). It holds:
- the legal limit the set point must stay within;
- the options, each scored against the three priorities;
- Claude's recommendation;
- Tripp's choice;
- the options rejected.

The business rule cites its decision record.

**States with no premium finance law.** legal-os's survey of 14 non-licensing states found three
tiers. Some need a license (DC, NM). Some have no act but still set cancellation steps inside their
general insurance code (Nebraska §44-522). Some are genuinely silent. So each state gets its own pass
before it's served. The **house default** (the strictest licensed state's value, per requirement
type) fills only slots verified as `no statute`. It is itself a business rule, so it carries its
reasoning.

**Governing state:** the insured's state. This is a working assumption, not yet put to counsel, and
it's recorded as open question OQ-0001.

### 4.6 Actions

**Loan actions** (`LA-0012`) are the main deliverable (section A). **Company actions** (`CA-0003`)
make up section B. Each action states:
- **what** happens, and **to whom** (insured, agent, carrier, ops);
- **when**: the trigger event and the timing;
- **which rules** it carries out;
- **where it's done:** the system and job, not a file path. For example, `ipf-servicing:
  communications-scheduler, noic pass`, or `not built: done by hand`. The "not built" list is the
  servicing build list;
- **the proof it leaves:** the system, table and field that show it happened. For example, a
  `mail_outbox` row with a mailed date, or an entry in the NLS status history. If it leaves no proof,
  that is stated, and it's a finding. The later true-up and the lender's file tests run straight off
  this field;
- **status:** `final` or `provisional`. An action resting on an unclear provision runs on the
  conservative reading and is `provisional` until its open question closes.

### 4.7 Forms (section C)

One record per form we use (`FORM-NOITC`). It holds:
- the requirements the form must satisfy;
- the current version (a file and date, held outside this repo or in `forms/`);
- for each requirement: `meets` / `doesn't meet` / `not checked`, with the line of the form that shows
  it.

Rule scope is behaviour, so the **exact wording** of a form isn't in the rules. Only whether the form
meets each requirement is.

### 4.8 Open questions

`OQ-0001…` replaces `open-questions.md`. Each one holds:
- the question;
- what depends on it;
- the conservative reading we follow meanwhile;
- who can answer it (Tripp, counsel, a regulator);
- when it was answered and by which record.

## 5. IDs and citations

- Permanent IDs, by prefix:

  | Prefix | Record |
  |---|---|
  | `<ST>-S-` | source |
  | `<ST>-P-` | provision |
  | `<ST>-Q-` | requirement |
  | `<ST>-I-` | interpretation |
  | `BR-` | business rule |
  | `DEC-` | decision record |
  | `LA-` | loan action |
  | `CA-` | company action |
  | `FORM-` | form |
  | `OQ-` | open question |

  `<ST>` is the two-letter state, or `US` for federal.
- An ID is never reused or renumbered. A withdrawn record stays, marked `withdrawn`.
- Every reference in prose is written as the ID plus the current citation: `TX-P-0412 (§651.161(b))`.
  The script fills in and refreshes the citation part, so a renumbering touches only the source
  records.

## 6. Fingerprints and "needs review"

- Every link from one record to another stores the fingerprint of what it cites, as it was when last
  read.
- When cited text or a cited record changes, its fingerprint changes, and the script lists **every
  record above it** (provisions, requirements, rules, actions) as `needs review`.
- The flag clears only when someone re-reads the record and re-stamps the link (`corpus.py stamp
  <ID>`), in a PR Tripp approves.
- So a re-fetched statute that changed one word of §651.161 shows exactly which actions need a second
  look, and nothing else.

## 7. Counsel

- `counsel/` holds counsel's advice in full, unanonymised. Every file carries the header
  **"Privileged & Confidential: attorney-client communication"**.
- Each memo records the attorney, firm, date and source document, as legal-os's file contract
  requires.
- Never write our own research into `counsel/` (legal-os L8). Our research goes in interpretations
  and runs.
- Interpretations quote counsel verbatim and cite the memo.
- Never share the repo outside the company as it stands. Sharing outside waives privilege, and
  anonymising doesn't fix that. The lender's audit gets extracts that leave counsel out.

## 8. How a change is made

1. **Claude drafts** in a branch. A claim about the law quotes the exact words it rests on.
2. **The quote check:** the script confirms that every quoted passage appears word for word in the
   cited source.
3. **The second reader:** a separate Claude pass, given only the source text and the draft, rereads
   each disposition and requirement, and lists where it disagrees.
4. **Tripp reviews** the flagged records closely, skims the rest, and merges. Merging is approval.
5. The script rebuilds the summaries, and a PR isn't finished until they're current.

**What triggers a change:**
- a new state;
- a re-fetch that changed text;
- a counsel answer;
- a decision;
- a change to how we service loans.

A developer changing servicing behaviour checks the action list for the stage they're touching
first. If the change moves an action, the corpus PR goes with it.

## 9. The script

One Python file, `tools/corpus.py`, standard library plus PyYAML. Its commands:

| Command | Does |
|---|---|
| `check` | IDs unique and well-formed; every link resolves; every provision in a held source has a disposition; every requirement slot for an active state is filled (law / no statute / not yet researched); every quote appears in its source; fingerprints current (lists `needs review`); summaries current. Exits non-zero on any failure. |
| `build` | Regenerates `views/`: the per-loan action list by stage, company actions, forms status, the state matrix, `values.json`, the open-questions list, the "not built" list, the "needs review" list, and an index. |
| `stamp <ID>` | Re-records the fingerprints of what a record cites, after someone has re-read it. |
| `cite` | Rewrites printed citations next to IDs from the source records. |
| `export-legal-os` | One-time: writes legal-os's current statute rows to `sources/` (section 11). |

The summaries in `views/` are **committed**, so they can be read on GitHub with nothing to run, and a
PR shows how a rule change moves the action list. `check` fails if they're stale.

## 10. Layout

```
SPEC.md                 this file
README.md               the entry point: how to find an answer, how to make a change
LESSONS.md              numbered rules, carried over from legal-os and extended
taxonomy.yaml           the shared list of requirement types (slots)
sources/<ST>/           verbatim law, one file per section
provisions/<ST>/        one file per chapter, a list of provisions with dispositions
requirements/<ST>/      one file per requirement
interpretations/<ST>/
rules/                  business rules
decisions/              decision records (set points and other choices)
actions/loan/  actions/company/
forms/                  form records (section C)
questions/              open questions
counsel/                privileged; full text
negative/               verified absences, with method and scope (legal-os negative_findings)
views/                  generated, committed: by-stage pages, state matrix, values.json, lists
tools/                  corpus.py; fetchers and their ground-truth tests from legal-os
ground_truth/<ST>/      fixtures for the fetcher tests; never edited by hand
licensing/<ST>/         licensing dossiers moved from legal-os
runs/                   dated research runs, as today
```

## 11. Moving over from legal-os and the earlier work

**From legal-os** (`Rstup28/bridgeline-compliance-agent`, last commit e71ac62; check the PC copy for
uncommitted work first):

| Carry over | To |
|---|---|
| Verified statute text (608 TX sections; FL, IL, GA, TN; Reg Z Part 226), from the Supabase project `bridgeline-compliance` | `sources/` via `export-legal-os` |
| Fetchers, sources registries and ground-truth tests | `tools/`, `ground_truth/` |
| `counsel_guidance/TX.md` (Pipkin, 2026-01-13, eight issues) | `counsel/`, plus one interpretation per servicing issue |
| `negative_findings/` (Arkansas) | `negative/` |
| `LESSONS.md` L1–L14 (keep the numbers) | `LESSONS.md` |
| `business_profile.md` scoping (commercial only) | `README.md` and the provision rules |
| `licensing/`, `_playbook`, and the three skills (`add-state`, `license-application`, `counsel-memo`) | `licensing/`, `.claude/skills/` |
| `outputs/` (TX crosscheck answers, counsel memo work, the 14-state survey) | `runs/`, as dated research. **Leads, not authority.** |

**Retired:** the Supabase database, the `ask`/`interpret`/`compare` commands and the MCP server.
Claude reads the files instead. Retire them once the export is checked, not before.

**From the earlier servicing work** (`obligations-work/`): Texas is re-read fresh from the source
text. The settled decisions (the settled ledger, catalogue v1, the verified statutes and rules) are
imported with their provenance, as interpretations, decision records and open questions. Catalogue v1
is a draft to check against the new records, not a source.

## 12. Build order

1. Set up the skeleton: layout, `taxonomy.yaml`, `corpus.py check`/`build`, `LESSONS.md`.
2. Export the legal-os text and bring across counsel, negatives, fetchers and licensing.
3. **Texas, all provisions dispositioned:** Ins. Code ch. 651, the parts of Fin. Code chs. 302, 303,
   306 and 342 that ch. 651 pulls in, 28 TAC ch. 25, and Prop. Code chs. 72/74 (unclaimed refunds).
   Federal sections only where an action needs them.
4. **Texas loan actions end to end**, stage by stage: origination, funding, servicing, delinquency,
   cancellation, payoff and refund. Requirements, rules (with decision records for the set points)
   and actions, each with where it's done and its proof.
5. Texas company actions (section B), then forms (section C).
6. Florida.
7. The non-licensing states, one at a time, each with its own pass.

## 13. Decisions made in the interview (2026-12-12)

| Topic | Decision |
|---|---|
| Reader | Claude first; generated pages for people |
| Home | This repo; it replaces legal-os. No pointers or PRs in the product repos yet |
| Coverage | Subsection level where the law touches us; coarse where it plainly doesn't |
| Counsel | Full text, labelled folder, never shared outside |
| Values | The corpus owns them; the code reads them later |
| No-statute states | Each state researched first. The house default (strictest licensed state, per requirement type) fills only verified-empty slots |
| Governing state | The insured's state (working assumption) |
| IDs | Permanent ID plus the printed current citation |
| Upkeep | Claude drafts, Tripp approves |
| Rule scope | Behaviour, not wording |
| Migration | Fresh read of Texas; import existing decisions with provenance; bring legal-os in |
| Interpretations | Separate records |
| Sources | Statutes and government rules only; federal only where an action needs it |
| Summaries | Committed; `check` fails if stale |
| Change ripple | Fingerprint on every link |
| Set points | One decision record each |
| Decider | Tripp, all rules |
| Code links | The system and job, or "not built" |
| Evidence | Every action names its proof |
| First slice | Texas loan actions end to end |
| Page organisation | By stage of the loan |
| Unclear provisions | Open question plus a conservative reading; dependent actions are provisional |
| AI check | Quote check plus a second reader; Tripp reviews the flagged records |

## 14. Open items

1. **Access to the legal-os database.** Supabase project `bridgeline-compliance` (ref
   `iizbqagskakupfduxqxp`) isn't visible to this session's Supabase connector. Either connect the
   account that owns it, or Tripp runs `export-legal-os` locally, or we fetch Texas fresh.
2. **Private rule sets (NACHA and similar):** a constraint inside a business rule, not a source.
   Proposed; confirm.
3. **Governing state:** to put to counsel before the first non-Texas loan.
4. **Uncommitted work in the PC copy of legal-os:** run `git status` there before retiring it.
5. **The repo's home:** Tripp's personal GitHub for now. Move it to the Crosstimbers-Capital org
   later, together with the pointers from the product repos' CLAUDE.md files.
