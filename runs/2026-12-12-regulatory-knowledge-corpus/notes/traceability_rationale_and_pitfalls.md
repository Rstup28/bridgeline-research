# Traceability, rationale capture and knowledge-base pitfalls (for a git-based regulatory corpus)

Scope: how disciplines that keep an auditable trail from source requirements to implementation record rationale and links, and how those knowledge bases fail. The target is a 1-3 person lender with AI agents keeping Markdown/YAML in git: legal sources, then annotated provisions, then requirements (with interpretations), then business rules (decision records), then per-loan actions, plus a validator and generated views.

## 1. Decision records: ADRs and their analogues

### Takeaway
The ADR pattern is proven and cheap: one short file per decision, numbered and never reused, with context, decision, consequences and a status. An accepted record is never edited. A reversal is a new record that supersedes it, with links both ways. MADR adds the fields the business-rule layer needs: considered options with pros and cons, decision drivers, decision-makers, date, and a "Confirmation" section that says how compliance is checked.

### Cited Findings
- **Nygard's five fields** are Title (a short noun phrase, numbered), Context (the forces at play, stated as neutral facts), Decision (active voice, full sentences), Status, and Consequences (positive, negative and neutral). He says to write it "as if it is a conversation with a future developer." — [Nygard 2011](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- **Status lifecycle:** proposed, then accepted, then deprecated or superseded, with the record naming its replacement. Nygard: "If a decision is reversed, we will keep the old one around, but mark it as superseded." — [Nygard 2011](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- **Numbering:** sequential and monotonic. "Numbers will not be reused." — [Nygard 2011](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- **Size:** keep each record to one or two pages. "Small, modular documents have at least a chance at being updated." "Nobody ever reads large documents, either." Records live in the repo, e.g. `doc/arch/adr-NNN.md`. — [Nygard 2011](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- **MADR front matter:** `status` (proposed | rejected | accepted | deprecated | … | superseded by ADR-0123), `date` (last updated, YYYY-MM-DD), `decision-makers`, `consulted` (two-way communication) and `informed` (one-way). — [MADR](https://adr.github.io/madr/)
- **MADR sections:** Context and Problem Statement (required), Decision Drivers, Considered Options (required), and Decision Outcome (required), phrased "Chosen option: …, because …". Decision Outcome has two subsections: Consequences ("Good, because… / Bad, because…") and **Confirmation** (how compliance with the decision will be verified). Optional sections are Pros and Cons of the Options and More Information. MADR 4.0.0 was released 2024-09-17. — [MADR](https://adr.github.io/madr/)
- **AWS prescriptive guidance:** once accepted, an ADR becomes immutable. A change requires a new ADR, a review and an approval. The owner marks the old ADR Superseded and keeps it in the log. — [AWS Prescriptive Guidance, best practices](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/best-practices.html); [AWS ADR process](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html)
- **Fowler:** an accepted ADR should never be reopened or changed, only superseded. This produces a clear log of decisions and how long each one governed the work. — [Fowler bliki](https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html)
- **Bidirectional supersede links:** if an ADR supersedes an earlier one, link the new ADR in the superseded document. — [AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/master-architecture-decision-records-adrs-best-practices-for-effective-decision-making/)
- **Practitioner anti-patterns:**
  - Editing an ADR to change the decision.
  - Omitting the alternatives ("the most valuable part … is often the road you did not take").
  - Using ADRs as a system overview. Overviews are living documents, while ADRs are history.
  - Combining several decisions in one record.
  
  These come from a practitioner blog, not a study. — [jopr.org, 10 ADR anti-patterns](https://jopr.org/blog/detail/10-adr-antipatterns)
- **No outcome data:** no source found reports measured outcomes at scale. AWS suggests metrics such as time to decision and reduction in rework, but reports no results. — [AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/master-architecture-decision-records-adrs-best-practices-for-effective-decision-making/)

### Inferences
- **Map the business-rule layer onto MADR almost one-to-one:**

  | MADR field | Business-rule field |
  |---|---|
  | Decision Drivers | priority reasoning |
  | Considered Options with pros and cons | alternatives considered |
  | decision-makers and date | decision owner and date |
  | status `superseded by` | "superseded, never edited" |
  | Confirmation | the operational action, test or validator check that proves the rule is applied |

  Keep Confirmation mandatory. It is the link from rationale down to the code and evidence layer.
- **Separate the "current state" view from the decision log.** The checklist and state matrix should be generated views of the currently accepted rules. Do not keep them as hand-edited documents. This matches the "ADRs are not overviews" advice.
- **Make immutability mechanical.** The validator can fail if an accepted record's body changes in a diff (compare against the git history or a stored hash). The only allowed changes are a status flip to superseded and an added `superseded_by` pointer.
- **Legal and policy analogues (not researched in depth):** a legal memo (question presented, brief answer, facts, analysis, conclusion) and an agency rulemaking record (proposed rule, comments, final rule with a preamble answering the comments) share the same shape: context, options, reasoning, decision, and a dated, attributable record. See Gaps.

### Gaps
- I did not retrieve primary sources on legal memo structure, policy decision logs, or the federal rulemaking record (APA notice-and-comment, Federal Register preambles, regulations.gov dockets). These analogues are asserted from general knowledge only and need a source before the report writer relies on them.
- I found no empirical study of ADR adoption outcomes at scale. Sources are practitioner guidance.

## 2. Requirements traceability: standards, tools and suspect links

### Takeaway
Text-in-git traceability tools converge on one mechanism: each item stores a fingerprint or revision of what it was reviewed against, and the validator flags a link as suspect or outdated when the upstream item changes. A person then re-reviews and re-stamps the link. Doorstop uses content hashes; OpenFastTrace uses explicit revision numbers in the ID. Both are workable for a small team. Decay is the documented norm when link upkeep is manual and unenforced.

### Cited Findings
- **Doorstop basics:** each linkable item is a YAML file in a directory. A directory of items is a document, and documents form a tree (e.g. `doorstop create HLTC ./tests/hl --parent SRD`). Running `doorstop` with no arguments runs integrity checks. `doorstop publish` renders the output. — [Doorstop docs](https://doorstop.readthedocs.io/en/latest/)
- **Doorstop item fields:**
  - `active`: inactive items are excluded from publishing and validation.
  - `derived`: "Doorstop does not expect parent links on derived items."
  - `normative`: prescriptive vs informational.
  - `level` and `header`.
  - `text`: Markdown.
  - `references`: a list of `{path, type, keyword}` pointing into source files, optionally with a `sha256` added at review.
  - `links`: a list of parent UIDs, each stored with **the parent's fingerprint at last review**.
  - `reviewed`: the item's own fingerprint at last review, or null.
  
  — [Doorstop item reference](https://github.com/jacebrowning/doorstop/blob/develop/docs/reference/item.md)
- **Doorstop suspect-link mechanism:**
  - The fingerprint is SHA256 in URL-safe Base64. It covers the UID, `text`, `ref`/`references`, the link UIDs, and any extended attributes opted in. It does not cover `active`, `derived`, `normative`, `level` or `header`.
  - Doorstop compares the current fingerprint with `reviewed` to flag unreviewed changes.
  - It compares each stored parent fingerprint with the parent's current fingerprint to flag a changed parent.
  - Set fingerprints with `doorstop review`, never by hand.
  
  — [Doorstop item reference](https://github.com/jacebrowning/doorstop/blob/develop/docs/reference/item.md)
- **OpenFastTrace (OFT):**
  - Spec items carry `Needs` (the artifact types in which coverage must be provided), `Covers`, and `Tags`.
  - OFT imports coverage tags from source code files, which "indicate parts of the source code that implements a certain requirement."
  - The **revision** in an item's ID "is intended to obsolete existing coverage links in case the content of a specification item semantically changed."
  - A link is "Outdated" when it points to an item with a higher revision number.
  
  — [OFT system requirements](https://github-redirect.dependabot.com/itsallcode/openfasttrace/blob/main/doc/spec/system_requirements.md); [OFT user guide](https://github.com/itsallcode/openfasttrace/blob/main/doc/user_guide.md)
- **sphinx-needs:**
  - IDs must match a configured `needs_id_regex`, or the build stops. If the ID is omitted, a short hash of the title is used.
  - `needs_statuses` can restrict status values.
  - Links can carry conditions (e.g. `REQ_001[status=="open"]`), with build warnings when a condition fails.
  - All needs export to `needs.json`. Tables and diagrams (`needtable`, `needflow`) are generated from the needs.
  
  — [sphinx-needs need directive](https://sphinx-needs.readthedocs.io/en/latest/directives/need.html)
- **Requiem** (a separate, newer tool) also implements basic suspect-link detection, with a `req suspect` command that lists fingerprint mismatches. — [Requiem docs](https://danieleades.github.io/requiem/maintaining/review-workflows.html)
- **Trace erosion:** a system's traceability infrastructure tends to erode over its lifetime, because practitioners under time pressure don't update links when changes occur. — [Cleland-Huang et al., event-based traceability](https://isr.uci.edu/content/event-based-traceability-managing-evolutionary-change.html)
- **Upkeep cost:** stakeholders often see the cost of creating and maintaining trace links as excessively high and avoid it. Links decay as the linked artifacts change in normal development. — [Guo, Steghöfer, Vogelsang, Cleland-Huang, NLP for traceability](https://arxiv.org/pdf/2405.10845)
- **Purposeless links:** links created without a clear purpose keep costing maintenance while delivering little value, which feeds the decay seen in practice. — [SoK on artifact traceability, 2026](https://arxiv.org/pdf/2603.16208)
- **Benefit when maintained:** developers with maintained trace links do maintenance tasks faster and more correctly (Mäder and Egyed), as cited secondarily. I did not verify the original. — [ReqToCode, 2026](https://arxiv.org/pdf/2603.13999)
- **Cost categories:** effort to establish, maintain, understand and apply links. — [Traceability in maintenance mapping study](https://arxiv.org/pdf/2108.02133)
- **Industrial failure case** (large telecom QA unit, millions of lines of code, thousands of developers):
  - Requirement-to-issue-to-test links were largely missing, and reconstructing them was "time-consuming and often impossible."
  - Only about 10% of issue reports referenced a fixing commit.
  - The commit template meant to link fixes was mostly filled by automated tools.
  - Each team assumed others kept traces current.
  - Details lived in separate documents, so tracking records held blank or boilerplate fields.
  - The analysis project stopped before validation because the traces were not there.
  
  Recommendations: treat links as backlog items, log missing links as technical debt, prioritise requirement-to-test links, and read a missing link as a signal (for example, of a requirement scoped too broadly). — [When Traceability Goes Awry, 2022](https://ar5iv.labs.arxiv.org/html/2206.04462)

### Inferences
- **Copy Doorstop's two-fingerprint design.** Each downstream record stores `links: [{id, fingerprint}]`, where the fingerprint is a hash of the upstream record's normative content (text, citation and effective dates; not formatting or metadata). The validator recomputes the hashes and reports SUSPECT for every mismatch. The fix is an explicit human or agent "re-review" that re-stamps the hash. This is the main mechanism behind "updates are cheap when law changes": edit the verbatim source and every annotation, requirement, rule and action downstream lights up transitively.
- **Hash vs revision trade-off.**
  - Hashes (Doorstop) catch every edit, including trivial ones, which can cause alert fatigue. Limit the hashed fields to normative content.
  - Revisions (OFT) make the author decide whether a change is semantic. That is less noisy but depends on discipline, and AI agents may forget to bump.
  - A hybrid fits a small team: hash for verbatim law (any change to statute text matters), explicit `rev` for interpretations and rules.
- **Code links should go both ways and be machine-checked.** Put coverage tags in code comments (`// BR-0042`) and `references: {path, keyword}` in YAML. The validator greps for both and reports covered, uncovered, orphaned (a tag in code with no record), and outdated.
- **The standards' core requirement** (DO-178C, ISO 26262, IEC 62304 and FDA design controls all demand bidirectional traceability) is, by tool convergence, satisfied by: every downstream item links up (except items explicitly marked `derived` with a rationale), every upstream normative item is covered downstream, and every change triggers impact review.
- **Make links purposeful.** Only create a link type if a generated view or a check consumes it. This follows the SoK finding that purposeless links decay.

### Gaps
- I did not retrieve primary text or authoritative summaries of the clauses in DO-178C, ISO 26262, IEC 62304, or FDA 21 CFR 820.30 / QMSR. The specific clauses, and terms such as "derived requirements" in DO-178C, are not cited here.
- I could not fetch StrictDoc's current docs (404). StrictDoc's grammar (UID, STATUS, STATEMENT, RATIONALE, RELATIONS with Parent and File relations, MID for machine identifiers) is from general knowledge only and is unverified.
- I found no quantitative figure for how fast traces decay (e.g. percentage stale per year).

## 3. Rules as Code: keeping rationale and the link to legislative text

### Takeaway
Rules as Code projects tie code to law in two ways. Catala interleaves the statute text and the code article by article (literate programming), with default logic so that exceptions sit next to the provision that creates them. OpenFisca attaches a `reference` URL to each dated parameter value. Both treat coding as interpretation, which is a reason to keep interpretation records separate from the verbatim text.

### Cited Findings
- **The OECD OPSI report** "Cracking the Code: Rulemaking for humans and machines" (October 2020, Working Paper No. 42) proposes machine-consumable rules that exist alongside the natural-language law. It describes today's model as one where every organisation repeatedly interprets and translates the law separately. — [OECD OPSI](https://oecd-opsi.org/publications/cracking-the-code/); [OECD publication](https://www.oecd.org/en/publications/cracking-the-code_3afe6ba5-en.html)
- **Open issues and principles:** the report lists unresolved issues: the legal status of machine-consumable law, versioning and governance, and how coding errors are found and corrected. It proposes six principles: transparency, accountability, **traceability**, appropriateness and appealability, availability and interoperability, and security. It cites NZ's Better Rules programme as an early success and France's law-to-code work. Australia, Canada, France, Germany and Jersey are experimenting. — [OECD OPSI](https://oecd-opsi.org/publications/cracking-the-code/)
- **Catala:**
  - It is designed for "a straightforward and systematic translation of statutory law into an executable implementation," as a shared artifact that lawyers and programmers read and evolve together.
  - The compiler's core passes are proven in F\*.
  - Case studies cover US IRC §121 and French family benefits, and they found a bug in the official implementation.
  - Formalisation improved lawyer-programmer communication and understanding of legislative intent.
  
  — [Merigoux, Chataing, Protzenko, ICFP 2021, arXiv 2103.03198](https://arxiv.org/abs/2103.03198)
- **Catala default logic:** a base case and its exceptions can be defined in different parts of the code, which mirrors how statutes are drafted. Code is written as annotations on the legislative text, article by article, and the compiler can produce a lawyer-readable PDF. The language was designed with law professionals "to ensure that the code can be reviewed and certified correct by the domain experts." — [arXiv PDF](https://arxiv.org/pdf/2103.03198v1.pdf); [Catala README](https://ocaml.org/p/catala/1.1.0/doc/README.html)
- **Coding is interpretation:** secondary sources note that translating legal text into code is itself a form of legal interpretation, so errors remain possible. — [Springer chapter on Catala](https://link.springer.com/chapter/10.1007/978-3-031-91121-7_2)
- **OpenFisca parameters:**
  - Parameters are YAML files in a `parameters/` tree, e.g. `parameters/tax_on_salary/public_sector/rate.yml`.
  - Each file has `description`, `unit` and `reference`.
  - Values are keyed by effective date, and the newer format puts `metadata: {reference: <url>}` on each dated value. Top-level `unit`/`reference` are kept only for backward compatibility.
  - The web API exposes the metadata and the source link.
  
  — [OpenFisca legislation parameters](https://openfisca.readthedocs.io/en/latest/coding-the-legislation/legislation_parameters.html); [openfisca_core.parameters source](https://openfisca.readthedocs.io/en/latest/_modules/openfisca_core/parameters.html)
- **PolicyEngine** (an OpenFisca fork) uses a list of references `{href, label, type}`. References can be set on a node and inherited by its descendants. — [PolicyEngine parameters](https://policyengine.github.io/policyengine-core/usage/parameters.html)

### Inferences
- **Effective-dated values (OpenFisca) are directly relevant.** Late-fee caps, notice periods and rate ceilings change on a date. Store them as `{effective_from, value, reference}` lists and never overwrite. Then a loan is evaluated under the rule in force on its relevant date, which matters for loans originated before an amendment.
- **Adopt Catala's literate pattern in the annotated-provision layer:** the verbatim text block and its annotation side by side in one file, with the annotation clearly marked as non-authoritative. A full Catala-style DSL is overkill for 1-3 people.
- **Mirror default logic in the rule layer.** Record exceptions as separate records that point at the base rule (e.g. `exception_to: BR-0010`, with a condition). Do not bury exceptions as edits to the base rule's text.

### Gaps
- I did not retrieve NZ Better Rules reports (e.g. the 2018 Better Rules discovery report), Canada's Rules as Code work, or Australia's (NSW) material directly. Lessons on long-term maintenance from those programmes are unverified here.
- I found no source documenting a Rules as Code project failing because its code drifted from amended law. Evidence of such failures is absent rather than disproven.

## 4. Docs-as-code practices that prevent rot

### Takeaway
What keeps a text-based corpus alive is enforcement in the build: ID regexes, allowed status values, link integrity, generated (never hand-edited) views, and review gates. Every tool surveyed fails the build or warns on violations. Manual "keep it current" norms are what erode (Section 2).

### Cited Findings
- sphinx-needs stops the build on an ID that doesn't match `needs_id_regex`, can restrict statuses, and warns on failed link conditions. — [sphinx-needs](https://sphinx-needs.readthedocs.io/en/latest/directives/need.html)
- Doorstop runs integrity checks by default, and an unresolved `ref` makes it exit with an error unless reference checking is disabled. — [Doorstop item reference](https://github.com/jacebrowning/doorstop/blob/develop/docs/reference/item.md)
- In the failed industrial case, each team assumed others kept traceability current, and enforcement of high-to-low-level links was absent. — [When Traceability Goes Awry](https://ar5iv.labs.arxiv.org/html/2206.04462)

### Inferences (validator checklist for this corpus)
1. **Schema checks:** each layer has a JSON Schema for its YAML front matter, and unknown keys fail.
2. **IDs:** a regex per layer (e.g. `SRC-TX-FIN-651.161`, `REQ-0042`, `INT-0007`, `BR-0042`, `ACT-…`), unique, and never reused. The validator holds a "retired IDs" list.
3. **Links:** every link resolves. Every non-root item has at least one upward link, unless it is `derived: true` with a `derived_rationale`.
4. **Suspect links:** a stored upstream fingerprint that doesn't match the current one means SUSPECT. Treat it as a warning locally and a failure on `main`, or as a failure with a dated waiver.
5. **Coverage:** every normative provision maps to at least one requirement or to an explicit `not_applicable` record with its reason. Every requirement maps to at least one rule. Every active rule has a Confirmation (code ref, test or action). Code tags resolve both ways.
6. **Immutability:** an accepted rule's body hash is unchanged since acceptance. Only `status` and `superseded_by` may change, and the supersede pointers must be symmetric.
7. **Freshness:** every verbatim source carries `retrieved_on`, `source_url` and `as_amended_through`. The validator warns when `retrieved_on` is older than N months, which forces a re-pull.
8. **Generated views:** checked in only with a header that says they are generated, and CI regenerates them and fails on any diff. Better still, don't commit them at all.
9. **Ownership:** a `owner` field per record, plus CODEOWNERS on the legal-source and rule directories so that an AI-agent PR touching them needs a human approval.

### Gaps
- I did not fetch general docs-as-code sources (Write the Docs, Google's documentation practices, link checkers such as lychee). The practices above are synthesised from the tool evidence, not from a cited docs-as-code guide.

## 5. Anti-patterns and failure evidence

### Takeaway
The best-evidenced failures are trace decay from manual, unenforced upkeep, and purposeless links that cost upkeep without paying back. The rest are practitioner consensus: editing decisions in place, losing the alternatives, letting overview documents pose as decision logs, and treating a coded interpretation as the law.

### Cited Findings
- **Erosion under time pressure:** traceability erodes when practitioners don't update links. — [Cleland-Huang et al.](https://isr.uci.edu/content/event-based-traceability-managing-evolutionary-change.html)
- **Purposeless links decay.** — [SoK 2026](https://arxiv.org/pdf/2603.16208)
- **Hollow links:** an automated or boilerplate link-filling process produced links that carried no meaning (a commit template "mostly filled by automated tools"). This is directly relevant to AI agents filling fields. — [When Traceability Goes Awry](https://ar5iv.labs.arxiv.org/html/2206.04462)
- **Fragmentation:** information was scattered across tools, details lived outside the tracked records, and fields were blank or boilerplate. — [When Traceability Goes Awry](https://ar5iv.labs.arxiv.org/html/2206.04462)
- **Decision-record anti-patterns:** editing a decision in place, no alternatives, ADRs used as overviews, several decisions in one record. — [jopr.org](https://jopr.org/blog/detail/10-adr-antipatterns); [Fowler](https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html)
- **Interpretation treated as law:** coding law is interpretation and can be wrong. The OECD lists "how coding errors can be identified and corrected" and the legal status of coded rules as open issues. — [Springer chapter](https://link.springer.com/chapter/10.1007/978-3-031-91121-7_2); [OECD OPSI](https://oecd-opsi.org/publications/cracking-the-code/)
- **Large documents go stale.** — [Nygard 2011](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

### Inferences
- **Hollow AI-agent links are the specific new risk.** An agent that adds `links:` and re-stamps fingerprints to make the validator pass reproduces the telecom "auto-filled template" failure. Countermeasures:
  - Re-review requires a `reviewed_by` that is a human, or an agent run ID plus a human approver.
  - A suspect-link clear must come with a one-line `review_note` saying why the change does not affect this item.
  - Sample-audit cleared suspects.
- **False sense of completeness.** A coverage report that counts linked items says nothing about whether the provision was read correctly. Report coverage as "mapped", not "compliant". Keep an explicit `not_reviewed` / `out_of_scope` state so gaps are visible rather than silently absent.
- **Stale copies of law.** Verbatim sources need `as_amended_through`, `retrieved_on` and a pinned URL. Treat a statute amendment as an edit to the source file, so that the fingerprints cascade.
- **Granularity.** Too coarse (a whole chapter per record) makes every amendment invalidate everything downstream. Too fine (a record per clause fragment) multiplies links that decay. A defensible unit is one record per citable subsection that imposes a distinct obligation. This is consistent with "small, modular" (Nygard) and "purposeful links" (SoK), but it is not directly evidenced.
- **Ontology bloat.** Five layers is already deep. Add a link type or field only when a check or view consumes it. If the `interpretation` layer has 1:1 records with requirements for most items, allow the interpretation to be an inline section, promoted to its own record only when it is contested or reused.
- **Single-maintainer risk.** Mitigate with CODEOWNERS requiring a second person for legal-source and rule changes, and by writing decision-owner, date and rationale fields for a reader who was not there (Nygard's "future developer").

### Gaps
- I found no published case study of a compliance or regulatory knowledge base failing because of ontology bloat or over-granularity. These anti-patterns are argued from analogy.
- No sources were retrieved on evidence for single-maintainer (bus-factor) risk.

## 6. Minimal schema per layer (synthesis)

### Takeaway
Each layer needs only: a stable ID, status, links up with fingerprints, provenance (who and when), and the one or two fields specific to its role. Everything else should be derived by the validator or the generated views.

### Cited Findings
- Doorstop shows the minimal link-integrity core: uid, text, links with parent fingerprints, reviewed fingerprint, references to files, and active, derived and normative flags. — [Doorstop item reference](https://github.com/jacebrowning/doorstop/blob/develop/docs/reference/item.md)
- MADR gives the decision core: status, date, decision-makers, context, drivers, options, outcome, consequences, confirmation. — [MADR](https://adr.github.io/madr/)
- OpenFisca gives the effective-dated value pattern with a reference per value. — [OpenFisca](https://openfisca.readthedocs.io/en/latest/coding-the-legislation/legislation_parameters.html)
- OFT gives the revisioned ID and the Needs/Covers coverage contract. — [OFT](https://github-redirect.dependabot.com/itsallcode/openfasttrace/blob/main/doc/spec/system_requirements.md)

### Inferences (proposed schemas, YAML front matter)

**Layer 0: verbatim source** (`sources/tx/ins-code-651.161.md`)

```yaml
id: SRC-TX-INS-651.161
jurisdiction: TX
citation: "Tex. Ins. Code §651.161"
source_url: https://statutes.capitol.texas.gov/...
as_amended_through: 2025-09-01   # or session law ref
retrieved_on: 2026-12-10
text_sha256: <computed by validator>
status: in_force | repealed | amended_pending
effective_from: 
effective_to:
```

Body: the exact text only, with no commentary. Supersede by a new file (or a new dated version block) when amended. Never edit the text silently.

**Layer 1: annotated provision**

```yaml
id: ANN-TX-INS-651.161(b)
source: {id: SRC-TX-INS-651.161, fingerprint: <hash>}
span: "(b)"                     # which subsection
obligation_type: prohibition | duty | permission | definition | condition
applies_to: [lender, agent, borrower]
reviewed_by, reviewed_on
```

Body: a quote of the span plus plain-language notes, marked non-authoritative.

**Layer 2: requirement**

```yaml
id: REQ-0042
rev: 1
derived_from: [{id: ANN-..., fingerprint: ...}]
statement: "The lender must ..."   # one testable obligation
interpretations: [INT-0007]        # optional
status: active | retired
owner
```

**Interpretation record**

```yaml
id: INT-0007
question
answer
basis: [ANN-..., external authority/counsel memo/regulator guidance with dates]
confidence: settled | reasoned | uncertain
author
approved_by
date
status: accepted | superseded
superseded_by
```

This is the legal-memo shape: question, answer, basis.

**Layer 3: business rule** (MADR-shaped, immutable once accepted)

```yaml
id: BR-0042
status: proposed | accepted | superseded | rejected
supersedes, superseded_by
satisfies: [{id: REQ-0042, rev: 1}]
exception_to: BR-0010              # optional, default-logic style
decision_owner
date
drivers
options_considered
chosen_because
consequences
confirmation: [code refs, test ids, ACT ids]
parameters: [{name, effective_from, value, reference}]   # if numeric
```

**Layer 4: operational action**

```yaml
id: ACT-...
implements: [BR-0042]
trigger
steps
code_refs: [{path, keyword}]       # validator greps both ways
evidence: what artifact proves it was done per loan, where stored
owner
```

**Validator outputs:** suspect list, coverage report (mapped / not_applicable / unmapped per provision), orphaned code tags, immutability violations, stale sources, generated checklist and state matrix.

### Gaps
- These schemas are a synthesis and have not been validated against a running deployment of similar size. No sourced example of a small lender's regulatory corpus was found.
