# Obligation extraction and AI annotation of statutes and rules

Scope: annotation schemas for obligations in statutes/regulations, guideline and agreement practice, 2024-2026 evidence on LLM extraction and legal hallucination, verification controls, retrieval design, and human sign-off. Written for a small US premium finance lender building a provision-level Texas (then Florida) corpus with AI-drafted, AI-verified, human/counsel-confirmed annotations. Older (pre-2023) work is labelled as such.

## 1. Obligation extraction schemes: what fields the literature and standards use

### Takeaway
Every mature scheme converges on the same core frame: provision ID and verbatim span, deontic type (obligation / prohibition / permission-right / definition / penalty), bearer (who must act), auxiliary party or beneficiary (who it is owed to or who must act so the right can be exercised), action and object, condition/trigger, constraint/method, exception, deadline/frequency, cross-references and sanction. The schema should also separate regulative norms (duties) from constitutive norms (definitions), and should record when a provision is in force.

### Cited Findings
- **LegalRuleML, OASIS Standard, 2021.** Defines Obligation as "a Deontic Specification for a state, an act, or a course of action to which a Bearer is legally bound." Not fulfilling it is a Violation. Prohibition is the mirror image: the violation occurs when the act is done. — [LegalRuleML Core Spec v1.0](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/legalruleml-core-spec-v1.0.html)
- **LegalRuleML: Permission.** A Permission is where "the Bearer has no Obligation or Prohibition to the contrary." The standard separates weak permission (no contrary duty exists) from strong permission (an explicit exception to a duty). A Right gives the Bearer a permission and implies obligations on an AuxiliaryParty. — [LegalRuleML](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/legalruleml-core-spec-v1.0.html)
- **LegalRuleML: roles.** Bearer is the role a deontic specification is "primarily aimed at." AuxiliaryParty is a party the specification relates to without being its primary target. Reparation links a PenaltyStatement to the prescriptive statement it sanctions. — [LegalRuleML](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/legalruleml-core-spec-v1.0.html)
- **LegalRuleML: provenance and time.** LegalSource is the endorsed text a rule is anchored to. Rules map to sources many-to-many through "Associations" (isomorphism). Temporal status covers entry into force, efficacy and applicability. Jurisdiction and Authority are first-class. Defeasibility is supported: an Override expresses that one rule takes precedence over another. — [LegalRuleML](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/legalruleml-core-spec-v1.0.html)
- **Abualhaija, Ceci and Briand, Univ. Luxembourg, 2024 book chapter.** Norm types are (a) regulative norms (obligations and prohibitions), (b) constitutive norms (definitions, which carry no deontic content) and (c) penalties (a sanction attached to a breach). Rights and powers "must first be interpreted, i.e., translated into corresponding obligations or prohibitions" before they become requirements. — [arXiv 2311.13871](https://arxiv.org/pdf/2311.13871)
- **Same chapter: scope.** It recommends representing norms "applicable at one specific point in time in a specific jurisdiction," because temporal versioning and regulatory change management add a lot of complexity. — [arXiv 2311.13871](https://arxiv.org/pdf/2311.13871)
- **Same chapter: semantic-role extraction rules.** Its rule-based extraction (from earlier Luxembourg work, pre-2023) uses these roles: Action (root verb), Actor (subject), Object, Condition (markers such as "if", "once", "in case of"), Constraint (markers such as "without", "in accordance with", "unless") and Beneficiary. — [arXiv 2311.13871](https://arxiv.org/pdf/2311.13871)
- **Sleimi, Sannier et al., Univ. Luxembourg (RE 2018; Empirical Software Engineering 2021; pre-2023).** They built a harmonized conceptual model of semantic legal metadata for legal requirements analysis, plus NLP extraction rules. On Luxembourgish legislation, precision was 97.2% and 82.4% and recall was 94.9% and 92.4% across two case studies. — [arXiv 2001.11245](https://arxiv.org/abs/2001.11245); [RE18 paper](https://orbilu.uni.lu/bitstream/10993/36228/1/SSSBD_RE18.pdf)
- **Breaux and Antón, semantic parameterization of the HIPAA Privacy Rule (2005-2008; pre-2023).** The method starts from statements expressing rights, permissions or obligations. "Rights are activities that people or systems are permitted to do while obligations are activities that people and systems must do." It was validated on HIPAA, with extensions for data-access requirements. — [NCSU TR-2005-31](https://techrep.csc.ncsu.edu/2005/TR-2005-31.pdf); [IEEE TSE 2008 HIPAA](https://www.cc.gatech.edu/~aianton/assets/2008_ieeetse_hipaa.pdf); [Kiyavitskaya et al. ASE07](https://www.cs.cmu.edu/~breaux/publications/nkiyavitskaya-ase07.pdf)
- **Maxwell, Antón and Swire, cross-reference taxonomy (Requirements Engineering 17(2), 2012; pre-2023).** They analyzed every external cross-reference in the HIPAA Privacy Rule, GLBA and the GLBA Financial Privacy Rule, classifying each by whether it introduces a conflicting requirement, introduces a conflicting definition, or refines an existing requirement. They found five sets of conflicting compliance requirements. Later work by Sannier et al. automated the classification of cross-references by semantic intent at about 84% F-measure. — [Springer DOI 10.1007/s00766-012-0152-5](https://unpaywall.org/10.1007%2FS00766-012-0152-5); [RE-2011 bib](https://bibtex.github.io/RE-2011-MaxwellAS.html)
- **De Jure (Vanguard, arXiv April 2026).** Each "rule unit" carries an identifier, rule type, summary label, citation, and a nine-field decomposition: action, action object, method, conditions, constraints, exceptions, penalties, purpose and **verbatim source span**. Definitions are extracted separately (term, text, scope, cross-references). The prompt "returns null for non-actionable sections" to prevent "rule set inflation." — [arXiv 2604.02276](https://arxiv.org/pdf/2604.02276)
- **De Jure: why rule type matters.** Rule-type accuracy is critical because "misclassifying an obligation as a permission silently inverts compliance semantics." — [arXiv 2604.02276](https://arxiv.org/pdf/2604.02276)
- **Piskorski and Skotarczak, EU Publications Office, EMNLP 2025 Industry.** Their information-provision-requirement scheme has slots for providing entity, target entity(ies), deadline and frequency. Deadline and frequency values are normalized where possible, and the task covers reporting, notification, certification, record keeping and data retention. — [ACL Anthology 2025.emnlp-industry.102](https://aclanthology.org/anthology-files/pdf/emnlp/2025.emnlp-industry.102.pdf)
- **ObliQA / RIRAG (2024-2025).** 27,869 questions built from 40 ADGM financial-regulation documents (640,000 words). A good answer must "cover all relevant obligations without contradictions." The RePASs metric scores answers without a reference answer. The questions were generated by GPT-4 Turbo and filtered with NLI. — [arXiv 2409.05677](https://arxiv.org/html/2409.05677v2); [RIRAG-2025 overview](https://aclanthology.org/2025.regnlp-1.1.pdf)

### Inferences
- The proposed dispositions map cleanly onto these standards:
  - loan-level obligation and company obligation are both regulative obligations, split by the object or occasion of the duty;
  - form constraint and pricing constraint are regulative norms with a specific object;
  - definition is a constitutive norm;
  - third-party duty that affects us is an obligation where we are the AuxiliaryParty or beneficiary, not the Bearer;
  - permissions and rights should be a separate disposition, because a strong permission (an exception carve-out) changes how another obligation reads;
  - penalties and sanctions should be their own disposition, linked to the norm they sanction.
- Fields to add beyond those listed in the brief:
  - **modality** (must / must not / may), kept separate from disposition;
  - **bearer** and **beneficiary/counterparty** as two fields, not one "actor" field;
  - **exceptions**, with links to the provisions that create them;
  - **cross-references**, typed as refines / defines / conflicts / incorporates;
  - **sanction link**;
  - **effective-from / effective-to** and source version;
  - **verbatim span offsets**.
  - De Jure and LegalRuleML both treat the verbatim span as mandatory.
- Treat "not applicable" as a positive, reasoned disposition with a reason code (e.g., wrong license type, consumer-only, life insurance only, a different entity type such as insurance companies or agents). De Jure's "null for non-actionable" is a weaker version that loses the reason.
- A single provision can yield several rule units, as in De Jure's one-section-to-many-rules design. The corpus should allow 1:N between provision and obligation records, with the provision still carrying a disposition summary, so that no provision has zero records (needed for coverage, see Section 2).

### Gaps
- I could not read the LegalRuleML element-level XML details or the full Sleimi metadata type list in this pass. Only the conceptual definitions above were verified.
- I found no public annotation scheme specific to state insurance or premium-finance statutes.
- GDPR obligation datasets and COLIEE were not examined in detail. COLIEE is a statute-retrieval and entailment task on Japanese Civil Code articles, which is less directly relevant to obligation framing.
- Wyner and Peters' work was not retrieved.

## 2. Annotation guidelines, agreement, ambiguity and coverage

### Takeaway
Agreement on whether a text carries a duty, and on who bears it, can be high (κ ≈ 0.8) with written guidelines. Agreement on ambiguity and interpretation is low even among trained people. Guidelines should therefore force explicit "unclear" handling with a typed reason, and route those items to counsel rather than seeking consensus. Coverage should be measured provision by provision against the full enumerated text, not against what was extracted.

### Cited Findings
- **Piskorski and Skotarczak, 2025.** Two annotators with written guidelines labelled each fragment for whether it is an information-provision requirement, reaching Cohen's κ = 0.81. Slot coverage was lower for some slots: among positive instances, the share containing providing entities, target entities and deadlines was 91.8%, 86.9% and 67.2% respectively. Deadlines are often absent from the text. — [EMNLP 2025 Industry](https://aclanthology.org/anthology-files/pdf/emnlp/2025.emnlp-industry.102.pdf)
- **Massey, Rutledge, Antón and Swire, RE 2014 (pre-2023).** Their six-type taxonomy of ambiguity in legal text:
  - lexical: a word or phrase with multiple valid meanings;
  - syntactic: multiple valid grammatical parses;
  - semantic: more than one interpretation in context;
  - vagueness: borderline or relative cases;
  - incompleteness: "too little detail to convey a specific or needed meaning";
  - referential: an unclear reference.
  
  — [Massey et al. RE14](https://www.cc.gatech.edu/~aianton/assets/2014_re14_ambiguity.pdf)
- **Same study: prevalence and agreement.** 17 technologists and policy analysts found on average 33.47 ambiguities in 104 lines of HIPAA/HITECH-related legal text in 50 minutes. The taxonomy covered 97.5% of the ambiguities found. Agreement was weak: "fair agreement (ICC: 0.316)" in one measure, and ICC 0.141 by number and 0.201 by type on intentional ambiguities. Participants "did not … achieve a strong level of agreement on the exact number and type of ambiguity." — [Massey et al. RE14](https://www.cc.gatech.edu/~aianton/assets/2014_re14_ambiguity.pdf)
- **Massey et al., 2015 strategy paper (pre-2023).** Engineers are likely to be good at *identifying* the parts of legal texts that need supplemental expertise, but resolving them requires that expertise. — [Search summary of Massey et al. strategy work](https://repository.gatech.edu/entities/publication/7dbc7cba-814a-46a8-b291-f75497a78dd5)
- **Abualhaija et al., 2024: precision vs recall.** Whether to favor precision or recall depends on review effort and the consequence of missing a breach. "Unlike the typical tendency in RE to favor recall, precision takes precedence in the context of regulatory compliance" (in their compliance-checking setting, where false alarms cost analyst time). — [arXiv 2311.13871](https://arxiv.org/pdf/2311.13871)
- **Same chapter: open challenges.** Multiple regulations, external cross-references and temporal applicability are named as open challenges. Existing solutions treat each regulation separately. — [arXiv 2311.13871](https://arxiv.org/pdf/2311.13871)

### Inferences
- **Write the guidelines as a decision tree with worked examples from TX statutes.** The steps:
  1. Is this regulative, constitutive, penalty or procedural/administrative?
  2. Who is the bearer, using our license/entity type?
  3. Does it bind us directly, through our forms, or through a third party?
  4. Is there a trigger, deadline or exception?
  5. Does it apply to us? If not, give a typed reason.
  
  Keep a living "hard cases" log with adjudicated answers, and fold it back into the guidelines and the agent prompts.
- **Measure agreement on the decisions that drive compliance**: disposition, bearer, modality and deadline. Use the draft agent vs. the verifier agent, and periodically a human vs. the agent on a sample. Do not measure agreement on free-text summaries.
- **Make "unclear" a first-class state** with a Massey-type reason (vague / incomplete / referential / conflicting cross-reference). Unclear items go to counsel, and the decision is recorded with the counsel-confirmed status. Low human agreement on ambiguity means AI agreement on it is not evidence of correctness.
- **Coverage should be a closed-world check**:
  - enumerate every provision ID in the chapter or rule set from the official source (Texas Insurance Code ch. 651 and the TDI/OCCC rules in 7 TAC as applicable; Florida ch. 627 Part XV);
  - require exactly one disposition record per provision;
  - report counts by status (drafted / verified / counsel-confirmed / unclear).
  
  This is the analogue of De Jure's metadata "completeness" criterion, and it is the only way to detect silent omissions.
- **Deadlines are the slot most often missing from the text itself** (only 67.2% of positives contain one). The schema should distinguish "no deadline stated" from "deadline not extracted," and agents must be told never to infer a deadline.

### Gaps
- I found no published inter-annotator agreement for full obligation frames (bearer + condition + exception) on US state statutes.
- The κ above is for a narrower EU information-provision task.
- I found no published coverage metric standard for regulatory corpora beyond the per-provision enumeration practice inferred here.

## 3. LLMs for statute annotation and legal extraction (2023-2026 evidence)

### Takeaway
Current frontier LLMs are strong at detecting obligation-bearing text and at filling the entity slots (F1 ≈ 0.92-0.97). They are weaker on deadlines and temporal details, and they slip on exact citation and line positions (adjacent-subsection errors), longer contexts, amended text and cross-references. Legal hallucination is common when models answer from memory, and still material (17-33%) in commercial RAG tools. Judge-and-repair loops improve scores, but judge-scored "zero hallucination" is not independent evidence.

### Cited Findings
- **Piskorski and Skotarczak, EMNLP 2025 Industry (EU acquis).**
  - Detection F1: Claude-3.5-Sonnet 0.920 to 0.949 depending on setup; GPT-4o 0.934.
  - Classical ML was competitive (0.927 F1), and Legal-RoBERTa reached 0.90.
  - Slot extraction (GPT-4o, exact match): providing entity F1 0.956, target 0.970, frequency 0.930, but **deadline only 0.886 (recall 0.844)**.
  - Small models were much worse on deadlines: Llama-3.2-3B deadline recall 0.496.
  - Knowledge-based approaches beat small LLMs, and a hybrid of knowledge base plus LLM did best on some slots.
  
  — [EMNLP 2025 Industry](https://aclanthology.org/anthology-files/pdf/emnlp/2025.emnlp-industry.102.pdf)
- **Blair-Stanek et al., BLT, NLLP 2024 (arXiv 2311.09693v3).** Results on basic legal-text handling:
  - Lookup accuracy: GPT-4 82%, GPT-4o 88%, Claude-3.5 96% on text-to-citation; 78% / 84% / 80% on citation-to-text.
  - On synthetic statute sections, GPT-4 was 88% (text-to-citation) and 97% (citation-to-text), and 90% at finding where a term is defined.
  - A typical error cited §5217(b) instead of (c). Most errors are off-by-one, adjacent units.
  - Accuracy collapses with length: GPT-4-turbo averaged 19.7% at 128k tokens; GPT-4o 50.1%.
  - Models sometimes returned unamended text when asked for amended text (GPT-4-turbo 4.4%).
  - Fine-tuning reached 98-100%.
  - The authors call LLMs "more like sloppy paralegals."
  
  — [arXiv 2311.09693](https://arxiv.org/html/2311.09693v3)
- **Blair-Stanek, Holzenberger and Van Durme, ICAIL 2023.** GPT-3 did poorly on simple questions about synthetic statutes it could not have memorized, and it often drew on the wrong part of the statute. — [arXiv 2302.06100](https://arxiv.org/pdf/2302.06100)
- **Dahl, Magesh, Suzgun and Ho, "Large Legal Fictions," Journal of Legal Analysis 2024.**
  - Hallucination rates of 58% (ChatGPT-4) to 88% (Llama 2) on verifiable questions about federal cases, answered from memory with no source text.
  - Models often fail to correct a user's false legal premise.
  - Models do not reliably know when they are hallucinating.
  - Performance is worse on less prominent jurisdictions.
  
  — [arXiv 2401.01301](https://arxiv.org/abs/2401.01301v2); [Stanford RegLab](https://dho.stanford.edu/wp-content/uploads/Hallucinations%5FJLA.pdf)
- **Magesh et al., "Hallucination-Free?", JELS 2025 (preprint May 2024).**
  - Lexis+ AI and Ask Practical Law AI hallucinated on more than 1 in 6 queries; Westlaw AI-Assisted Research on about one-third.
  - Accuracy (correct and grounded): Lexis+ AI 65%, Westlaw 41-42%, Practical Law 19%. The 41% and 42% figures appear in different sections of the preprint.
  - A response counts as hallucinated if it is incorrect **or misgrounded**, meaning it cites a source that does not support the claim or does not apply.
  - Failure causes: naive retrieval; inapplicable authority (wrong jurisdiction, statute or court, or overruled); reasoning error (the most common cause for Westlaw, 0.61); sycophancy (rare, 0.00-0.06).
  
  — [arXiv 2405.20362](https://arxiv.org/html/2405.20362v1); [Stanford Law](https://law.stanford.edu/publications/hallucination-free-assessing-the-reliability-of-leading-ai-legal-research-tools)
- **De Jure, arXiv April 2026.**
  - Pipeline: normalize to Markdown → schema-constrained JSON extraction → 19-criterion LLM judge in three dependency-ordered stages → repair.
  - The three judge stages: metadata (6 criteria), definitions (5), rule units (8: completeness, label conciseness, rule-type accuracy, source fidelity, neutrality, target consistency, actionability, non-hallucination).
  - Repair: re-prompt with source, the current extraction, per-criterion scores and critiques when the average falls below 0.90, at most 3 tries.
  - Quality rose monotonically and peaked within 3 iterations.
  - Judge-rated non-hallucination was 5.00/5 across models.
  - Grounding RAG answers in its rules was preferred over prior work by an LLM judge in 73.8-84.0% of cases.
  - **Caveat:** the authors explicitly use no human gold data, and every quality number is LLM-judge-scored. The claim that schema constraints "eliminate factual fabrication" is therefore unverified against humans.
  
  — [arXiv 2604.02276](https://arxiv.org/pdf/2604.02276)
- **Deontic-logic translation of the Australian Telecommunications Consumer Protections Code (arXiv 2506.08899, 2025).** Successful extraction needed many iterations and was sensitive to input format. A later version adds a two-stage pipeline with refinement. Source: search summary only; full paper not read. — [arXiv 2506.08899](https://arxiv.org/html/2506.08899v3)
- **Galli et al. (2026), EU AI Act.** LLM plus knowledge-graph extraction reported 603 prescriptive obligations among 729 extracted items. Source: search summary only; the fetched PDF was a mislinked file, so this is unverified. — [UNIBO record](https://cris.unibo.it/handle/11585/1032941)
- **Judge bias.** LLM judges favor their own outputs and outputs of models in the same family. This "harmful self-preference persists when evaluator models err as generators," and the bias is stronger in larger models. — [arXiv 2504.03846](https://arxiv.org/html/2504.03846v3); [Great Models Think Alike, arXiv 2502.04313](https://arxiv.org/pdf/2502.04313)

### Inferences (typical error classes to design against)
- **Off-by-one citation and subsection errors** (BLT). Store the provision ID from the source parser, never from the model, and have the verifier check that the quoted span appears verbatim at that ID.
- **Invented or misread deadlines** (the weakest slot in the EMNLP data). Require the deadline field to quote its span. "No deadline in text" is a valid value, and computed deadlines (e.g., "10 days after notice" turned into a business rule) belong in a separate derived field marked as interpretation.
- **Wrong addressee, and obligation-vs-permission inversion** (De Jure's rule-type criterion). Make bearer and modality the first things the verifier checks against the span. Statutes about insurers, agents or the commissioner can look like duties on the premium finance company.
- **Missed exceptions and cross-references** ("except as provided in §X", "subject to"). Run a deterministic regex pass for cross-reference phrases and require every detected reference to be resolved (linked ID) or flagged. The literature shows cross-references are where conflicts hide (Maxwell et al.).
- **Stale and amended text** (BLT's unamended-text error; Magesh's inapplicable authority). Annotate only against a pinned, dated source snapshot, and record source URL, retrieval date and effective date per provision.
- **Long-context degradation.** Annotate one provision (or a small sibling set plus its definitions) per call, not a whole chapter.
- **Correlated verification.** Make the verifier a different model family where feasible, with a different prompt framing (adversarial: "find the error"), and blind it to the drafter's reasoning. Calibrate both against a human-labelled gold sample rather than trusting judge scores (De Jure's limitation; self-preference studies).
- **Memory answers are the dangerous mode** (58-88% hallucination). Agents must be given the verbatim text and forbidden from asserting law not in their context. Any claim without a span is rejected automatically.

### Gaps
- I found no 2024-2026 study measuring LLM accuracy specifically on US state insurance or finance statutes.
- I found no published error rate for "missed exception" or "wrong addressee" as separate categories. These are inferred from the rule-type criterion and the failure typologies, not measured.
- The Galli AI Act and 2506.08899 numbers were not verified from full text.

## 4. Controls that work: quote-the-span, verify-against-source, abstention, evaluation sets

### Takeaway
The controls with evidence or strong standards backing are:
- a mandatory verbatim span per field, checked mechanically;
- schema-constrained structured output;
- dependency-ordered checks (definitions before rules);
- criterion-level critique and bounded repair;
- an independent verifier;
- a human-labelled gold set to calibrate the AI judges;
- explicit abstention ("unclear") routed to humans.

Correctness and groundedness must be scored separately.

### Cited Findings
- **Magesh et al.** separate correctness from groundedness. A response is "misgrounded" when it cites a source that is misinterpreted or inapplicable. They treat refusals and ungrounded responses as "incomplete," not hallucinated, because they make no false assertion. — [arXiv 2405.20362](https://arxiv.org/html/2405.20362v1)
- **De Jure's criteria** include "fidelity to source" and "non-hallucination" at every stage, and a verbatim source span field per rule. Low scores point to "specific, localizable defects such as a misclassified rule type, an incomplete label, a hallucinated condition" rather than wholesale failure. Repair asks the model "to correct only the deficient fields." — [arXiv 2604.02276](https://arxiv.org/pdf/2604.02276)
- **De Jure's ordering.** Definitions and metadata are repaired before rules are evaluated, so that "definitional context is maximally accurate before the most demanding decomposition stage." A fabricated definition "silently corrupts" downstream rules. — [arXiv 2604.02276](https://arxiv.org/pdf/2604.02276)
- **ObliQA** used NLI-based validation to filter generated question-answer pairs. Its answer metric penalizes missing obligations and contradictions. — [arXiv 2409.05677](https://arxiv.org/html/2409.05677v2)
- **NIST AI 600-1 (Generative AI Profile, July 2024).**
  - It lists confabulation among 12 GenAI risks.
  - It suggests additional human review, tracking and documentation, and management oversight.
  - MG-4.1-002 calls for post-deployment monitoring "particularly for confabulation."
  - GV-1.6-003 says inventories should record foundation models and versions, data provenance, known issues and who provides human oversight.
  - It flags automation bias and over-reliance in human-AI configurations.
  
  — [NIST AI 600-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf); [DWT summary](https://www.dwt.com/blogs/artificial-intelligence-law-advisor/2024/08/new-nist-guidance-on-generative-ai-risks); [Anaconda guide](https://www.anaconda.com/blog/nist-ai-600-1-generative-ai-profile-guide)

### Inferences (a concrete control stack for the corpus)
1. **Source ingestion is deterministic.**
   - Parse the official text into provision records with canonical IDs (e.g., `TX-INS-651.161(b)(2)`), verbatim text, parent and child links, source URL, retrieval timestamp, content hash and effective dates.
   - No model touches IDs or text.
2. **Drafting agent**, one provision per call with its definitions section and any referenced provisions attached.
   - It emits strict JSON with an enum disposition and modality, and each field paired with a `span` that is an exact substring.
   - It may output `unclear`, with a typed reason.
3. **Mechanical checks** before any model verifies:
   - the span is a substring of the provision text;
   - the provision ID exists;
   - enum values are valid;
   - every cross-reference phrase found by regex is either linked or flagged;
   - every provision in the enumerated set has a record.
4. **Verifier agent**, a different model family if possible.
   - It sees only the verbatim text and the draft, not the drafter's reasoning.
   - It checks per field (modality, bearer, trigger, deadline, exception, applicability) and returns agree / disagree / unclear with a reason.
   - Disagreements go to a human, not to auto-repair. Auto-repair is fine for formatting, but a disagreement on bearer, modality, deadline or applicability is the signal you want a person to see.
5. **Gold set.**
   - Have counsel annotate about 50-100 provisions across dispositions (including hard negatives such as insurer-only and agent-only duties).
   - Measure drafter and verifier accuracy per field.
   - Re-run whenever the model or prompt changes. NIST asks for model and version provenance.
6. **Status gates.**
   - `drafted` only after the mechanical checks pass.
   - `verified` only on verifier agreement or human resolution.
   - `counsel-confirmed` only by a named person, for every record with disposition obligation, form, pricing, third-party duty or unclear.
   - Definitions and not-applicable records can stop at verified, with sample audit.

### Gaps
- I found no controlled study isolating the effect of quote-the-span requirements on legal extraction error rates. The support is design consensus (De Jure, LegalRuleML anchoring, the groundedness definitions), not an ablation.
- I found no evidence on the optimal gold-set size for this scale.

## 5. Retrieval design for a few-thousand-provision legal corpus

### Takeaway
At a few thousand provisions, the primary retrieval layer should be structured: canonical IDs, a hierarchy, and typed cross-reference and definition edges, queried by exact lookup and graph walk. Use hybrid lexical (BM25) plus dense search, fused with reciprocal rank fusion (RRF), only as the discovery layer. Every answer cites provision IDs whose text is re-fetched and shown verbatim. Pure vector search is weak on legal text (low precision@1 on benchmarks), and naive retrieval is a leading cause of legal RAG failure.

### Cited Findings
- **Naive retrieval.** Magesh et al. name it as a primary failure cause: "retrieval in law often requires legal reasoning itself." Inapplicable authority (wrong jurisdiction or statute, or superseded law) is a distinct failure. — [arXiv 2405.20362](https://arxiv.org/html/2405.20362v1)
- **LegalBench-RAG (2024).** 6,858 query-answer pairs over a 79M-character corpus. It measures retrieval of exact character spans, but its corpus is contracts and privacy policies (CUAD, ContractNLI, MAUD, PrivacyQA), not statutes. — [arXiv 2408.10343](https://arxiv.org/html/2408.10343v1)
- **StrucChunk (arXiv 2026).** Structure-aware chunking with BGE-M3 dense retrieval plus BM25, fused with RRF. It reports a baseline P@1 of only 6.64% on LegalBench-RAG-mini under a span-level protocol, which shows how poor flat chunk retrieval is at precise legal spans. — [arXiv 2610.26313](https://arxiv.org/pdf/2610.26313)
- **GreekBarRetrieval (2026).** Notes that legal retrieval systems are "often hybrid," combining sparse and dense retrieval, and evaluates BM25 variants, dense models and RRF on statutes. — [arXiv 2608.18752](https://arxiv.org/pdf/2608.18752)
- **Abualhaija et al.** Cross-references to other regulations reflect the "strong inter-relation that exists in every legal system between regulations." Single-regulation solutions are insufficient. — [arXiv 2311.13871](https://arxiv.org/pdf/2311.13871)
- **LegalRuleML** models many-to-many associations between rules and legal sources, plus jurisdiction and temporal status as metadata. These are the hooks a structured index needs. — [LegalRuleML](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/legalruleml-core-spec-v1.0.html)
- **De Jure.** Short, precise summary labels "serve as retrieval keys" in downstream RAG, and verbose labels degrade retrieval precision. Rule-level grounding beat prior work in judge-scored compliance QA (73.8% preferred at single-rule depth, 84.0% at broader depth). — [arXiv 2604.02276](https://arxiv.org/pdf/2604.02276)

### Inferences
- **Scale.** A few thousand provisions fit comfortably in SQL with full-text search (e.g., Postgres FTS) plus a vector column, and a graph can be adjacency tables. No dedicated graph DB or vector DB is needed.
- **Query order:**
  1. Exact ID or citation lookup.
  2. Structured filters (state, disposition, lifecycle stage, bearer, trigger).
  3. Graph expansion: always pull defined terms, the referenced and referencing provisions, and exceptions.
  4. Hybrid BM25 plus dense search, fused with RRF, for natural-language questions.
  5. Rerank.
  6. Answer only from retrieved verbatim text, with provision IDs.
- **Index the annotations** (summary label, tags) alongside the verbatim text, but always cite and display the verbatim text.
- **Filter by jurisdiction and effective date before ranking**, to avoid Magesh's "inapplicable authority" failure, e.g., a Florida rule answering a Texas question.
- **Post-check citations**: every cited ID must exist and must have been in the retrieved set. Strip or flag any other.

### Gaps
- I found no benchmark comparing graph/structured retrieval with vector RAG specifically on US statutory corpora of this size. The recommendation is inferred from failure typologies and general hybrid-retrieval findings.

## 6. Human-in-the-loop sign-off and audit trails for AI-drafted compliance content

### Takeaway
Treat AI output as a draft with provenance. Record, per field, the model and version, prompt version, source snapshot, verifier result and the human decision. Make counsel sign-off an explicit, named, dated state that is invalidated when the source text or the annotation changes. Monitor for automation bias by sampling verified-but-not-reviewed items.

### Cited Findings
- **NIST AI 600-1** calls for additional human review, tracking and documentation, and management oversight for GenAI. Inventories should record model versions, data provenance and who provides oversight. It warns of automation bias and over-reliance. — [NIST AI 600-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf); [DWT summary](https://www.dwt.com/blogs/artificial-intelligence-law-advisor/2024/08/new-nist-guidance-on-generative-ai-risks)
- **Dahl et al.** Models "do not always know" when they hallucinate, so model self-confidence is not a usable gate. — [arXiv 2401.01301](https://arxiv.org/abs/2401.01301v2)
- **Magesh et al.** Even vendor tools marketed as "hallucination-free" erred on 17-33% of queries. Professionals must verify that cited sources say what is claimed and still apply. — [arXiv 2405.20362](https://arxiv.org/html/2405.20362v1)
- **Massey et al.** Non-lawyers can reliably *flag* where expertise is needed, but resolving the ambiguity needs that expertise. This supports routing "unclear" to counsel rather than resolving it by majority vote. — [Massey et al. RE14](https://www.cc.gatech.edu/~aianton/assets/2014_re14_ambiguity.pdf)

### Inferences
- **Store the audit trail as append-only rows**: annotation_id, field, value, span, actor (agent name and model ID, or human), prompt/guideline version, source content hash, timestamp and decision.
- **Status regresses automatically** to `drafted` if the source hash changes (statute amended) or a field is edited after confirmation. Counsel-confirmed must name the reviewer and date.
- **Sampling audit.** Each cycle, a human re-reviews a random sample of `verified` records, stratified by disposition, and especially not-applicable records, because silent false negatives hide there. Track the disagreement rate over time as the monitoring metric NIST's MG-4.1 implies.
- **Counsel sign-off should be scoped**:
  - counsel confirms the legal reading (disposition, bearer, trigger, deadline, exceptions);
  - operations confirms the operational mapping (which form, system or process implements it).
  
  Record both separately.

### Gaps
- I found no published RegTech-vendor evidence with measured accuracy for commercial obligation-extraction products (e.g., regulatory change management tools). Vendor reports were not retrieved, and marketing claims would need the same scepticism Magesh applied.
- I found no standard specific to US state insurance regulators on AI-drafted compliance inventories.
