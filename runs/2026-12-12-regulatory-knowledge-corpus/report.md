# Fingerprint the law, supersede the decisions, gate the AI

The proposed architecture is close to best practice and should be built, with about a dozen changes. Its core is a verbatim, hashed source layer; a disposition for every provision; interpretations kept apart from requirements; business rules that are superseded and never edited; and a validator with generated views. That core matches what US examiners expect a compliance program to show and what text-in-git traceability tools have converged on. The changes that matter most are these. Keep legal dates strictly separate from retrieval dates. Give every provision a permanent opaque ID beside its changeable citation. Make every link store a fingerprint of what it was reviewed against, so that a statute amendment marks every dependent record "suspect" by machine rather than by memory. Treat legal compliance as a hard constraint, not the top item in a priority list. Model each state's value with qualifiers (day basis, anchor event, recipients, commercial vs personal) and three explicitly different kinds of "empty". Resolve a *set* of possibly governing states per loan. Build the AI controls around deterministic ingestion, mechanically checked verbatim spans, a blind verifier from a different model family, and a counsel-labelled gold set. The reason is that frontier models are strong at spotting obligations but weakest on exactly the fields a premium finance lender lives by: deadlines, the bearer of a duty, and the exact subsection. Skip Akoma Ntoso and LegalRuleML as formats, skip reasoners and graph or vector databases, and skip enterprise GRC software. Borrow their naming, dating and metadata ideas as YAML fields instead. What will decide whether the corpus survives is not the schema. It is whether the build enforces link upkeep, because unenforced traceability decays in every documented case.

## The proposal already passes the examiner's test, which is proportional

