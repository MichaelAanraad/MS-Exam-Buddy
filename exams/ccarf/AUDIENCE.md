# CCAR-F: audience and exam-specific rules

**Source of the objectives:** the official *Claude Certified Architect - Foundations
Exam Guide* (version 0.2, last updated 30 June 2026). The 30 objectives in
`objectives.py` are its 30 task statements, with their official titles; the domain
weights are the guide's. The guide itself is not in this repository. The 29
objectives from the score report of 30 November 2026 that the bank was first
aligned to are kept in `objectives.py` (`SCORE_REPORT`), mapped to the task
statement each one belongs to.

Audience (foundations level): a solution architect who designs and implements
production applications with Claude, with about six months of hands-on
experience with the Claude API, the Claude Agent SDK, Claude Code and the Model
Context Protocol (MCP). The candidate:

- builds agentic applications with the Agent SDK: agentic loops, multi-agent
  orchestration, subagent delegation, tool integration and hooks;
- configures Claude Code for team workflows: CLAUDE.md files, rules, skills and
  slash commands, MCP servers, plan mode, non-interactive use in CI/CD;
- designs MCP tool and resource interfaces for backend systems;
- engineers prompts that produce reliable structured output (JSON schemas via
  tool use, few-shot examples, extraction patterns);
- manages context across long documents, multi-turn conversations and
  multi-agent handoffs;
- makes escalation and reliability decisions: error handling, human review,
  self-evaluation.

## The real exam

- 60 multiple-choice questions in 120 minutes, each with **one correct answer
  and three plausible incorrect options**; every question must be answered.
- Scenario-based: 4 scenarios drawn at random from 6, each framing a set of
  questions. The six public scenarios: customer support resolution agent, code
  generation with Claude Code, multi-agent research system, developer
  productivity with the Agent SDK, Claude Code for continuous integration,
  structured data extraction.
- Scaled score 100-1,000, pass at 720.

## Writing rules for this exam

- **Original questions only.** Build from the public guide and the public
  documentation. Never use, extend or paraphrase recalled exam content, and do
  not copy or reword the guide's sample questions; they only calibrate style,
  depth and distractor quality.
- **Format:** new questions are `single` (four choices, one key), as on the real
  exam. The bank still holds some older `multi` items.
- **Style:** a short scenario, then one question sentence in the guide's tone
  ("What is the most likely root cause?", "Which approach should you take?",
  "What is the most effective way to ...?"). No contractions, plain ASCII in stem
  and choices. Distractors are real alternatives a candidate with incomplete
  experience would pick: a prompt-only fix where a deterministic one is needed,
  an over-engineered fix where a first step is asked, the wrong component blamed,
  a real feature at the wrong scope. No invented flags, files or settings unless
  the explanation says they do not exist and that is what is being tested.
- **Explanations:** `explanation` names the key and why it fits the stem's
  constraints; new questions also have a `rationale` per choice ("Correct: ..." /
  "Incorrect: ..."), saying what the option does and why it does not fit here.
- **Depth:** foundations. Test design decisions and tradeoffs, not trivia. Prefer
  stable concepts over exact parameter names; name model tiers (Opus, Sonnet,
  Haiku), never version strings.
- **Code language:** Python for SDK snippets; JSON for schemas, `.mcp.json`
  and settings; shell for Claude Code CLI lines. Keep snippets short and verified.
- **Products and names (current):** Claude API (Messages API, tool use,
  `tool_choice`, `stop_reason`, Message Batches API), Claude Agent SDK (agent
  loop, `AgentDefinition`, subagents, hooks, sessions), Claude Code (CLAUDE.md,
  `.claude/rules/`, skills, slash commands, subagents, hooks, plan mode, `-p`),
  Model Context Protocol (tools, resources, `isError`).
- **Where the current docs differ from the guide (checked December 2026), follow
  the docs:**
  - the subagent tool is now named **Agent** (Task is still accepted as an
    alias): do not make a question depend on the tool name;
  - `allowedTools` (Agent SDK) and skill `allowed-tools` pre-approve tools, they
    do not restrict them; a subagent's `tools` list and skill
    `disallowed-tools` restrict;
  - `/memory` lists and opens memory files; `/context all` shows which memory
    files loaded;
  - `claude -p` loads CLAUDE.md unless `--bare` is passed, and the docs say
    `--bare` may become the default for `-p`: re-check questions that rely on
    CI reading CLAUDE.md;
  - forced `tool_choice` (`any` or a named tool) is rejected by some current
    models and with extended thinking: say "a model that supports forced tool
    use" where it matters;
  - MCP protocol errors cover unknown tools, malformed requests and server
    errors; invalid input and business failures are tool execution errors with
    `isError: true`.
- **Out of scope (from the guide):** fine-tuning, API authentication and billing,
  hosting MCP servers, model internals and training, embeddings and vector
  databases, computer use, vision, streaming, rate limits and pricing
  calculations, OAuth and key rotation, cloud-provider configuration,
  benchmarking, prompt caching details, tokenization.
- **References:** `ref` is a page you actually fetched on a site in
  `REF_PREFIXES` (platform.claude.com, code.claude.com, docs.claude.com,
  modelcontextprotocol.io, anthropic.com, claude.com). Never invent a URL, and
  never use a bare site root. If a fact cannot be verified there, do not test it.
