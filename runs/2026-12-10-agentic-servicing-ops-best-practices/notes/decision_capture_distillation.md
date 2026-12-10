# Decision capture and distillation: learning with agents, then codifying into deterministic rules

Scope: how a small premium finance lender can log the decisions agents and people make on loan-servicing exceptions (disbursements, statutory notices, deadlines), and turn those cases over time into tested, deterministic rules. Sources checked 2026-12-10. Pre-2023 sources are flagged **[classic]**. Vendor claims are flagged **[vendor-reported]**.

## 1. Decision capture: what should a case log record?

### Takeaway
No standard schema emerged from the sources. Practitioners agree on the parts, though: keep the full trace (inputs and evidence), have the agent give a categorical verdict with a written reason instead of a numeric confidence score, record the human's decision separately from the agent's proposal, and have a reviewer label corrections before they count as ground truth. Older traditions (Ripple-Down Rules, decision mining) add one more field: the case that justified each rule. Rules should be stored with the case that justified them, and the log needs to be shaped so that it can later be mined.

### Cited Findings
- Ramp's policy agent attaches a rationale to every decision, a bulleted "why" that links to the policy section it relied on. The rationale serves two audiences: developers use it to see what the model is doing, and users use it to see what needs their attention. "Every decision needs a 'why.'" — [Ramp Engineering, How to Build Agents Users Can Trust](https://engineering.ramp.com/post/how-to-build-agents-users-can-trust)
- Ramp does not ask the model for a numeric confidence score ("like asking a human to give a number off the top of their head"). The agent picks one of three outcomes, Approve, Reject or Needs review, and "unsure" counts as a valid answer that routes to the escalation process the team used before the agent. — [Ramp Engineering](https://engineering.ramp.com/post/how-to-build-agents-users-can-trust)
- Ramp does not treat a user's action as automatic ground truth. Users "can be wrong or lazy," so flagged errors become *candidate* eval cases and get an extra review and labeling step. Ramp keeps team-reviewed golden datasets that define the correct decision from system data alone: "If we always took the user's action as the ground truth, the LLM could have been too lenient." — [Ramp Engineering](https://engineering.ramp.com/post/how-to-build-agents-users-can-trust)
- When users disagree with the agent they correct it by **editing the policy document**, in a policy editor Ramp built for this. The fix therefore lands in a durable artifact the agent reads, not in a one-off override. — [Ramp Engineering](https://engineering.ramp.com/post/how-to-build-agents-users-can-trust); ZenML's summary describes this as a loop that improves both LLM performance and "the underlying policy artifacts over time" — [ZenML LLMOps DB: Ramp](https://zenml.io/llmops-database/building-trustworthy-ai-agents-for-automated-expense-management)
- Ramp says its agents read both the written rules and "the messy exceptions hidden in historical approvals." [vendor-reported] — [Ramp agents announcement](https://ramp.com/blog/ramp-agents-announcement)
- Error-analysis practice depends on logged traces. Reviewers write free-form notes on each trace (open coding) and record the *first* failure in it, because upstream errors cause downstream ones. — [Husain & Shankar, evals FAQ: error analysis](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html)
- **[classic]** Ripple-Down Rules (Compton & Jansen; from maintaining the GARVAN-ES1 medical expert system) builds a knowledge base one case at a time. When the system misclassifies a case, an expert adds a rule as an *exception* to the rule that fired, and that case is stored as the rule's "cornerstone case." Variants include SCRDR (single classification) and MCRDR (multiple classification). RDR has done particularly well commercially in clinical decision support, and one industry dataset reports 85.4% of cases auto-validated across 12 labs. — [Wikipedia: Ripple-down rules](https://en.wikipedia.org/wiki/Ripple-down_rules)
- **[classic]** Decision mining ("decision point analysis") detects which data attributes decide the route a case takes, given an event log that records the case's attributes at each decision point. It turns the problem into classification, e.g. decision-tree learning. — [de Leoni & Mannhardt, decision mining chapter (preprint)](https://www.math.unipd.it/~deleoni/documenti/dL_M@ChapterDM%20-%20PrePrint.pdf); [Rozinat & van der Aalst, Decision Mining in ProM](https://www.doi.org/10.1007/11841760_33)

### Inferences
- A case record schema assembled from the findings above. This is my synthesis, not a published standard:
  1. **Case identity and timing:** case id, loan or agreement id, counterparty (agency, wholesaler, carrier), exception type as first detected, when it opened, any statutory or contractual deadline, and when it closed.
  2. **Inputs and evidence, snapshotted:** the exact facts the agent saw (database rows, documents, prior notices, bank status), with source references and as-of times. The rows the app fetched should be recorded by the app, never reported by the model. The case log should be replayable without depending on the database's current state.
  3. **Agent output:** a classification drawn from a closed taxonomy, a proposed action in a structured form (who gets paid what, which notice goes to whom, by when), a written rationale that cites the policy or rule clause it relied on, and a categorical certainty (act / propose / unsure) with the reason it was unsure. Also the prompt, model and tool versions.
  4. **Human decision:** accept, modify or reject, the final action as executed, who decided, a free-text reason, and a reason code. Keep this distinct from the proposal, so the diff between the two is what you measure.
  5. **Reviewer label (added later, separately):** the correct decision as judged in review, which may differ from both the agent and the operator. This is the Ramp golden-label step.
  6. **Outcome, filled in later:** did the money settle, did the counterparty object, was the notice timely, was there a rework or a reversal. Outcome is what tells a *consistent* decision apart from a *correct* one.
  7. **Rule linkage:** which deterministic rule, if any, covered or would have covered this case. The case becomes the rule's cornerstone case or regression fixture.
- The RDR "exception to the rule that fired, justified by a cornerstone case" model maps closely onto agent-then-codify. Each override where an agent or rule got a case wrong becomes a candidate exception rule, with its case as the test. RDR is an old, proven pattern, but I found no 2023–2026 source that pairs it with LLMs, so this pairing is my inference.
- For a lender, a log that is shaped like an event log (case id, activity, timestamp, attributes at each decision point) lets decision mining (§2) run directly on it later.

### Gaps
- I found no published, standard "agent decision log" schema for financial operations, and no BPM standard field list for decision logs beyond event-log conventions.
- I found no 2023–2026 source combining RDR with LLM agents.

## 2. Distillation methods: from repeated decisions to rules, tables and code

### Takeaway
There are four families of methods, and they can be combined:
1. Human error analysis builds a taxonomy, and people write the rules.
2. Classic decision mining or decision-tree learning runs on event logs and produces DMN-style tables.
3. An LLM proposes rules or code from labeled examples, and the proposals are verified by executing them.
4. Agent trace "compilation" (2024–2026 research) turns repeated agent trajectories into mostly deterministic workflows that keep explicit residual LLM decision points.

Every credible method checks a proposed rule by executing it against held-out cases. No source suggests trusting an induced rule without that test.

### Cited Findings
**Taxonomy first (error analysis)**
- Error analysis has four steps: build a dataset of real traces, do open coding, do axial coding (group notes into a failure taxonomy and count failures per category, which the FAQ calls "the most important step"), then refine iteratively until "theoretical saturation," the point where new reviews "stop revealing failure modes or changing existing ones." Annotate at least 30 traces yourself before trusting an LLM's clustering, and work from a pool of about 100 diverse traces. A single domain-expert "benevolent dictator," or a small group, should do the coding. — [Husain & Shankar evals FAQ](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html)
- Lenny's Newsletter's write-up of the same method suggests keeping the taxonomy to fewer than 10 primary failure modes. Open coding should start without predefined error checklists. — [Lenny's Newsletter: building eval systems](https://www.lennysnewsletter.com/p/building-eval-systems-that-improve-your-ai-product); [Pragmatic Engineer: evals](https://newsletter.pragmaticengineer.com/p/evals)

**Decision mining and DMN [classic]**
- Decision mining treats the choice at a decision point as a classification problem, e.g. decision-tree learning over the case attributes in the event log. — [de Leoni & Mannhardt](https://www.math.unipd.it/~deleoni/documenti/dL_M@ChapterDM%20-%20PrePrint.pdf)
- "Decision Mining Revisited" (Mannhardt, de Leoni, Reijers, van der Aalst) notes that earlier methods discover only mutually exclusive rules, and extends decision mining to *overlapping* rules, where several outcomes are allowed. — [TU/e research portal](https://research.tue.nl/en/publications/decision-mining-revisited-discovering-overlapping-rules/)
- Object-centric decision mining (2024) builds on a DMN discovery algorithm (De Smedt et al., 2019) that works on single-object XES logs. — [arXiv 2401.14847](https://arxiv.org/html/2401.14847v1)
- DMN decision-table hit policies:
  - **Unique** is the default: at most one rule may match, and an overlap is a violation.
  - **First** returns the first matching rule in order. A Drools issue calls this weaker practice: "first hit tables are not considered good practice because they do not offer a clear overview of the decision."
  - **Collect** returns all matches, optionally aggregated with sum, min, max or count.
  
  — [Camunda DMN hit policy docs](https://docs.camunda.org/manual/7.22/reference/dmn/decision-table/hit-policy); [Red Hat DROOLS-1970](https://issues.redhat.com/browse/DROOLS-1970)
- **[classic]** Decision tables can be formally checked for completeness (no gaps in the input space) and for overlap under a given hit policy. — [Calvanese et al., Semantics and Analysis of DMN Decision Tables, arXiv 1603.07466](https://arxiv.org/pdf/1603.07466)

**LLM proposes rules or code, then execution verifies them (2025–2026)**
- RLIE (2025): an LLM proposes natural-language rules from examples, a regularized logistic regression selects and weights them, failing examples go back for refinement, and the set is evaluated. The authors say the resulting rule sets are more compact and semantically clearer. The rules are weighted, not strictly deterministic. — [arXiv 2510.19698](https://arxiv.org/html/2510.19698v1)
- An LLM writes Python rules from training instances, the rules are executed and tested, and failures are corrected: a generate, execute, verify loop. — [arXiv 2502.20609](https://arxiv.org/pdf/2502.20609)
- Using the LLM as a *code generator* rather than as a per-case evaluator removes per-sample hallucination risk and, in one study, cut API cost by more than 99%. — [arXiv 2603.13287](https://arxiv.org/html/2603.13287v1)
- An LLM proposes a reversible rule overlay to patch the blind spots of a frozen fraud detector, working from summaries of the detector's behavior on a labeled window. — [arXiv 2611.08714](https://arxiv.org/pdf/2611.08714)

**Compiling agent traces into workflows (2024–2026 research)**
- Agent Workflow Memory (2024) induces reusable workflows from past trajectories. The workflows are stored as *memory or prompt context*: the LLM still chooses actions at runtime. — [arXiv 2409.07429](https://arxiv.org/html/2409.07429v1)
- TraceCompiler (EPFL / Binome, Aug 2026) mines clusters of agent traces and compiles them into "mostly deterministic workflows":
  - It classifies every binding as a constant, user input, copied output, transform, or **residual LLM decision**.
  - It adds a dependency only with traceable evidence and marks ambiguous relations as "suspected."
  - When a branch was never observed, the failing case **escalates rather than acts**.
  - It **refuses to compile when an irreversible side effect is under-determined**.
  
  Results: 0.928 precision and 0.943 recall on dependency recovery. One Venmo money-request intent went from 34 observed API calls to 11 runtime calls and passed 15 of 21 leave-one-out folds. The paper makes no claim about net cost or latency. — [arXiv 2608.02680](https://arxiv.org/abs/2608.02680)
- PreAct (cited in TraceCompiler) replays a successful computer-use run as a state machine with no LLM call per step. It checks the environment at each step and hands control back to the agent when a check fails. — [TraceCompiler, arXiv 2608.02680](https://arxiv.org/pdf/2608.02680)

**Vendor guidance on code vs. LLM**
- Anthropic separates *workflows* (LLMs and tools orchestrated through predefined code paths) from *agents* (the model directs its own process) and advises the simplest solution that works, adding complexity only when it is needed. The page now notes that its tooling landscape has changed since December 2024. — [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- OpenAI, *A practical guide to building agents* (2025):
  - Agents fit workflows "where traditional deterministic and rule-based approaches fall short." The guide names three criteria: complex decision-making (exceptions, context-sensitive judgment), difficult-to-maintain rules, and heavy reliance on unstructured data.
  - "Before committing to building an agent, validate that your use case can meet these criteria clearly. Otherwise, a deterministic solution may suffice."
  - Its example contrasts a rules engine for payment fraud ("works like a checklist") with an agent acting as a "seasoned investigator."
  
  — [OpenAI guide (PDF)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- "What We Learned from a Year of Building with LLMs" (O'Reilly, May 2024) recommends agent systems "that produce deterministic plans which are then executed in a structured, reproducible way," so that failures trace to specific plan steps. — [O'Reilly Radar, Part I](https://www.oreilly.com/radar/what-we-learned-from-a-year-of-building-with-llms-part-i/)

### Inferences
- A practical sequence for a small lender:
  1. Run error analysis over the case log to get a closed exception taxonomy.
  2. For each category, have a person (or an LLM, as a drafting aid) write a candidate DMN-style decision table under the Unique hit policy.
  3. Run that table against every logged case in the category.
  4. Investigate the disagreements. Each one is a missing rule, a rule that is wrong, or evidence that the category is not yet rule-shaped.
  
  Decision-tree induction over logged attributes is a cheap cross-check on which attributes actually drive outcomes.
- Prefer Unique-hit tables to First-hit tables. Under Unique an overlap is a detectable error, which is what you want for money and statutory-notice paths. Under First, rule order quietly decides the outcome.
- TraceCompiler's design choices transfer directly to disbursements and notices:
  - keep explicit residual-LLM nodes rather than pretending the whole flow is deterministic;
  - escalate when a branch was never observed;
  - never compile a path whose irreversible side effect (sending money, mailing a statutory notice) is under-determined.
- An LLM is useful here as a *proposer* of rule code. The test suite of logged cases is the authority, not the model.

### Gaps
- I found no production case study, as opposed to research, of a company compiling LLM-agent traces into deterministic code for financial operations.
- I could not reach De Smedt et al. (2019) DMN discovery or the normative OMG DMN text on completeness.
- I did not find specific Celonis material on decision mining for this use.

## 3. Criteria for graduating a category from agent-handled to deterministic

### Takeaway
None of the sources publishes a numeric graduation threshold. Practice converges on three things:
- A staged autonomy path: suggest, then act on a subset, then act fully, with hard deterministic limits throughout.
- Shadow or parallel running, with routine sampled human review, before any cutover.
- Champion/challenger: replay the challenger on history offline, then run it on a small randomized share of live traffic.

Risk (reversibility, financial impact) decides how much evidence a category needs before it graduates.

### Cited Findings
- Ramp's path is "suggestions → acting on subsets → full autonomy." An "autonomy slider" sits on top of deterministic hard stops (dollar limits, vendor blocklists, category restrictions), for example human review for every expense over $50. Ramp reports that "more than 65% of approvals" are fully handled by the agent. — [Ramp Engineering](https://engineering.ramp.com/post/how-to-build-agents-users-can-trust)
- Ramp's help center says the Policy Agent "starts in review-only mode — you decide when to enable automations," and that early customers cut manual reviews by about 85% with 99%+ accuracy. [vendor-reported] — [Ramp support: Policy Agent overview](https://support.ramp.com/hc/en-us/articles/44072387128979-Policy-Agent-Overview)
- OpenAI advises rating each tool low, medium or high risk by read vs. write access, reversibility, required permissions and financial impact, and gating high-risk tools with guardrail checks or escalation to a person. There are two triggers for human intervention:
  - exceeding failure thresholds (retry or action limits);
  - high-risk actions ("sensitive, irreversible, or have high stakes … until confidence in the agent's reliability grows"), for example "making payments."
  
  Human intervention matters most "early in deployment, helping identify failures, uncover edge cases, and establish a robust evaluation cycle." — [OpenAI guide (PDF)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- Stripe (LLM support tooling):
  - Models ran in production in *shadow mode*, logging predictions without acting, so the team could validate production performance for each stage before activating it.
  - The team sampled shadow data at random every day and spent about 20 minutes reviewing and annotating it together.
  - The A/B test randomized by support case.
  - A "match rate" between the suggestion and what the human actually sent served as "a crude lower bound on expected accuracy."
  - The problem was broken into steps (trigger, topic, answer, tone) rather than handled by one LLM, and better labels mattered more than model upgrades.
  
  — [ZenML LLMOps DB: Stripe](https://www.zenml.io/llmops-database/production-llm-implementation-for-customer-support-response-generation)
- **[classic, vendor]** Champion/challenger in credit decisioning:
  - The incumbent strategy is documented as the "Champion." Challengers differ by rules or models.
  - Traffic is split at random: Experian's example is 80/10/10, and GDS Link describes 90/10.
  - A challenger can first be replayed against historical applications to see approvals, declines and exposure.
  - The challenger becomes champion "if the test achieves or exceeds expectations," after operational constraints are checked.
  - FICO recommends a sample-size and confidence-interval analysis beforehand.
  
  — [FICO: Adaptive Control / champion-challenger](https://www.fico.com/blogs/adaptive-control-champion-challenger); [Experian: collections champion/challenger](https://www.experian.com/blogs/insights/championchallenger-collections-strategy-testing/); [GDS Link](https://gdslink.com/how-champion-challenger-testing-prevents-portfolio-spikes)
- A compliance-review practitioner piece argues that an LLM pipeline should "run in shadow mode beside human reviewers before it decides anything." [practitioner blog, not peer reviewed] — [HackerNoon](https://hackernoon.com/what-happens-when-the-model-reads-it-wrong-building-llm-compliance-review-that-survives-an-audit)
- One study measures human–LLM agreement with Cohen's kappa (e.g. 0.81 and 0.92 on some banking-conduct categories). The authors refuse to interpret one category where κ ≤ 0.09. Use chance-corrected agreement, and expect it to vary widely by category. — [arXiv 2611.06116](https://arxiv.org/pdf/2611.06116)

### Inferences
- Graduation criteria per exception category. These are my synthesis; the thresholds are judgment calls, not sourced:
  1. **Volume:** enough cases to have reached taxonomy saturation for the category.
  2. **Consistency:** the human final decisions are a function of logged attributes. A candidate decision table reproduces them on every historical case, and disagreements are explained by a known exception.
  3. **Correctness:** outcomes (settlement, counterparty acceptance, notice timeliness) confirm that the decisions were right, not merely consistent.
  4. **Risk tier:** irreversible, money-moving or statutory actions need the most evidence, and the rule may still keep a human approval step.
  5. **Stability:** no recent counterparty or regulatory change in the category.
- Cutover sequence:
  1. Replay the rule offline on every logged case.
  2. Run it in shadow alongside the agent and the human, measuring agreement daily.
  3. Let the rule act on a low-risk subset, with the agent and the human as the fallback for everything else.
  4. Let it act fully, with unknown branches escalating.
- Metrics to track per category: automation rate (closed by a rule with no human), agent proposal acceptance rate, override rate (with reason codes), escalation or "unsure" rate, rule-vs-human disagreement in shadow, and outcome error rate (reversals, rework, late notices).

### Gaps
- No source publishes numeric thresholds such as minimum N or minimum agreement for graduating from agent to rule.
- I found no lender-specific (premium finance, consumer or commercial loan servicing) case study of agent-to-rules graduation.

## 4. Evals: building eval sets from real cases and corrections, and regression-testing agents and rules

### Takeaway
Build evals from real logged cases, and only after error analysis has said what to measure. Use code assertions for anything that can be checked by code. That covers almost every money and deadline check in servicing. Keep LLM-as-judge for subjective output, and calibrate it against human labels. The same case set should regression-test both the agent and the rules that replace it.

### Cited Findings
- Anthropic describes three grader types for agents:
  - code-based graders: deterministic, but limited for subjective tasks and brittle to harmless variations;
  - model-based graders: flexible, but non-deterministic, more costly, and in need of calibration against humans;
  - human graders: the gold standard, used mostly to calibrate the model graders.
  
  — [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (I saw only excerpts; details partly come from secondary summaries)
- O'Reilly (2024):
  - "Create unit tests (i.e., assertions) consisting of samples of inputs and outputs from production," triggered "by any changes to the pipeline."
  - LLM-as-judge has position and length bias. Prefer pairwise comparison with swapped order over Likert scoring.
  - "LLM-as-Judge is not a silver bullet," and conventional classifiers can be more accurate.
  
  — [O'Reilly Radar Part I](https://www.oreilly.com/radar/what-we-learned-from-a-year-of-building-with-llms-part-i/)
- Error analysis keeps metrics tied to real application behavior "instead of counter-productive generic metrics." — [Husain & Shankar FAQ](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html)
- *Criteria drift*: "it is impossible to completely determine evaluation criteria prior to human judging of LLM outputs." Graders refined their criteria as they graded and went back to change earlier grades. — [Shankar et al., Who Validates the Validators? (UIST '24), arXiv 2404.12272](https://arxiv.org/abs/2404.12272)
- Eugene Yan (2023) describes evals as a spectrum from "deterministic yet brittle assert statements" to model grading, and recommends periodic human review. — [eugeneyan.com, AI Eng reflections](https://eugeneyan.com/writing/aieng-reflections/); [LLM patterns](https://eugeneyan.com/writing/llm-patterns/)
- Every user-flagged error becomes a *candidate* eval case, labeled through review before it is trusted. — [Ramp Engineering](https://engineering.ramp.com/post/how-to-build-agents-users-can-trust)
- **[classic]** Fowler: implicit behavior in rule systems "makes testing more important," and testing "needs to be done with production data." — [Fowler, Rules Engine (2009)](https://www.martinfowler.com/bliki/RulesEngine.html)

### Inferences
- One fixture set, keyed by case id, with the reviewer-labeled correct decision, should drive the agent eval, the rule's unit tests and the pre-cutover replay. A rule "covers" a case only if it produces the labeled decision on it.
- Criteria drift means the taxonomy and the labels will change. Version them, and expect early labels to be revised.
- For premium finance servicing, most correctness can be checked by code: right payee, right amount in cents, notice sent to the right carrier before its statutory deadline, idempotency. LLM-as-judge is only needed for free-text quality, such as the wording of an email to an agency.

### Gaps
- I did not fetch Anthropic's eval post in full, so its specific recommendations on dataset size and pass@k are not verified here.

## 5. Anti-patterns

### Takeaway
Each failure mode has a known cause:
- Agents become permanent shadow operations when corrections never leave the conversation.
- Knowledge stays locked in prompts or memory instead of becoming executable rules.
- Rule systems turn into opaque chains that nobody can debug.
- Rules get fitted to a handful of cases.
- Rules built for a stable world rot when counterparties change their behavior.

### Cited Findings
- **Knowledge stays in context:** in AWM, Memp and WorkflowGen-style systems, the retrieved workflow "remains context for an LLM that still selects and instantiates actions at runtime." It is never promoted to code. — [TraceCompiler, arXiv 2608.02680](https://arxiv.org/pdf/2608.02680); [AWM, arXiv 2409.07429](https://arxiv.org/html/2409.07429v1)
- **Rule explosion / opaque chaining [classic]:**
  - Chaining "can easily end up being very hard to reason about and debug," and "nobody can understand this implicit program flow."
  - Small changes have "lots [of] unintended consequences."
  - "Limit the number of rules by keeping the rules within a narrow context."
  - The idea that business users write the rules themselves "rarely works out in practice."
  
  — [Fowler, Rules Engine (2009)](https://www.martinfowler.com/bliki/RulesEngine.html)
- OpenAI names "difficult-to-maintain rules" ("unwieldy due to extensive and intricate rulesets") as one reason to *use* an agent. This is the reverse direction, and a warning not to codify into an unmaintainable rulebase. — [OpenAI guide](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- **Overfitting / unobserved branches:** TraceCompiler escalates on branches it never observed and refuses to compile under-determined irreversible effects. It passed only 15 of 21 leave-one-out folds on one intent, which shows how traces underfit. — [arXiv 2608.02680](https://arxiv.org/abs/2608.02680)
- **Drift [classic]:** past RDR research "assumes that the problem domain is stable." One adaptive variant deletes outdated rules when class distributions shift. — [Wikipedia: Ripple-down rules](https://en.wikipedia.org/wiki/Ripple-down_rules) (summarizing the RDR literature)
- **Criteria drift:** the rubric changes as you grade. — [arXiv 2404.12272](https://arxiv.org/abs/2404.12272)
- **Over-automating the analysis:** do not let an LLM cluster failures without a domain expert checking its suggestions. — [Husain & Shankar FAQ](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html); [Lenny's Newsletter](https://www.lennysnewsletter.com/p/building-eval-systems-that-improve-your-ai-product)
- **Lenient ground truth:** treating operator actions as truth teaches the system to be too lenient. — [Ramp Engineering](https://engineering.ramp.com/post/how-to-build-agents-users-can-trust)
- **Adoption is not accuracy:** at Stripe, low adoption came from workflow habit, not model quality, and fixing it took UX work and training. — [ZenML: Stripe](https://www.zenml.io/llmops-database/production-llm-implementation-for-customer-support-response-generation)

### Inferences
- Countermeasures (my synthesis):
  - Give every exception category an explicit lifecycle state (agent-handled, rule in shadow, rule live, retired) and review the categories still agent-handled on a cadence, so agents don't quietly become permanent shadow operations.
  - Require that any fix made during a case lands in a versioned artifact (a rule, a table row, a policy clause), not only in a prompt.
  - Keep rules per category, in Unique-hit tables, with no chaining across categories.
  - Require a minimum number of supporting cases, plus a cornerstone case, for every rule.
  - Keep "unknown branch → escalate to agent or person" as the default arm of every table.
  - Watch counterparty-level override and escalation rates for drift. A rise in overrides on a graduated category should trigger a demotion back to shadow or to agent handling.

### Gaps
- I found no published post-mortem of an "agent became permanent shadow ops" failure.

## 6. Real examples, 2023–2026 (LLM/agent-to-rules, ML-then-rules in operations)

### Takeaway
The sources offer few verified examples of companies *codifying agent decisions into deterministic rules*. Most public cases are graduated-autonomy agents whose corrections flow into a policy artifact (Ramp), shadow-mode rollouts (Stripe), long-standing champion/challenger rule testing in credit (FICO, Experian), and research prototypes (TraceCompiler, RLIE, LLM rule overlays for fraud).

### Cited Findings
- **Ramp Policy Agent (expense approvals):**
  - It reads the written policy and historical exceptions.
  - Every decision carries a rationale.
  - User disagreement goes into a policy editor, and corrections become reviewed eval cases.
  - It sits under an autonomy slider with deterministic hard stops.
  - Over 65% of approvals are fully agent-handled.
  - Customers report about 85% fewer manual reviews at 99%+ accuracy [vendor-reported].
  
  — [Ramp Engineering](https://engineering.ramp.com/post/how-to-build-agents-users-can-trust); [Ramp support](https://support.ramp.com/hc/en-us/articles/44072387128979-Policy-Agent-Overview)
- **Stripe support ML:** shadow mode, then daily sampled team annotation, then per-stage accuracy targets, then an A/B test randomized by case. Label quality mattered more than model upgrades. — [ZenML: Stripe](https://www.zenml.io/llmops-database/production-llm-implementation-for-customer-support-response-generation)
- **Credit decisioning (champion/challenger) [classic, vendor]:** rule and model strategies are tested on randomized traffic slices after historical replay. — [FICO](https://www.fico.com/blogs/adaptive-control-champion-challenger); [GDS Link](https://gdslink.com/how-champion-challenger-testing-prevents-portfolio-spikes)
- **Fraud research:**
  - LLM-proposed reversible rule overlays on frozen detectors — [arXiv 2611.08714](https://arxiv.org/pdf/2611.08714)
  - GPT-guided symbolic-regression search producing fraud rule sets — [arXiv 2411.04459](https://arxiv.org/html/2411.04459v1)
  - Fine-tuned LLMs generating executable document-plausibility checks (ICMLA 2025) — [arXiv 2512.19228](https://arxiv.org/abs/2512.19228v1)
- **Clinical lab validation (RDR) [classic]:** incremental, case-driven rules with commercial deployment; one dataset reports 85.4% auto-validated. — [Wikipedia: RDR](https://en.wikipedia.org/wiki/Ripple-down_rules)

### Inferences
- Ramp's design, the case log plus golden labels, sitting next to Stripe's rollout, the shadow run plus daily sampling, and credit's champion/challenger testing make a credible, evidence-backed template for a premium finance lender. Ramp's corrections flow into an artifact (a policy document read by an LLM), not into deterministic code. The final step, compiling to code, rests on research (TraceCompiler, RLIE) and on classic decision mining and RDR, not on public production case studies.

### Gaps
- I found no public 2023–2026 case study from a lender, insurer, KYC or AP-automation company that explicitly describes moving categories from LLM agents to coded rules with metrics. Searches on claims, KYC and AP were thin. The Ramp, Stripe and FICO material is the closest I found.
- I did not verify Celonis or other process-mining vendor material on LLM-assisted rule discovery.