No US manual uses the phrase "obligations register", but every one requires the substance. The OCC's Compliance Management Systems booklet says "management should have a process to identify laws and regulations applicable to the bank's activities". It wants changes evaluated and implemented "across affected lines of business", and the formality of change management "should be commensurate with the bank's size, complexity, and risk profile" ([OCC CMS booklet](https://occ.gov/publications-and-resources/publications/comptrollers-handbook/files/compliance-mgmt-systems/pub-ch-compliance-management-systems.pdf)). The CFPB's compliance management module defines a CMS as how an institution establishes its compliance responsibilities, builds them into business processes, reviews operations, and "takes corrective action and updates tools, systems, and materials as necessary" ([CFPB CMR](https://files.consumerfinance.gov/f/documents/201706_cfpb_compliance-management-review_supervision-and-examination-manual.pdf)). Neither manual governs a commercial premium finance lender. They are, however, the bar that warehouse diligence teams, auditors and state examiners mentally borrow. Their proportionality language is the legitimate argument that a two-to-three-person company needs a process that leaves evidence, not enterprise tooling. The CFPB even accepts that a small, low-risk institution may have only one of monitoring and audit.

Two passages bear directly on a company whose rules live in code. The CFPB tells examiners that "if compliance procedures are embedded in automated tools", they should check whether those tools were reviewed before implementation and approved for their purpose ([CFPB CMR](https://files.consumerfinance.gov/f/documents/201706_cfpb_compliance-management-review_supervision-and-examination-manual.pdf)). The OCC expects a bank to include "systems and applications in its change management processes to re-test results when regulatory changes occur" ([OCC CMS booklet](https://occ.gov/publications-and-resources/publications/comptrollers-handbook/files/compliance-mgmt-systems/pub-ch-compliance-management-systems.pdf)). The proposed chain from source to provision, requirement, rule, action and code reference is exactly what turns code into examinable evidence. It does so only if each rule records which code and tests enforce it, and if a change to the law forces a re-test. The FFIEC rating scale separates the top rating ("anticipates and responds promptly") from the second ("responds timely and adequately") ([Federal Register 2016-27226](https://www.govinfo.gov/content/pkg/FR-2016-11-14/html/2016-27226.htm)). The difference is horizon scanning: watching bills during session rather than waiting for codification.

Mature GRC platforms show the same layered shape as the proposal. ServiceNow runs authority documents to citations to control objectives (the hub, many-to-many with citations) to policies and controls. Archer harmonizes overlapping requirements into "control standards" so that one control is "tested once" and satisfies many laws ([ServiceNow community data model](https://www.servicenow.com/community/grc-articles/policy-and-compliance-management-architecture-and-data-model/ta-p/3605503); [Archer RCM guide](https://www.archerirm.com/post/what-is-regulatory-change-management-the-definitive-guide)). The proposal's shared cross-state requirement taxonomy plays the role of that hub. That is the right instinct: it stops a Florida notice rule and a Texas notice rule becoming two unrelated piles of logic. Practitioner register templates also endorse the "eliminate negative space" goal. They keep not-applicable rows "because auditors and regulators ask about laws judged out of scope", each with the reason and the date decided ([obligations register template](https://nhimg.org/compliance-obligations-register-template)).

Public warehouse-lender diligence material barely mentions compliance documentation. It concentrates on loan tapes, a data dictionary that "define[s] every field, value and status", eligibility criteria and loan-level document testing ([PeerSense diligence checklist](https://peersense.com/warehouse-lender-diligence-checklist)). After Tricolor, commentators expect tighter field exams with loan-level testing ([RSM](https://rsmus.com/insights/industries/financial-services/tricolors-bankruptcy-wake-up-call-investment-oversight.html)). The practical implication is that the corpus has to answer, for any sampled loan, which obligations applied, which actions they produced and where the evidence sits. It also has to back the facility's "compliance with laws" and licensing representations, which is why the credit facility belongs in the corpus as a source type.

## Twelve changes turn a sound design into a durable one

The table summarizes the verdict on each part of the proposal. The paragraphs after it explain the changes that are not self-evident.

| Proposal element | Verdict | Change or addition |
|---|---|---|
| Verbatim sources with retrieval date, effective date, hash | Keep | Separate `retrieved_on` from every legal date. Use two hashes (raw bytes, normalized text) plus a hash per provision. Add a `prospective` status and honest authority labels |
| Provision segmentation with stable citation IDs | Change | Use dual IDs: a permanent opaque `id` plus a changeable `cite` and `former_cites`. Segment at the subsection that carries an independent rule |
| A disposition for every provision | Keep, extend | Add `permission/exception`, `penalty`, `procedural`. Keep modality, bearer and beneficiary as separate fields. Give `unclear` a typed reason. Allow one provision to yield several obligations. Add a `not_reviewed` state so gaps are visible |
| Review status drafted / verified / counsel-confirmed | Keep, harden | Status regresses automatically when the source hash or the record changes. Separate legal sign-off from operational sign-off |
| Plain-language requirements, interpretations as separate records | Keep, relax | Keep interpretations inline by default. Promote one to its own record only when it is contested, reused or counsel-written |
| Business rules with priority reasoning, alternatives, owner, supersession | Keep | Make legal compliance a constraint, not priority #1. Add a mandatory `confirmation` field, `exception_to`, and effective-dated parameters |
| Loan-level actions with code references and evidence | Keep, extend | Record on the loan the rule id and version that produced each action. Resolve rules as of the event date. Make code tags two-way and repo-qualified |
| Cross-state taxonomy with "no statute; house default" | Keep, sharpen | Distinguish three empty states. Add value qualifiers. Treat licensing and usury as their own requirement types. Resolve a set of governing states per loan |
| Change impact via source diffs | Keep, mechanize | Store a fingerprint on each link (Doorstop-style suspect links). Add a change-record lifecycle |
| Open-questions register | Keep | Tie each question to the records it blocks. Route `unclear` provisions to it automatically |
| Markdown/YAML in git, validator, generated views | Keep | Never hand-edit or commit views. CODEOWNERS on sources and rules. Retired-ID list |
| AI drafts, second agent verifies, humans sign off | Keep, harden | Deterministic ingestion. Mechanically checked spans. A blind verifier from a different model family. A counsel gold set. Disagreements go to a human, not to auto-repair |

**Dates and identity.** The most common error in home-grown corpora is letting a fetch date stand in for an effective date. USLM goes further and warns that even its own version periods "may not correspond to an effective date or repeal date" ([USLM User Guide](https://usc-cdn.house.gov/download/resources/USLM-User-Guide.pdf)). Each provision version therefore needs `enacted`, `in_force_from`, `in_force_to`, an `applies_to` note for transition rules such as "agreements entered into on or after", a status, and an `amended_by` list. Retrieval metadata lives on the snapshot, not the provision. Both USLM and Akoma Ntoso solve renumbering the same way. USLM's `@id` "should have no relation to the number that is subject to renumbering" while `@temporalId` is recomputed from the current numbering. Akoma Ntoso's wId "never changes" while its eId tracks the current number ([USLM User Guide](https://usc-cdn.house.gov/download/resources/USLM-User-Guide.pdf); [OASIS AKN naming convention](https://docs.oasis-open.org/legaldocml/akn-nc/v1.0/os/akn-nc-v1.0-os.html)). Texas and Florida rarely renumber, so a citation-based ID would mostly work. The opaque ID is cheap insurance for the counsel memos, code comments and loan records that must survive the rare case.

**Authority labels and history.** Texas and Florida differ in a way the source layer must record. The Texas statutes site says only that it is "current through" a given session and offers no history ([Texas statutes information](http://statutes.capitol.texas.gov/information/)). Your own hash-stamped snapshots will therefore be the only practical Texas point-in-time record, backed by enrolled bills and the Texas Register. Florida adopts an official edition each year. Material enacted after that edition is only prima facie evidence, and the enrolled act "will prevail in the event of a conflict" ([Florida Statutes Preface](https://www.leg.state.fl.us/Statutes/Preface14.pdf)). A Florida snapshot should therefore record both its edition year and any newer session-law citation. flrules.org keeps the full history of rule text from 2006 onward ([UF Law guide](https://guides.law.ufl.edu/floridaadminlaw/rules)). Enrolled but not yet effective text should enter the corpus as `status: prospective`, following legislation.gov.uk's `/prospective` view ([legislation.gov.uk URIs](https://www.legislation.gov.uk/developer/uris)). That way rules can be written before the effective date, which is what "anticipate" means in rating terms.

**Dispositions need a few more values and three separate role fields.** Every mature obligation scheme separates regulative norms (duties), constitutive norms (definitions) and penalties. It also notes that rights and powers "must first be interpreted" into obligations before they become requirements ([Abualhaija, Ceci and Briand](https://arxiv.org/pdf/2311.13871)). LegalRuleML separates a weak permission (nothing forbids it) from a strong permission (an explicit carve-out from a duty). It also names a Bearer and an AuxiliaryParty ([LegalRuleML Core Spec](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/legalruleml-core-spec-v1.0.html)). Two consequences follow. First, add `permission_or_exception` and `penalty` dispositions, because a carve-out changes how another provision reads and a penalty links to the norm it sanctions. Second, record `modality` (must, must not, may), `bearer` and `beneficiary` as fields separate from the disposition. "Third-party duty affecting us" then becomes a duty whose bearer is the insurer or the agent and whose beneficiary is the lender. One example is Texas §651.161's requirement that an insurer give third-party notice "on or before the second business day" after receiving a cancellation notice ([Tex. Ins. Code 651.161](https://texas.public.law/statutes/tex._ins._code_section_651.161)). The De Jure extraction work explains why rule type gets special scrutiny: "misclassifying an obligation as a permission silently inverts compliance semantics" ([De Jure, arXiv 2604.02276](https://arxiv.org/pdf/2604.02276)). One provision often carries several duties, so allow one provision to many obligation records while keeping one disposition summary per provision. That keeps coverage a clean closed-world count.

**"Unclear" must carry a typed reason.** Massey and colleagues found that 17 trained readers identified about 33 ambiguities in 104 lines of HIPAA-related text, but reached only "fair agreement (ICC: 0.316)" on them. Their six-type taxonomy (lexical, syntactic, semantic, vagueness, incompleteness, referential) covered 97.5% of what was found ([Massey et al. RE14](https://www.cc.gatech.edu/~aianton/assets/2014_re14_ambiguity.pdf)). Their related work concludes that non-lawyers reliably *flag* where expertise is needed but cannot resolve it. So `unclear` should carry one of those reason codes, open a question in the register automatically, and be resolved by counsel. It should never be resolved by agents voting. Two agents agreeing on an ambiguity is not evidence that either is right.

**Make the priority order a constraint ordering.** The proposed order (legal and financial protection, then agency experience, then insured experience) merges two different things. The legal floor is not something any business rule may trade away. It defines the set of permissible options. Financial protection, meaning the facility covenants, eligibility criteria and loss avoidance, is a genuine business priority, though some of it is contractual and so also a floor. The cleaner design is this. Every rule must satisfy all linked requirements, and the validator checks that it cites them. Within the compliant space, decision drivers are ranked: facility and credit protection, then agency experience, then insured experience. A rule that picks a stricter house value than the law, such as a longer cure period, records that choice as a driver, not as law. This also keeps "house default" rules honest in states with no statute. Those defaults are policy choices made for enforceability and insurer cooperation. They are not legal requirements, and the record should say so.

**Business rules should follow MADR closely, including its Confirmation section.** MADR's required sections are context and problem, considered options, and decision outcome ("Chosen option: …, because …"). Its front matter holds status, date and decision-makers. Its Confirmation subsection states how compliance with the decision will be verified ([MADR](https://adr.github.io/madr/)). Nygard's rule ("If a decision is reversed, we will keep the old one around, but mark it as superseded") and AWS's guidance that an accepted record is immutable both match the proposal ([Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions); [AWS Prescriptive Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/best-practices.html)). Make `confirmation` mandatory, because it is the hinge between rationale and evidence. It should name the code path, the test and the per-loan action. Borrow two more ideas. From Catala's default logic, record exceptions as separate records pointing at the base rule (`exception_to:`) rather than as edits to it ([Catala, arXiv 2103.03198](https://arxiv.org/abs/2103.03198)). From OpenFisca, store numeric parameters as effective-dated values, each with its own `reference`, because "It is recommended to add legislative references for every value" ([OpenFisca parameters](https://openfisca.org/doc/coding-the-legislation/legislation_parameters.html)). A late-charge cap amended next September then never rewrites the history of a loan originated this March.

**Interpretations as records should be the exception.** The traceability evidence warns that links nobody consumes cost upkeep and then decay ([SoK on artifact traceability](https://arxiv.org/pdf/2603.16208)). If almost every requirement has exactly one interpretation, a separate interpretation layer doubles the link count for nothing. Keep the plain-language reading inline in the requirement. Promote it to an `INT-` record, in the legal-memo shape of question, answer, basis and confidence, when it is contested, shared by several requirements, written or confirmed by counsel, or a reading of something the statute leaves silent. Counsel memos stay where the proposal puts them: as sources, cited by interpretations.

**Code references must cross repositories.** The company's rules live in three codebases. The Texas agent-signing threshold under Tex. Ins. Code §651.151(b) is enforced in the portal, while servicing notices and payment returns live in two sibling repositories, and some logic, such as the policy-number usability rule, is deliberately mirrored between them. A `code_refs` entry therefore needs `repo`, `path` and a keyword tag. The validator should grep all three repositories both ways: a rule with no tag in code is uncovered, and a tag in code with no rule is orphaned. OpenFastTrace's coverage tags embedded in source files are the model ([OpenFastTrace user guide](https://github.com/itsallcode/openfasttrace/blob/main/doc/user_guide.md)).

**Add the records an examiner asks for that the proposal lacks.** The OCC's change-management exam procedure asks to see "project management tracking records, applicable committee meeting minutes, adopted policies and procedures related to the change, and monitoring or audit reports" ([OCC CMS booklet](https://occ.gov/publications-and-resources/publications/comptrollers-handbook/files/compliance-mgmt-systems/pub-ch-compliance-management-systems.pdf)). Three record types are needed beyond the proposal. A **change record** carries an incoming change from detection to closure. An **issue record** captures a found breach or control gap, with its root cause. A **determination record** captures negative findings such as "this state has no premium finance act". Each determination states the question asked, the sources and search terms checked as of a date, the conclusion, who decided, and a re-check trigger.

## Multi-state rules need three kinds of empty and a set of governing states

The cross-state taxonomy is the strongest idea in the proposal, and tax engines and Rules-as-Code projects confirm the pattern. A fixed, global requirement type carries values keyed by jurisdiction and effective date, with a citation on every value and a default layer that jurisdictions override ([OpenFisca parameters](https://openfisca.org/doc/coding-the-legislation/legislation_parameters.html); [Avalara Tax Research](https://www.avalara.com:443/us/en/products/avalara-tax-research.html)). The values of the requirement types already diverge materially across three states. Florida's notice of intent to cancel requires "not less than 10 days' written notice" to the insured. The insurer must return the unpaid balance "within 30 days of the cancellation date", and the lender must refund any overpayment within 15 days ([Fla. Stat. 627.848](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0600-0699/0627/Sections/0627.848.html)). Texas measures cure as "not earlier than the 10th day after the date the notice is mailed" ([Tex. Ins. Code 651.161](https://texas.public.law/statutes/tex._ins._code_section_651.161)). Pennsylvania requires 15 days, a 60-day insurer return and a 10-day lender refund ([PA Act 224 of 1984](https://www.legis.state.pa.us/WU01/LI/LI/US/HTM/1984/0/0224..HTM)). Florida caps the service charge at $12 per $100 per year plus a $20 additional charge, and requires a Rule of 78ths refund or better on prepayment ([Fla. Stat. 627.840](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0600-0699/0627/Sections/0627.840.html)). Pennsylvania lets the parties set rates for commercial policies.

A number alone is not enough to encode these, which is the key schema lesson. A day count needs a `day_basis` (calendar or business) and an `anchor_event` (mailing, receipt, cancellation date). A notice needs a `recipients` list (insured, agent, insurer, a mortgagee via the insurer). A cap needs `applies_to` (commercial, personal or both) and a `de_minimis` field for rules such as "refunds under $1 need not be paid". Each state cell also needs one of three distinct statuses, because surveys keep apart "the statute answers this", "a statute exists but is silent on this point" and "there is no statute". Leaving a cell empty conflates all three with "nobody looked". The validator should require that every pair of (state in footprint × requirement type) resolves to exactly one row for any date. It should also refuse any `no_statute` row that lacks a determination record showing the search.

Three cautions apply to the roughly twelve states without a premium finance act. First, no source in this research names those states authoritatively. Each must be checked against its insurance and banking codes, its insurance department and NMLS, and must not be filled in from memory. Second, some statutes reach out-of-state lenders. Pennsylvania treats a solicitation "forwarded to and received in Pennsylvania by a resident of Pennsylvania" as doing business in the Commonwealth ([PA Act 224](https://www.legis.state.pa.us/WU01/LI/LI/US/HTM/1984/0/0224..HTM)). Licensing is therefore its own requirement type, independent of the contract's choice of law. Third, a state with no premium finance act still has usury law, UCC Article 9 and contract law. The state row should carry a commercial usury cap and a note on whether insurers in that state honour cancellation under the agreement's power of attorney, even where `premium_finance_act: none`.

No court decision found squarely decides which state's premium finance act governs a multistate agreement. General doctrine gives a working answer. Florida courts honour a choice-of-law clause in an interstate commercial loan where usury is implicated and the chosen state has a substantial connection ([Justia, Fla. 1981](https://law.justia.com/cases/florida/supreme-court/1981/53490-0.html)). New York refused a Virginia clause on a 34% loan as contrary to its criminal-usury policy ([Samson Lending v. Greenfield](https://nycourts.gov/reporter/3dseries/2023/2023_23267.htm)). Regulatory statutes keyed to residents or solicitation probably apply whatever the contract says. A 2011 New York opinion held that its insurer-side cancellation rules bind only authorized insurers, so the mechanics can differ for surplus lines policies ([NY DFS OGC Op. 11-08-02](https://www.dfs.ny.gov/insurance/ogco2011/rg110802.htm)). The engine should therefore capture connecting factors as loan facts: the insured's principal place of business, the notice address, where the agreement was solicited and signed, the location of the risk, the state of issue, the surplus lines home state, and the agent's state. From those it should resolve the set of states that could reach the loan, and apply the stricter value per requirement type, recording why. This rule is a design proposal that counsel must confirm. It is not settled law.

## Borrow the ideas from legal-informatics standards, not their formats

The working precedents, Catala and the DC Code in git, both keep verbatim law and its interpretation side by side in plain text under version control. Neither needed XML legal standards to be useful ([Catala GitHub](https://github.com/catalalang/catala); [Route Fifty on the DC Code](https://route-fifty.com/management/2018/12/dc-code-meets-open-government-on-github/303406)). LegalRuleML became an OASIS Standard in 2021, but every documented use found is academic ([OASIS announcement](https://www.oasis-open.org/?p=7617)). At a few thousand provisions, a person reading annotated text beats a defeasible-logic engine.

| Standard or practice | Adopt as-is | Borrow the idea in YAML | Skip at this scale |
|---|---|---|---|
| Akoma Ntoso / USLM | Dual identifiers (permanent id + recomputed cite); jurisdiction-first citation slug | FRBR split of work, dated expression and file; `amended_by` list (passive modifications); lifecycle events | XML authoring, schemas, resolvers, active-modification modelling, portion-range IRIs |
| legislation.gov.uk | `@YYYY-MM-DD` point-in-time suffix | `prospective` status; a `consolidation_lag` flag when your copy is behind | URI machinery, content negotiation |
| ELI | — | Adoption vs entry-into-force dates; "partially in force" status | RDF ontology, triple store |
| LegalRuleML | — | `modality`, `bearer`, `beneficiary`, `authority`, `jurisdiction`, `overrides`/`overridden_by`, applicability periods | XML rules, defeasible reasoners |
| OpenFisca | Effective-dated parameter values, each with a reference | Inherited references on parent nodes | The simulation engine |
| Catala | — | Literate layout: verbatim text and annotation in one file; exceptions as separate records | The DSL and compiler |
| Doorstop / OpenFastTrace / sphinx-needs | Parent fingerprints on links; suspect-link detection; ID regexes; coverage tags in code | `derived` items with a rationale; `needs`/`covers` coverage contract | Tool lock-in; any of them can be reimplemented in a 300-line validator |
| MADR | Front matter and sections, including Confirmation | — | — |
| ISO 37301 | — | Obligations include voluntary ones (facility, house policy); keep them current | Certification |
| Enterprise GRC (ServiceNow, Archer) | — | Control objective as a many-to-many hub; applicability recorded, never deleted | The platforms |
| Retrieval | Exact ID lookup and graph walk over typed links, filtered by jurisdiction and date first | Hybrid lexical plus dense search for discovery only | Dedicated graph or vector database; Postgres full-text search plus a vector column is ample |

Retrieval deserves one note because agents will query the corpus constantly. Stanford's study of commercial legal AI tools found hallucination on 17–33% of queries. It traced failures to naive retrieval and to "inapplicable authority": the wrong jurisdiction, statute or superseded law ([Magesh et al.](https://arxiv.org/html/2405.20362v1)). Flat chunk retrieval of precise legal spans is poor; one 2026 study reports a baseline precision@1 of 6.64% ([StrucChunk](https://arxiv.org/pdf/2610.26313)). The structured corpus is itself the retrieval index. The order is: look up the ID, filter by state and effective date, expand to definitions, cross-references and exceptions, and only then run text search. Every answer must show the verbatim text, and any cited ID that was not in the retrieved set is stripped.

## A minimal schema for each layer

Each record needs only a stable ID, a status, upward links with fingerprints, provenance, and the one or two fields specific to its role. The validator computes everything else. The sketches below are YAML front matter. Markdown bodies hold verbatim text or prose reasoning. Fields marked `# computed` are written by tooling, never by hand or by an agent.

```yaml
# Layer 1 — source snapshot (sources/us-tx/stat/ins/651/2025-09-01/)
id: SRC-TX-STAT-INS-651@2025-09-01
type: statute | admin_rule | federal | program_rule | facility | own_form | counsel_memo | guidance
jurisdiction: us-tx            # or counterparty: <facility lender>
title: "Tex. Ins. Code ch. 651"
publisher: Texas Legislative Council (statutes site)
official: false                # honest authority label
edition: null                  # FL: edition year; plus session_law when newer
as_amended_through: "89th Leg., 2nd C.S. (2025)"
source_url: https://statutes.capitol.texas.gov/...
retrieved_on: 2026-12-10       # never a legal date
sha256_raw: …                  # computed: bytes as fetched
sha256_text: …                 # computed: normalized text (NFC, whitespace, quotes, banners stripped)
watch_keys: ["Ins. Code ch. 651", "28 TAC ch. 25"]
privileged: false              # true for counsel memos: excluded from exports
```

```yaml
# Layer 2 — provision (one per citable subsection carrying an independent rule)
id: PRV-01J…                   # opaque, permanent, never reused
cite: "Tex. Ins. Code § 651.161(b)"   # current citation, may change
former_cites: []
source: SRC-TX-STAT-INS-651@2025-09-01
text_sha256: …                 # computed, per provision
versions: [{in_force_from: 2005-04-01, in_force_to: null, status: in_force, amended_by: []}]
disposition: loan_obligation | company_obligation | form_constraint | pricing_constraint |
             third_party_duty | permission_or_exception | penalty | procedural | definition |
             not_applicable | unclear | not_reviewed
na_reason: null                # code: bearer_is_insurer | consumer_only | life_only | other_entity …
unclear_reason: null           # lexical | syntactic | semantic | vague | incomplete | referential | conflicting_ref
obligations:                   # 0..n frames; every field quotes a verbatim span
  - modality: must | must_not | may
    bearer: lender | insurer | agent | insured | commissioner
    beneficiary: insured
    action: {value: "…", span: "…"}
    trigger: {value: "…", span: "…"}
    deadline: {value: "…", span: "…"} # or "none_in_text"; never inferred
    exceptions: [PRV-…]
refs: [{to: PRV-…, type: cites | subject_to | notwithstanding | defines | refines | conflicts}]
uses_terms: [PRV-…]            # definition provisions
tags: [noi, cancellation]
review: {status: drafted | verified | counsel_confirmed, against_text_sha256: …,
         drafted_by: {agent, model, prompt_rev}, verified_by: …, confirmed_by: …, confirmed_on: …}
```

```yaml
# Layer 3 — requirement (one testable obligation; one cell of the cross-state taxonomy)
id: REQ-NOI_CURE_PERIOD-TX
requirement_type: NOI_CURE_PERIOD   # global taxonomy key, e.g. LICENSE_REQUIRED, LATE_CHARGE_CAP,
                                    # INSURER_RETURN_DAYS, LENDER_REFUND_DAYS, REFUND_METHOD, USURY_CAP_COMMERCIAL
jurisdiction: us-tx
cell_status: statute_value | statute_silent | no_statute   # the three kinds of empty
statement: "The lender must give the insured at least until the 10th day after mailing to cure before cancelling."
values: [{effective_from: 2005-04-01, value: 10, unit: days, day_basis: calendar,
          anchor_event: noi_mailed, recipients: [insured, agent], applies_to: both, de_minimis: null}]
derived_from: [{id: PRV-01J…, fingerprint: …}]   # fingerprint = provision text_sha256 at review
determination: null            # DET-… required when cell_status is no_statute
interpretation: inline | INT-…
rev: 1
status: active | retired
owner: compliance
```

```yaml
# Interpretation (only when contested, reused, counsel-written, or reading silence)
id: INT-0007
question: "Does §651.161's cure period run from mailing or from receipt?"
answer: "…"
basis: [{id: PRV-…, fingerprint: …}, {id: SRC-…counsel-memo…}]
confidence: settled | reasoned | uncertain
author: …; approved_by: …; date: …
status: accepted | superseded; superseded_by: null
```

```yaml
# Layer 4 — business rule (MADR-shaped; body immutable once accepted)
id: BR-0042
status: proposed | accepted | superseded | rejected
supersedes: null; superseded_by: null
satisfies: [{id: REQ-NOI_CURE_PERIOD-TX, rev: 1}, {id: REQ-NOI_CURE_PERIOD-FL, rev: 1}]
legal_floor_met: true          # validator: every satisfied requirement cited
exception_to: null
decision_owner: …; decided_on: …; consulted: [counsel]
drivers: [facility_eligibility, agency_experience, insured_experience]   # ranked, within compliant options
options_considered: [{option, pros, cons}]
chosen_because: "…"
parameters: [{name: noi_cure_days, effective_from: 2026-01-01, value: 12, reference: REQ-…}]
confirmation:
  code_refs: [{repo: ipf-servicing, path: …, tag: "BR-0042"}]
  tests: [{repo: …, name: …}]
  actions: [ACT-…]
```

```yaml
# Layer 5 — loan-level action (generated into the checklist)
id: ACT-NOI-SEND
implements: [BR-0042]
lifecycle_stage: delinquency
trigger: "installment unpaid at T+N"
applies_when: {states_resolved: any, policy: admitted | surplus_lines | any}
steps: ["…"]
automated: true
code_refs: [{repo, path, tag}]
evidence: {artifact: mail_outbox row + PDF, location: …, retention: …}
owner: servicing
# on each loan, persisted at execution: {action_id, rule_id, rule_status_at_time, parameters_used, as_of_date, states_resolved}
```

```yaml
# Supporting records
DET-…   # determination: question, sources_checked [{url, as_of, search_terms}], conclusion, decided_by, recheck_trigger
CHG-…   # change: detected → triaged (incl. "not relevant", kept) → assessed (affected IDs, effective date) →
        #   in_implementation (code, tests, forms, SOPs, training, broker/insured comms) → implemented (PRs) → verified (post-effective-date loan sample) → closed
Q-…     # open question: question, raised_by, blocks [IDs], owner, due, resolution → INT-… or DET-…
ISS-…   # issue: what failed, loans affected, root cause, isolated|systemic, remediation, linked CHG-/BR-
```

The provision layer allows one provision to many obligation frames, and every provision carries exactly one disposition summary. "Every provision has a disposition" is therefore a countable claim. The requirement layer is the cross-state hub. Rules point at requirements, never directly at provisions, so one rule can satisfy the Texas and Florida cells together, as Archer's "test once, satisfy many" intends.

## AI drafts, a different AI attacks, a named human signs

The evidence supports AI drafting, provided it is controlled for the specific places models fail. On EU legislation, frontier models detected information-provision requirements at an F1 of about 0.92–0.95 and filled entity slots at 0.96–0.97. Deadlines, however, came in at only 0.886 (recall 0.844), and a small model's deadline recall was 0.496 ([Piskorski and Skotarczak, EMNLP 2025](https://aclanthology.org/anthology-files/pdf/emnlp/2025.emnlp-industry.102.pdf)). The BLT benchmark found that the typical error is an adjacent subsection, such as §5217(b) cited instead of (c). Accuracy collapsed with context length, and models sometimes returned unamended text when asked for amended text. The authors call LLMs "more like sloppy paralegals" ([Blair-Stanek et al.](https://arxiv.org/html/2311.09693v3)). Answering from memory is the dangerous mode: hallucination rates on verifiable federal case questions ran from 58% to 88%, and models "do not always know" when they are wrong ([Dahl et al.](https://arxiv.org/abs/2401.01301v2)). LLM judges favour their own outputs and those of the same model family ([arXiv 2504.03846](https://arxiv.org/html/2504.03846v3)). The 2026 De Jure pipeline reported perfect non-hallucination scores, but every number in it was judged by an LLM with no human gold data ([De Jure](https://arxiv.org/pdf/2604.02276)). So a self-verifying loop is not evidence of correctness.

The workflow follows from those failure modes. **Ingestion is deterministic.** A parser, not a model, turns the official text into provision records with IDs, verbatim text, parent and child links and hashes. No agent ever writes an ID, a citation or a word of law. **The drafting agent sees one provision per call,** with its chapter's definitions and every provision it references attached. It emits schema-constrained output in which each field quotes a verbatim span, it may answer `unclear` with a typed reason, and it is told never to infer a deadline. "None in text" is a valid value, and a computed deadline belongs in a requirement as an interpretation. **Mechanical checks run before any model verifies.** Each span must be an exact substring of that provision. Enum values must be valid. Every cross-reference phrase a regex finds ("except as provided in", "subject to", "notwithstanding") must be linked or flagged. Every provision in the enumerated chapter must have a record. **The verifier is a different model family where feasible,** sees only the text and the draft, never the drafter's reasoning, and is prompted adversarially to find the error. It checks field by field, in a fixed order: definitions first (a fabricated definition "silently corrupts" downstream rules, per De Jure), then bearer and modality, then trigger, deadline, exceptions and applicability. **Auto-repair is allowed only for formatting.** Any disagreement on bearer, modality, deadline or applicability goes to a human, because that disagreement is the signal you want a person to see.

**A gold set calibrates the agents.** Counsel annotates 50–100 Texas provisions spanning every disposition, including hard negatives such as insurer-only and agent-only duties, which look like lender duties. Drafter and verifier accuracy are measured per field, and the set is re-run whenever the model or prompt changes. This matches NIST AI 600-1's call to record model versions, data provenance and who provides oversight, and to monitor "particularly for confabulation" after deployment ([NIST AI 600-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)). No study gives an optimal gold-set size; the 50–100 figure is a judgment.

Sign-off is scoped and named. `verified` requires a clean mechanical pass plus verifier agreement, or a human resolution. `counsel_confirmed` is required, by a named person on a dated record, for every provision with a loan, company, form, pricing or third-party disposition, every `unclear`, every licensing determination and every `no_statute` cell. Definitions and routine not-applicable records may stop at `verified`. A random sample of them, weighted toward not-applicable, must be re-reviewed by a human each cycle, because silent false negatives hide in "does not apply". Counsel confirms the legal reading. Operations separately confirms the mapping to systems and actions. Status regresses automatically: when a provision's text hash changes, or a confirmed field is edited, the record returns to `drafted`, and every downstream link becomes suspect. The audit trail is append-only, recording field, value, span, actor (agent with model ID and prompt revision, or human), source hash, time and decision.

The newest risk is the hollow link. In a documented industrial failure, a commit template meant to link fixes to requirements was "mostly filled by automated tools". Each team assumed the others kept traces current, and the analysis project stopped because the traces were not there ([When Traceability Goes Awry](https://ar5iv.labs.arxiv.org/html/2206.04462)). An agent that re-stamps fingerprints to make the validator pass reproduces that failure exactly. Clearing a suspect link should therefore require a one-line `review_note` explaining why the upstream change does not affect this record, plus a human approver on the PR. CODEOWNERS on the source, requirement and rule directories should block any agent-authored change from merging without human review. Cleared suspects should be sample-audited. The CFPB's expectation that automated compliance tools are reviewed and approved before use applies to the agents themselves: keep a short register of which models and prompts draft and verify, approved by the accountable owner.

## Fingerprints, not discipline, keep the corpus alive

Traceability decays whenever upkeep is manual. Practitioners under time pressure don't update links ([Cleland-Huang et al.](https://isr.uci.edu/content/event-based-traceability-managing-evolutionary-change.html)), and stakeholders see link maintenance as too costly and avoid it ([Guo et al.](https://arxiv.org/pdf/2405.10845)). The tools that work make the build enforce it. Doorstop stores, on each link, the parent's fingerprint at last review. It compares that with the parent's current fingerprint and flags the link as suspect until someone re-reviews it ([Doorstop item reference](https://github.com/jacebrowning/doorstop/blob/develop/docs/reference/item.md)). OpenFastTrace achieves the same with a revision number that marks older coverage links "Outdated" ([OpenFastTrace](https://github-redirect.dependabot.com/itsallcode/openfasttrace/blob/main/doc/spec/system_requirements.md)). A hybrid suits this corpus. Use a hash for verbatim law, where any textual change matters. Use an explicit `rev` for requirements and interpretations, where the author judges whether a change is semantic. Hashing a rule's prose would generate alert fatigue. This is the mechanism that makes "logic never has to be re-derived" true. A statute amendment is an edit to a source file. The provision hash changes, and the validator marks every requirement, rule, action, code tag and open loan cohort below it, transitively. The re-review covers only that list, not the whole corpus.

The validator should fail the build on the following. Unknown keys or invalid enums. An ID that breaks its layer's pattern or appears on the retired list. A dangling link. A non-root record with no upward link, unless it is marked `derived` with a rationale. A provision without a disposition. A requirement taxonomy cell that does not resolve to exactly one row per state and date. A `no_statute` cell without a determination. An active rule without a confirmation. A code tag with no record, or an active rule with no tag. A change to an accepted rule's body, where only status and supersede pointers may change and those pointers must be symmetric. A generated view that differs from its regeneration. It should warn, and fail on `main` unless a dated waiver exists, on suspect links and on sources whose `retrieved_on` is older than their review interval. The generated views are the checklist by lifecycle stage, the state-by-requirement matrix with each cell's provenance, a coverage report, the open-question list and a suspect list. Report coverage as "mapped", never as "compliant". A linked provision proves it was considered, not that it was read correctly.

Monitoring follows the legislative calendars. Texas regular sessions are biennial. MyTLO bill and subject alerts are free, but "email alerts are removed prior to the prefiling period for each regular session", so they must be re-created every session. The Secretary of State emails proposed and adopted rule notices per agency from the weekly Texas Register ([TLO help](https://www.legis.texas.gov/tloDocs/webHelp/Accessing_Alerts.htm); [Texas Register subscription](https://www.sos.texas.gov/texreg/subinfo.shtml)). Florida sessions are annual. The watch keys are Fla. Stat. ch. 627 Part XV and rule chapters 69O-136 and 69O-196 on flrules.org; 69O-136.050 was amended effective 31 March 2025 ([flrules 69O-136.050](https://www.flrules.org/gateway/RuleNo.asp?ID=69O-136.050)). Open States tracks bills, not codified statutes, so it serves only as a change radar that triggers a re-fetch ([Open States API](https://docs.openstates.org/api-v3/)). The cheapest Texas signal is the statutes site's "current through" marker: when it moves, re-fetch and re-hash. The roughly twelve non-regulating states need a session-calendar check for new premium finance bills. No good monitoring source was found for them, so each determination record carries a re-check date instead.

The human cadence can be light and still defensible. Once a month, run a horizon scan and triage every detected item into a change record, keeping the "not relevant" outcomes. Run the gold set whenever a model or prompt changes. Each quarter, write a one-page report covering records reviewed, records overdue, open questions, open issues and changes closed; this is the management information the OCC expects the board to see. Each year, the owner re-verifies every row past its interval, the monitoring plan is refreshed (the OCC wants it "updated at least annually"), and the owner signs a dated attestation pinned to a corpus commit. That gives an auditor a point-in-time artifact. Practitioner templates add a review of affected rows within 30 days of a significant event and an annual sample audit by someone independent ([obligations register template](https://nhimg.org/compliance-obligations-register-template)). At this size, the annual outside counsel review can serve as the independent audit. Entering a new state is a change record of its own: enumerate the chapters, run the pipeline, fill every taxonomy cell, and confirm licensing before the first loan.

## Decisions to settle in the interview and the spec review

These are the questions the evidence does not settle. Each one changes the schema or the workload.

| # | Decision | Options and the recommendation to test |
|---|---|---|
| 1 | Segmentation unit | Subsection (recommended), split to paragraph only for lists of separate duties or numbers. Confirm on Texas ch. 651 and 28 TAC ch. 25 before scaling |
| 2 | Opaque ID format | ULID vs a short sequential `PRV-TX-0041`. Is the human-readable citation enough for search? |
| 3 | Scope of the first enumeration | All of ch. 651 and the premium finance rules, or only the subchapters that touch commercial lending? Every excluded part still needs a disposition |
| 4 | Is the interpretation layer inline by default? | Recommend inline, promoted only when contested, reused or counsel-written. Settle the promotion test |
| 5 | Priority order as constraint | Confirm that legal compliance is a floor. Which facility covenants are also floors and which are drivers? |
| 6 | Governing-state rule | Insured's state for regulatory duties, contract choice of law for general contract questions, stricter-of where several apply. Needs counsel; decide which connecting factors the portal must capture as loan facts |
| 7 | House default policy for no-statute states | Strictest commonly seen value vs Texas as the house standard vs per-type choice. Each needs its own business rule and rationale |
| 8 | Fingerprint vs revision per layer | Hash law and provisions; `rev` for requirements and rules. Agree what counts as a semantic change |
| 9 | Counsel-confirmation scope and budget | Which dispositions require counsel? Is counsel confirmation per record or per batch memo? How fast must it be before a state goes live? |
| 10 | Verifier independence | A different model family vs the same family with an adversarial prompt. Gold-set size and pass thresholds per field |
| 11 | Where loan-level provenance lives | Corpus IDs stamped into portal and servicing tables (rule id, version, parameters, as-of date, resolved states) vs a separate evidence store. This touches the schema in three repositories |
| 12 | Code-tag convention across three repos | Comment tag format; whether mirrored logic (for example, logic shared between portal and servicing) gets one rule with two tags or two rules |
| 13 | Validator strictness on `main` | Which checks fail, and which warn with a dated waiver. Who may grant a waiver |
| 14 | Credit facility and own forms as sources | Same pipeline as statutes, or a lighter one? How amendments to the facility trigger change records |
| 15 | Privilege | Counsel memos in git: a private submodule, or excluded from generated views and agent context, so that privilege is not waived by circulation |
| 16 | Generated views committed or built | Recommend built in CI, not committed. Decide where the ops team reads the checklist |

## Conclusion

The design question is less "which schema" than "which links are load-bearing". Every link type the validator does not consume will decay, and every link it does consume becomes the mechanism for cheap change. The few that earn their keep are provision to requirement (with a text fingerprint), requirement to rule, rule to code tag and test, and loan to the rule version that acted on it. Everything else can stay prose until a check needs it. That reframes "logic never has to be re-derived": the logic is captured once, and the corpus tells you exactly which parts are now suspect, so only those are re-derived.

The AI evidence points the same way. Models are good enough to do the reading at the provision level, and bad in predictable places: deadlines, the bearer of a duty, adjacent subsections, amended text, and anything answered from memory. The controls are cheap because they are mechanical, and the scarce resource, counsel's attention, goes to the records that carry legal risk: every unclear provision, every licensing and no-statute determination, and every duty that becomes a deadline on a loan. Build Texas end to end on that discipline, including one full amendment drill, before Florida. Florida's richer published history and annual sessions will then test whether the change machinery works at the faster pace.
