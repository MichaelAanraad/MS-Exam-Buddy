# CCDV-P: audience and exam-specific rules

**Source:** the official exam guide *Claude Certified Developer - Professional*, version 1.0, effective
November 2026 (sections 1, 3, 4 and 5). The eight domains, their weights and the skill titles in
`objectives.py` come from that guide. The guide is not in this repo; candidates download it from the Anthropic
Partner Academy. This file overrides the generic (Microsoft) examples in `BRIEF.md`, `WRITE.md`, `VERIFY.md`,
`DISTRACTORS.md` and `CONVERT.md`.

## Who the exam is for

The certification validates that a person can **operate** Claude-powered applications, agents and workflows in
production at scale. It builds on the Developer - Foundations scope, which is assumed knowledge: building and
shipping is the starting point here, not the subject.

The candidate is a senior or staff software engineer, a platform or site reliability engineer who extends that
practice to LLM systems, or a solutions engineer, and is accountable for the reliability, quality, cost and safety
of live Claude systems that serve real users. They own uptime and quality SLOs, respond to incidents, control spend
across applications and tenants, harden agentic systems against adversarial input, and increasingly direct fleets
of coding agents that do engineering work under their supervision. Typical settings are healthcare, financial
services, government and enterprise SaaS, where reliability and security expectations are high.

They work daily with the Claude APIs and SDKs (Messages API, Claude Agent SDK, Claude Managed Agents), with
Claude Code and MCP, and know how first-party API deployments differ from cloud-platform deployments. They are at
home in observability stacks, CI/CD pipelines with automated evaluation gates, and multi-tenant enterprise
environments with quota, isolation and cost-allocation requirements. They have run at least one tool-using agent
in production, not only a chatbot or summarizer.

What the credential says its holder can do: instrument Claude systems (tracing, metrics, logging) and monitor
quality, cost and drift; diagnose complex failures across multi-turn and multi-agent systems and lead incident
response; engineer evaluation systems (calibrated LLM-as-judge, regression suites, CI/CD gates); design resilient,
high-throughput integration layers with progressive delivery of prompt and model changes; design context, memory
and retrieval architectures; optimize cost and latency at fleet scale; implement layered runtime guardrails and
defense in depth for tool-using agents; orchestrate durable multi-agent systems; and operate fleets of coding
agents for software delivery.

## Exam format (guide section 4)

70 items, of which 60 are scored and 10 are unscored; 120 minutes; scenario-based multiple-choice and
multiple-response items, and each item states how many responses to select; passing score 720 on a scale of
100-1,000. The guide names no shared scenarios: every item carries its own. The simulation in this repo draws 70
standalone questions weighted by domain and scores all of them.

## Rules for writers

- **Original questions only.** Build from the public documentation and the blueprint. All real exam content is
  confidential: never use, extend or paraphrase recalled exam content, and never copy or reword the guide's
  sample questions. If you know the guide's three samples, do not write an item on the same situation with the
  same answer; the blueprint topic itself stays in scope, from a different angle.
- **Depth: professional.** The candidate already knows what each feature is. Do not ask "which feature does X?".
  Ask what an owner of a live system should decide: a tradeoff under stated constraints (SLO, budget, privacy,
  tenant isolation, rollout risk), a diagnosis from evidence, the first or next operational step, or which control
  actually closes a failure path. Every item is a production scenario with **evidence** in the stem: numbers from
  a dashboard, a trace or log excerpt, stop reasons, cache or token counters, eval or judge-agreement figures, a
  cohort breakdown, a timeline of an incident, a diff of a prompt or configuration.
