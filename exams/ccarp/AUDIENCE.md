# CCAR-P: audience and exam-specific rules

**Source:** Claude Certified Architect - Professional Exam Guide, version 1.1, effective 7 December 2026
(sections 1, 3, 4 and 5). The domains, weights and skill titles in `objectives.py` are the official ones; the text
after each skill title paraphrases the official description. The guide itself is not in this repository.

## Audience (professional level)

A mid- to senior-level technical professional who owns, or significantly contributes to, the full lifecycle of a
Claude solution in production: solution architects, AI/ML engineers, technical leads and senior software engineers
who work where business requirements meet technical implementation. Typically three or more years of systems
architecture or platform engineering, at least six months of hands-on production work with Claude, and solid
software engineering practice (modular design, separation of concerns, scalability).

They translate business problems into Claude architectures: model and deployment-surface selection, prompt and
context engineering, orchestration of tools and agents, retrieval, evaluation and observability, and security,
compliance and governance built into the design. They lead architecture decisions, advise clients and internal
teams, discuss attack surfaces and risk with security, legal and executive stakeholders, debug complex systems from
logs and traces, review code and architecture diagrams, and guide teams through production deployment. Industries:
financial services, healthcare, retail, technology, education and government.

They work daily with the Claude Developer Platform, Agent Skills, Claude Code and the Claude Agent SDK, the Model
Context Protocol, and Claude Managed Agents, and know how the Anthropic API differs from Amazon Bedrock, Google
Vertex AI and Microsoft Foundry. They are at home in regulated enterprises with data residency and audit
obligations, multi-tenant SaaS, CI/CD pipelines, retrieval infrastructure, observability and evaluation tooling,
and enterprise identity and secrets management. The scope of the Foundations exam (CCAR-F) is assumed knowledge.

## How to write for this exam

- **Depth: professional.** Test judgment under constraints, not recall: trade-offs between options that are all
  reasonable in general, diagnosis from an artifact (a trace, log excerpt, eval result table, configuration file,
  draft SLA, architecture decision record, handoff checklist), and which control fixes a failure *without*
  introducing a new one. Every wrong choice is a real, sensible option that a specific stated constraint rules out.
  "easy" at this level still means a realistic scenario with one decisive constraint.
- **Every question is its own scenario.** The real exam is "scenario-based multiple-choice; each item states how
  many responses to select". Like the guide's sample items, each stem gives an organization, a system, its
  constraints and an observation, then asks one question. There are no shared case studies for this exam.
- **Question types:** `single` (four choices, one answer) and `multi` (five choices, two or three answers, the stem
  says how many: "Which two actions should the architect take? Each correct answer presents part of the solution.").
  No order, drag-and-drop, drop-down, yes/no or series items: the real exam has none.
- **Artifacts in the stem** go in a fenced block: Python, JSON or YAML configuration, `settings.json`, log or trace
  lines, a small results table in plain text. Keep them short and realistic. Code is Python only.
- **Products and names (current):** Claude Developer Platform, Messages API, Message Batches API, prompt caching,
  extended thinking and effort, structured outputs, tool use, context editing, the memory tool, compaction, Agent
  Skills, Claude Code (CLAUDE.md, settings and managed settings, permission modes, hooks, subagents, plugins and
  marketplaces, headless mode), Claude Agent SDK, Claude Managed Agents, Model Context Protocol (MCP), Amazon
  Bedrock, Google Vertex AI, Microsoft Foundry. Name model tiers (Opus, Sonnet, Haiku), never version strings or
  model IDs.
- **Grounding:** there is no Microsoft Learn for this exam. Verify every correct answer, and every factual claim in
  an explanation, against the public documentation with WebFetch or WebSearch, on the sites in `REF_PREFIXES`
  (platform.claude.com, docs.claude.com, code.claude.com, modelcontextprotocol.io, anthropic.com, claude.com).
  `ref` is a page you actually fetched. The documentation has moved over time; use current URLs. If a fact cannot
  be verified, do not test it. Design judgment that the docs support in principle (idempotency, least privilege,
  gates before irreversible actions) is fine; exact limits, prices and parameter names only when a fetched page
  states them.
- **Explanations:** full per-choice `rationale` ("Correct:" / "Incorrect:"), as in `CONVERT.md` Task B: what the
  option does, the stem constraint that rules it out, and when it would be the right answer.
- **Confidentiality:** all content of the real exam is Anthropic's confidential property. Write only from the public
  guide and public documentation. Never use, extend or paraphrase recalled exam content. The guide's three sample
  items calibrate style and depth; do not reuse their scenarios (contract-analysis residency, double-paid expense
  reimbursements, the six-step account-change approval gate), not even reworded.
