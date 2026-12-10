# Architecture patterns for production agentic systems running business operations

Scope: one agent or several, and how agents should sit alongside deterministic workflow code. Applied to a small premium finance lender that wants agents to handle loan-servicing exceptions (disbursements, statutory notices, deadline tracking with escalation) on top of existing cron, webhook, outbox and Slack-alert code. Sources are 2024–2026 unless flagged. Each claim is labeled as **[evidence]** (measured or annotated data), **[practitioner guidance]** (engineering advice from builders) or **[vendor claim]** (self-reported results or marketing).

## 1. Workflows vs agents: when to use each, and where to start

### Takeaway
The major labs and the strongest practitioner writing agree. Start with deterministic orchestration that has LLM steps at chosen points, owned by your own code. Give the model control of its own process only where a task needs judgment over unstructured input or rules too tangled to maintain, and only where you can measure success. Most production "agents" are mostly ordinary software.

### Cited Findings
- **[practitioner guidance]** Anthropic's "Building effective agents" (Dec 19, 2024) defines **workflows** as "systems where LLMs and tools are orchestrated through predefined code paths," and **agents** as systems where "LLMs dynamically direct their own processes and tool usage." — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- **[practitioner guidance]** The same post says to start with the simplest solution, often a single LLM call with retrieval and examples. Use workflows for well-defined tasks that need predictability and agents for open-ended problems. Agents add latency, cost and the risk of compounding errors, so test them in sandboxes with guardrails. Add complexity "*only* when it demonstrably improves outcomes." — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- **[practitioner guidance]** It lists five workflow patterns: prompt chaining (with programmatic checks between steps), routing, parallelization (sectioning or voting, for example separate guardrail checks), orchestrator-workers and evaluator-optimizer. Autonomous agents should "pause for human input at checkpoints or blockers" and have stopping conditions such as a maximum number of iterations. — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- **[practitioner guidance]** It recommends calling LLM APIs directly at first. Frameworks can hide prompts and responses, which makes debugging harder. — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- **[practitioner guidance]** OpenAI's "A practical guide to building agents" (2025) says to build an agent only where at least one of three criteria holds:
  - complex decision-making ("nuanced judgment, exceptions, or context-sensitive decisions, for example refund approval");
  - difficult-to-maintain rules ("extensive and intricate rulesets, making updates costly or error-prone");
  - heavy reliance on unstructured data (for example "processing a home insurance claim").

  "Before committing to building an agent, validate that your use case can meet these criteria clearly." Its motivating example is payment fraud analysis, where an agent can notice suspicious activity "even when clear-cut rules aren't violated." — [OpenAI guide (PDF)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- **[practitioner guidance]** HumanLayer's "12-Factor Agents" (Dex Horthy, 2025) observes that most products billed as agents are "mostly deterministic code, with LLM steps sprinkled in at just the right points." It argues that good agents are "comprised of mostly just software," and that the naive loop of a prompt, a bag of tools and a goal "doesn't quite work." Several of its factors bear directly on this design:
  - Factor 8: "Own your control flow"
  - Factor 5: "Unify execution state and business state"
  - Factor 6: "Launch/Pause/Resume with simple APIs"
  - Factor 7: "Contact humans with tool calls"
  - Factor 12: "Make your agent a stateless reducer"
  - Factor 13: "Pre-fetch all the context you might need"

  — [12-factor-agents](https://github.com/humanlayer/12-factor-agents)
- **[forecast, analyst]** Gartner (June 25, 2025) predicts that more than 40% of agentic AI projects will be canceled by the end of 2027 because of "escalating costs, unclear business value or inadequate risk controls." It warns of "agent washing" and estimates that only about 130 of the thousands of agentic AI vendors are real. Its analyst says current models lack the maturity "to autonomously achieve complex business goals or follow nuanced instructions over time." This is a forecast, not an observed outcome. — [Gartner press release](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027)

### Inferences
- In this lender's case, the existing cron jobs, webhooks, outbox tables and claim primitives should stay the system of record and the control flow. The agent belongs at the exception boundary: reading a counterparty's email or invoice, deciding which of several known next steps applies, and drafting the outbound message. That is exactly the "unstructured data plus nuanced exception judgment" criterion in OpenAI's guide.
- Deadline tracking is mostly deterministic (dates, timers, escalation ladders) and belongs in code. An LLM step helps only in interpreting a reply ("did the wholesaler say they will remit by Friday?") or in drafting a chaser.

### Gaps
- None of these sources gives quantitative evidence comparing workflow designs with agent designs on back-office tasks. The recommendation rests on practitioner consensus, not controlled studies.

---

## 2. Single agent vs multi-agent: when splitting helps or hurts

### Takeaway
The default everywhere is one agent with good tools. Multi-agent designs pay off for breadth-first, parallelizable, read-heavy work such as research. They hurt where subtasks share context and make interdependent decisions, which describes most "act on a case" work. The best academic evidence (MAST) finds that multi-agent systems fail often and mostly for design and coordination reasons. Split only when one agent measurably fails: too much branching logic, overlapping tools, or a context window that overflows.

### Cited Findings
- **[practitioner guidance]** OpenAI: "Our general recommendation is to maximize a single agent's capabilities first. More agents can provide intuitive separation of concepts, but can introduce additional complexity and overhead, so often a single agent with tools is sufficient." It gives two triggers for splitting:
  - **Complex logic:** when prompts carry many if-then-else branches and the templates become hard to scale.
  - **Tool overload:** "The issue isn't solely the number of tools, but their similarity or overlap. Some implementations successfully manage more than 15 well-defined, distinct tools while others struggle with fewer than 10 overlapping tools." Split only if better names, parameters and descriptions don't fix it.

  It describes two multi-agent patterns: a manager that calls other agents as tools, and decentralized peer handoffs. — [OpenAI guide (PDF)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- **[practitioner guidance]** OpenAI's developer docs say to split only when the next branch "truly needs different instructions, tools, or policy." This comes from a search summary and was not verified verbatim. — [OpenAI orchestration docs](https://developers.openai.com/api/docs/guides/agents/orchestration.md)
- **[evidence, internal eval]** Anthropic's multi-agent research system (June 13, 2025): a lead agent on Claude Opus 4 with Sonnet 4 subagents beat single-agent Opus 4 by 90.2% on Anthropic's internal research eval. Other measured findings:
  - On BrowseComp, token usage alone explained about 80% of performance variance.
  - Agents use about 4× the tokens of a chat interaction, and multi-agent systems about 15×.
  - Multi-agent works for "breadth-first" parallel queries and for information larger than one context window.
  - It is a poor fit where "all agents need shared context or have many dependencies between them," which includes most coding.
  - It is "only economically viable" when the task's value justifies the token cost.

  — [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)
- **[practitioner guidance]** Cognition's "Don't Build Multi-Agents" (Walden Yan, June 12, 2025) gives two principles: "Share context, and share full agent traces, not just individual messages," and "Actions carry implicit decisions, and conflicting decisions carry bad results." In its Flappy Bird example, parallel subagents produced mismatched parts. It recommends a "single-threaded linear agent" (it "will get you very far"), plus history compression for long tasks, which it calls "hard to get right." It describes Claude Code's subagents as answering narrow questions rather than acting in parallel. — [Cognition](https://cognition.com/blog/dont-build-multi-agents)
- **[evidence, academic]** "Why Do Multi-Agent LLM Systems Fail?" (Cemri, Pan, Yang et al., UC Berkeley; arXiv 2503.13657, revised Oct 2025; listed as a NeurIPS 2025 poster):
  - **Data:** 1,642 annotated traces from 7 open-source multi-agent frameworks.
  - **Taxonomy (MAST):** 14 failure modes in 3 categories, with human inter-annotator κ = 0.88.
  - **Failure rates:** 41% to 86.7% across the systems, often with "minimal" gains over single-agent or best-of-N baselines.
  - **Largest failure modes by share:**
    - step repetition: 15.7%
    - reasoning-action mismatch: 13.2%
    - unaware of termination conditions: 12.4%
    - disobeying the task specification: 11.8%
    - incorrect verification: 9.1%
    - no or incomplete verification: 8.2%
  - **Approximate category shares** (summed from the mode figures): system design about 44%, inter-agent misalignment about 32%, task verification about 24%.
  - **Interventions:** better role specifications gave +9.4% task success on ChatDev, and an added high-level verification step gave +15.6%. These helped but did not fix the problem.
  - **Conclusion:** failures stem mainly from system design and coordination, and better models alone will not fix them.

  — [arXiv 2503.13657v3](https://arxiv.org/html/2503.13657v3); [NeurIPS listing](https://neurips.cc/virtual/2025/poster/121528)
- **[practitioner guidance]** 12-Factor Agents, Factor 10, "Small, Focused Agents": keep each agent to roughly "3-10, maybe 20 steps max," because "As context grows, LLMs are more likely to get lost or lose focus." The agents are "just one building block in a larger, mostly deterministic system." This differs from multi-agent chat: the small agents are separate LLM steps placed inside deterministic code, not agents talking to each other. — [12-factor-agents, factor 10](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-10-small-focused-agents.md)
- **[practitioner guidance]** Anthropic's context-engineering post (Sep 29, 2025) endorses sub-agents with clean context windows that return condensed summaries (about 1,000–2,000 tokens) to a lead agent. It also warns that "bloated tool sets" with overlapping functions create ambiguous choices. — [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- **[vendor claim]** Allianz's "Project Nemo" (food-spoilage claims, Australia, launched July 2025) uses seven agents, covering planning, coverage, weather verification, fraud, payout calculation, audit and a security guardrail agent. A human makes the final payout decision. Allianz reports an 80% cut in processing and settlement time and deployment in under 100 days, both self-reported. — [Allianz](https://allianz.com/en/mediacenter/news/articles/251103-when-the-storm-clears-so-should-the-claim-queue.html)

### Inferences
- The guidance reconciles once two kinds of "multiple agents" are separated:
  1. Several LLM roles inside one deterministic pipeline (Allianz's pattern, and 12-factor's "small focused agents"). These are effectively workflow steps, and they are fine.
  2. Several autonomous agents coordinating with each other on one case. This is what MAST and Cognition warn against.
- For a disbursement or notice exception, the case is one shared context in which every action depends on the previous ones. That favors one agent per case type, or a single agent, not a team of collaborating peers.
- Sensible reasons to split here: different security or privilege boundaries (a read-only investigator vs. a drafting agent that can send email), different counterparty channels with very different tools, or evidence that one prompt has grown too many conditional branches. Org-chart analogies ("a notices agent, a disbursement agent, an escalation agent") are not a good reason on their own.
- In this company's own codebase, the intake agents (wholesaler, agency, demo) are already separate managed agents that share a deterministic core (pricing and materialization). That is the "separate small agents around a shared deterministic core" pattern, and it is a reasonable template.

### Gaps
- MAST studied open-source coding and math frameworks, not business-operations agents, so how well its failure rates transfer to ops is unverified.
- I found no controlled study comparing single-agent and multi-agent designs on back-office exception handling.
- I could not retrieve OpenAI's developer docs on splitting verbatim.

---

## 3. State and case management: per-case state, queues, idempotency, resumability, cases that wait days or weeks

### Takeaway
Production practice keeps case state in the application's own database or a durable-execution engine, never only in the LLM's context. The agent run is a short, resumable step, a "stateless reducer" over a stored case record. Waiting on a counterparty for days is a durable timer or signal, not a live loop. Human approvals go to a queue or inbox and come back as an event that resumes the case.

### Cited Findings
- **[practitioner guidance]** 12-Factor Agents recommends these factors for state handling:
  - "Unify execution state and business state" (Factor 5)
  - "Launch/Pause/Resume with simple APIs" (Factor 6)
  - "Contact humans with tool calls" (Factor 7)
  - "Make your agent a stateless reducer" (Factor 12): the next step is computed from stored state plus a new event.

  — [12-factor-agents](https://github.com/humanlayer/12-factor-agents)
- **[evidence/practitioner]** Anthropic's lessons from running its multi-agent system in production:
  - Errors compound in stateful, long-running agents, so the system should resume from the point of failure rather than restart, using retry logic and regular checkpoints.
  - Telling the agent that a tool is failing and letting it adapt "works surprisingly well."
  - Full tracing of decision patterns helped diagnose failures.
  - Rainbow deployments keep running agents from being broken mid-flight.

  — [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)
- **[vendor docs]** Temporal's human-in-the-loop cookbook pauses an agent workflow until a human approves through a Signal. Waits can last "hours, days, or indefinitely," and consume no compute while waiting. A Temporal blog (Aug 2026) shows an `ask_human` tool that suspends the graph on a durable Signal with a `wait_condition` timeout, arguing that a crash or deploy should not lose a multi-day wait. — [Temporal cookbook](https://docs.temporal.io/ai/cookbook/human-in-the-loop-python); [Temporal blog](https://temporal.io/blog/durable-flexible-multi-agent-systems)
- **[vendor docs]** LangGraph's `interrupt()` needs a checkpointer and can pause a graph indefinitely until it is resumed by thread ID. The resume value becomes the return value of `interrupt`. Production use requires a database-backed checkpointer. The documented patterns are approve/reject, edit state, and gating sensitive tool calls. — [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts); [LangGraph HITL](https://docs.langchain.com/oss/python/langgraph/human-in-the-loop)
- **[vendor docs]** Claude Managed Agents (public beta from about April 2026) is built on agents, environments and sessions. Sessions are stateful and resume after pauses, with history, sandbox state and outputs kept server-side, and persistent memory reportedly followed shortly after launch. Zero Data Retention does not apply except for self-hosted deployments. The launch date and beta status come partly from third-party write-ups. — [Claude docs](https://platform.claude.com/docs/en/managed-agents/overview); [Anthropic engineering](https://anthropic.com/engineering/managed-agents); [InfoQ](https://infoq.com/news/2026/04/anthropic-managed-agents)
- **[practitioner guidance]** Anthropic's context-engineering post recommends "structured note-taking": the agent writes durable notes or to-dos outside its context and reads them back later. It also recommends compaction for long histories. — [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

### Inferences
- The lender already runs the right substrate: outbox tables, atomic `claimColumn` claims, deterministic idempotency keys, crons that sweep "ready" rows, and Slack alerts deduped by a unique event row. Its portal's agent infrastructure also notes that a custom tool can be dispatched twice for the same tool-use ID, so side-effecting tools must be idempotent per tool call.
- A natural design is a `servicing_cases` table (or one per exception type). Each row would hold the case type, the loan or agreement, its state, the counterparty, a `next_action_at` deadline, an escalation level, an owner, and an append-only event log. Then:
  1. A cron or webhook wakes a case when its deadline passes or a counterparty event arrives (an inbound email, an MT webhook, an uploaded invoice).
  2. A short agent run reads the case and its events and proposes the next action.
  3. Deterministic code validates the proposal and executes it through the existing idempotent paths, or files it to a human approval queue in Slack or the admin UI.
- With that design, durable waiting comes from rows and timers the team already understands, so Temporal is optional at this scale. Managed Agents sessions are suitable for individual runs, but they should not be the only place a multi-week case lives.
- Keep the LLM out of timer arithmetic. Statutory deadlines (for example NOITC/NOC timing) should be computed in code and only explained by the agent.

### Gaps
- I found no published case study of a small lender running multi-week counterparty-wait cases on an agent platform.
- I did not retrieve LangChain's "Agent Inbox" or "ambient agents" material directly (search returned only interrupt docs), so that pattern is described here from the general HITL docs.

---

## 4. Tool design for ops agents: reads vs writes, narrow tools vs SQL, MCP, context, runbooks

### Takeaway
Give the agent a small set of narrow, task-shaped tools rather than raw API wrappers or open SQL. Read tools can be broad. Write tools should be few, idempotent, risk-rated, and gated by deterministic validation or human approval. Context should be curated and minimal. Runbooks and skills belong in the prompt or loaded on demand, not left for the agent to infer.

### Cited Findings
- **[practitioner guidance]** Anthropic's "Writing effective tools for AI agents" (Sep 11, 2025):
  - Don't wrap every endpoint. Prefer one task-level tool (`schedule_event` over `list_users`, `list_events` and `create_event`), and `search_logs` over `read_logs`.
  - "Make sure each tool you build has a clear, distinct purpose."
  - Namespace tools by service and resource.
  - Return human-readable context rather than UUIDs, with a `response_format` of concise or detailed.
  - Use pagination, filtering and truncation, and write specific, actionable error messages.
  - Prompt-engineer each description as for a new hire, with strict schemas and unambiguous parameter names (`user_id`, not `user`).
  - Evaluate with realistic multi-step tasks that have verifiable outcomes, analyze transcripts, and use held-out sets. Prototype tools as a local MCP server.

  — [Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents)
- **[practitioner guidance]** "Building effective agents" (Appendix 2) says to give the agent-computer interface the same care as a human UI and to "poka-yoke" tools so mistakes are hard to make. Its example: requiring absolute file paths eliminated a whole class of errors. — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- **[practitioner guidance]** OpenAI classifies tools as data, action and orchestration tools. It recommends rating every tool's risk as low, medium or high "based on factors like read-only vs. write access, reversibility, required account permissions, and financial impact," and using those ratings to trigger "pausing for guardrail checks before executing high-risk functions or escalating to a human." It names two triggers for human intervention:
  1. "Exceeding failure thresholds" (limits on retries or actions).
  2. "High-risk actions: Actions that are sensitive, irreversible, or have high stakes should trigger human oversight until confidence in the agent's reliability grows. Examples include canceling user orders, authorizing large refunds, or making payments."

  — [OpenAI guide (PDF)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- **[practitioner guidance]** Anthropic's context-engineering guidance:
  - Context rot: recall degrades as the context fills, so aim for "the smallest set of tokens" that makes the desired outcome likely.
  - Keep a "minimal viable set of tools."
  - Mix just-in-time retrieval (lightweight references loaded at runtime) with pre-fetching.

  12-Factor's "pre-fetch all the context you might need" and "own your context window" make the same point. — [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents); [12-factor-agents](https://github.com/humanlayer/12-factor-agents)
- **[vendor claim / governance]** Ramp's AP agents (launched Oct 2025) code invoices, check for fraud, recommend approvals and complete card payments. Ramp's own best-practices piece says such tools work best "alongside your existing internal controls." Metrics are self-reported. — [Ramp launch](https://ramp.com/blog/ramp-ap-agents-announcement); [CPA Practice Advisor](https://www.cpapracticeadvisor.com/2025/10/07/ramp-launches-accounts-payable-agents/170422/); [Ramp best practices](https://ramp.com/blog/agentic-ai/best-practices-for-ap-agents)

### Inferences
- Narrow read tools for this domain might include: `get_case`, `get_loan_servicing_snapshot` (NLS-synced fields), `get_disbursement_status` (outbox, payouts, gate evaluation with reasons), `get_counterparty_thread`, `list_notices_for_loan`, and `get_deadline_schedule`.
- A small number of write tools can propose or execute within limits: `draft_counterparty_email`, `request_human_approval`, `set_case_next_action`, `record_case_note`, and `escalate`. Money movement and statutory mail should stay behind the existing deterministic gates (`evaluateReleaseGate`, claim markers, side-effect mode). The agent should only request them.
- Raw SQL is risky for an agent in this domain. The lender's tables hold several overlapping "partner" concepts (`intake_partners`, `partners`, `wholesalers`) and mix live and test rows. That is exactly the "overlapping tools and ambiguous concepts" failure that OpenAI and Anthropic describe. A read-only SQL tool could suit an internal analyst agent (Marvin-style), but not an agent that acts on cases.
- Runbooks fit naturally as Claude Agent Skills or system-prompt sections per exception type, for example "a gross credit held because the payee account is unverified" or "a NOPFA held for an unmatched carrier." Each would list the known resolutions and the escalation ladder.

### Gaps
- I found no quantitative study comparing narrow tools with SQL access for ops agents. The guidance is qualitative.
- MCP-specific security incidents in ops deployments were not researched here.

---

## 5. Real-world case studies of agents in back-office operations (2024–2026)

### Takeaway
Credible, specific evidence of autonomous agents running back-office exceptions is thin. Most reported wins are self-reported by vendors and come from narrow, high-volume, low-dollar tasks where a human keeps the final money decision (Allianz, Ramp, Hexaware). The best-documented cautionary tale is Klarna's partial reversal of AI-first customer service over quality. Nothing comparable surfaced for loan-servicing exceptions at small lenders.

### Cited Findings
- **[company statements / press]** Klarna:
  - It earlier claimed its AI assistant did the work of about 700 agents and cut resolution time from 11 minutes to 2.
  - In May 2025 its CEO told Bloomberg the company was recruiting human agents again because the AI-heavy approach led to "lower quality," and called cost "a too predominant evaluation factor."
  - Klarna frames the change as a "dual-track" rebalancing and says it is "still AI-first."

  — [Entrepreneur](https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396); [Fortune](https://dc.fortune.com/2025/05/09/klarna-ai-humans-return-on-investment/); [Tech.co](https://tech.co/news/klarna-reverses-ai-overhaul); [CX Today](https://www.cxtoday.com/contact-center/klarna-grapples-with-ai-led-customer-service-pivots-to-an-uber-type-of-setup/)
- **[vendor claim]** Allianz Project Nemo: seven agents in a pipeline with a human final payout decision, a reported 80% cut in claims processing and settlement time, and launch in under 100 days. It is limited to low-value food-spoilage claims (around A$500). — [Allianz](https://allianz.com/en/mediacenter/news/articles/251103-when-the-storm-clears-so-should-the-claim-queue.html); [Coverager](https://coverager.com/allianz-introduces-agentic-ai-to-speed-up-food-spoilage-claims/)
- **[vendor claim]** Ramp AP agents (Oct 2025) handle invoice coding, fraud flags, approval recommendations and card payments. The launch post cites internal September 2025 data, which is self-reported. Ramp's controller-facing agents launched in July 2025. — [Ramp](https://ramp.com/blog/ramp-ap-agents-announcement); [PYMNTS](https://www.pymnts.com/news/artificial-intelligence/2025/ramp-adds-ai-agents-invoice-coding-approval-payment-processing/)
- **[vendor claim]** Hexaware runs post-funding mortgage loan reviews for a GSE. It reports audit time falling from about 90 to about 9 minutes per loan, with humans intervening only below confidence thresholds. — [Hexaware case study](https://hexaware.com/case-study/agentic-ai-for-post-funding-mortgage-loan-reviews/)
- **[vendor claim]** LoanPro with AWS (2026) built a multi-agent servicing assistant that gives staff borrower context and suggested next steps, with call times reported down by up to 15%. It assists agents rather than handling exceptions on its own. — [AWS ML blog](https://aws.amazon.com/blogs/machine-learning/how-loanpro-built-an-agentic-ai-loan-servicing-assistant-with-amazon-bedrock-agentcore/)
- **[consultancy view]** BCG argues that agents free staff for "discrepancies, exceptions, and higher-risk cases." This is a forecast. In bank loan reviews, humans still make the final loss call because regulators need explainability. — [BCG PDF](https://web-assets.bcg.com/pdf-src/prod-live/how-retail-banks-can-put-agentic-ai-to-work.pdf); [Thomson Reuters](https://tax.thomsonreuters.com/news/banks-are-using-ai-to-review-loans-but-humans-still-make-the-final-loss-call/)
- **[forecast]** Gartner predicts that more than 40% of agentic projects will be canceled by 2027 (see section 1). — [Gartner](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027)

### Inferences
- The successful deployments share a shape: a narrow exception type, a deterministic pipeline with LLM judgment steps, a human holding the irreversible money or legal step, and success that is easy to measure. That maps onto this lender's situation and argues for starting with one exception type. A "held disbursement waiting on payee verification or invoices" queue, or "carrier unmatched, NOPFA held," would be good candidates. A general "servicing agent" would not.
- Klarna's lesson for a lender with real counterparties is to judge the agent on resolution quality and counterparty experience, not on headcount or speed. It also shows the value of keeping a human path that is easy to fall back to.

### Gaps
- I found no independently verified results for agentic loan-servicing exception handling at small or mid-size lenders.
- Stripe, Brex and Mercury ops-agent engineering write-ups and ServiceNow or Salesforce Agentforce back-office outcome data were not retrieved within this research budget. The report writer should treat those companies as uncovered rather than negative.
- Public rollback stories other than Klarna's were not found.