- **Item shape (as in the guide's samples):** three to six sentences of scenario, then one question sentence.
  Choices are full actions or conclusions of similar length, each with its reasoning ("..., so that ...",
  "..., because ..."), not bare feature names.
- **Question sentence:** `validate.py` requires What/Which/How ... should ...? ("Which change should the team
  make?", "What should the on-call engineer do first?", "Which two controls should you add?").
- **Distractors are what a competent engineer might really do.** Use the realistic wrong moves of operations
  work, each ruled out by evidence or a constraint in the stem: treating the symptom (more retries, a bigger
  model, a stronger prompt) when the evidence points to a different layer; a step that is right later but not
  first; detection where prevention is required (or the reverse); a prompt-level instruction where only a
  deterministic control outside the model is enforceable; a fix at the wrong layer (model versus harness versus
  tool versus data); an optimization that moves the bottleneck or breaks another stated constraint. No absurd
  or destructive options, and the key is not the only careful-sounding choice.
- **Item types:** `single` (4 choices, 1 answer) and `multi` (5 choices with 2 answers, or 6 choices with 3;
  "Which two ... should ...?" / "Which three ... should ...?" plus "Each correct answer presents a complete
  solution." or "... part of the solution."). About one in five questions is `multi`. No other types: the real
  exam has only multiple-choice and multiple-response items.
- **Difficulty labels** (one third each per skill, as `validate.py` checks), all at professional level:
  **easy** = one decisive piece of evidence or one constraint; **medium** = two constraints or two pieces of
  evidence that must be combined; **hard** = diagnosis from a trace, log or metrics excerpt with a misleading
  first reading, a tradeoff between conflicting constraints, or multiple-response.
- **Evidence format:** short excerpts in a fenced block (plain ASCII): JSON log events, span lists with
  durations and token counts, tables of metrics per cohort or per model version. Keep field names generic or
  taken from the documentation; do not present invented field names as real product fields.
- **Evidence must add up** (lessons from the pilot group): recompute every aggregate, rate and amplification
  figure from the stem's own numbers; give the key the same "..., because ..." form as the distractors; when the
  best real-world fix is deliberately not offered, state the constraint that excludes it; and do not claim that
  a pinned model ID never changes behavior (the documentation says the weights are fixed, serving can change).
- **Scenario openers:** describe the role and the system as the guide does ("A platform team runs...",
  "An on-call engineer is paged..."). A fictional company from the WWL list in `BRIEF.md` is fine; never a real
  company. Vary the industry over healthcare, financial services, government and enterprise SaaS, and vary the
  system: customer-facing assistant, document pipeline, internal tool-using agent, multi-agent research or
  operations system, coding-agent fleet.
- **Stable facts:** prefer design judgment and documented behavior over exact parameter names; name model tiers
  as the current documentation does (Haiku, Sonnet, Opus and any tier the docs list above them), never version
  strings; no prices and no exact limits unless the documentation states them and they are central to the skill.
- **General operations practice** (SLOs, error budgets, circuit breakers, canary rollout, postmortems, sampling,
  A/B tests) is in the blueprint. Test it only as applied to a Claude system, and anchor the key in a fact or
  recommendation that an Anthropic page supports (for example an engineering article or the documentation of
  the feature involved). If no page on the allowed sites supports the key, do not test it.
- **Code language:** Python for code; JSON for API requests, tool schemas, log events and configuration
  (`settings.json`, `.mcp.json`). Snippets only when the syntax is verified in the documentation.
- **Explanations:** every question has an `explanation` (2-4 sentences on the underlying concept, so the learner
  can answer a different question on the same topic) and a `rationale` per choice ("Correct: ..." /
  "Incorrect: ...": what the option does, the evidence or constraint in the stem that rules it out, and when it
  would be right), 150-350 characters each.

## Products and names (current)

Claude Developer Platform, Claude Console, Messages API, Message Batches API, Files API, prompt caching, adaptive
thinking, effort, structured outputs, citations, tool use (client tools, server tools, tool search, programmatic
tool calling), context editing, compaction, the memory tool, stop reasons, rate limits and service tiers, the
Usage and Cost API, Claude Agent SDK (agents, subagents, hooks, permissions, sessions, checkpointing), Claude
Managed Agents, Claude Code (CLAUDE.md, settings.json and managed settings, permission modes, headless mode,
Skills, plugins, hooks, subagents, worktrees, sandboxing, GitHub Actions, OpenTelemetry monitoring, LLM gateway
configuration), Model Context Protocol (tools, resources and prompts; stdio and Streamable HTTP transports;
authorization), and the cloud platforms: Claude in Amazon Bedrock, Claude on Google Cloud Vertex AI and Claude in
Microsoft Foundry. Use the names the current documentation uses; if a name above has changed, the documentation
wins.

## References and grounding

The Microsoft Learn tools named in the generic briefs do not apply. Verify every key with WebFetch or WebSearch
against the public pages on the sites in `REF_PREFIXES` (platform.claude.com, code.claude.com,
modelcontextprotocol.io, anthropic.com including its engineering articles, claude.com). `ref` is a page you
actually fetched. The documentation has moved over time: use current URLs (platform.claude.com/docs/en/...,
code.claude.com/docs/en/...). If a fact cannot be verified there, do not test it.
