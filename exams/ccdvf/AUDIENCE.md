# CCDV-F: audience and exam-specific rules

**Source:** the official exam guide *Claude Certified Developer - Foundations*, version 1.1, effective
7 December 2026 (sections 1, 3, 4 and 5). The eight domains, their weights and the skill titles in
`objectives.py` come from that guide. The guide is not in this repo; Anthropic publishes the credential at
`STUDY_GUIDE` and candidates download the guide from the Anthropic Partner Academy.

## Who the exam is for

The certification validates that a developer can build and ship production-grade applications, agents and
workflows on Claude: integrate Claude through the Messages API and SDKs, build agents and workflows with the
Claude Agent SDK, use Claude Code to modernize and extend codebases, engineer prompts and context, build custom
tools and MCP servers, select models and manage tokens for cost and latency, evaluate and debug failure modes, and
apply secure-by-design principles throughout.

The candidate is a software engineer, AI/ML engineer, full-stack or backend developer, or solutions engineer, with
one to five years of software engineering experience and at least six months of hands-on work with Claude. They
build, integrate and ship: they turn technical requirements into working Claude-powered applications. They are
proficient in Python and/or TypeScript, fluent with REST APIs, JSON and CLI tools, and understand LLM fundamentals,
agents, context management and MCP. They work with the Claude Developer Platform (Messages API, Claude Agent SDK,
Claude Managed Agents), with Claude Code on the CLI, desktop, IDE, web and mobile surfaces, and with the Model
Context Protocol, in production codebases, CI/CD pipelines (Git, GitHub Actions) and enterprise settings with
restrictive IT policies. They understand the tradeoffs in model selection (cost, latency, capability) and in
capability mechanism (built-in tools, custom tools, Skills, MCP).

## Exam format (guide section 4)

70 items, of which 60 are scored and 10 are unscored; 120 minutes; scenario-based multiple-choice items, and each
item states how many responses to select; passing score 720 on a scale of 100-1,000. The simulation in this repo
draws 70 standalone questions weighted by domain and scores all of them.

## Rules for writers

- **Original questions only.** Build from the public documentation and the blueprint. Never use, extend or
  paraphrase recalled exam content, and never copy or reword the guide's sample questions; they only calibrate
  style and depth.
- **Depth: foundations, but applied.** Like the guide's samples, most items are short scenarios (a developer or
  team, what they built, the observed symptom, trace, error output, code or usage data) followed by one question.
  Test design judgment and diagnosis: which change fixes the cause, which mechanism fits, which configuration
  applies. Every wrong choice is a real technique that treats a symptom, changes behavior, or solves a
  neighbouring problem, and a constraint in the stem rules it out.
- **Item types:** `single` (4 choices, 1 answer) and `multi` (5 choices, 2 answers, "Which two ... should ...?"
  plus "Each correct answer presents a complete solution." or "... part of the solution."). About one in six
  new questions is `multi`. No other types.
- **Scenario openers:** describe the role or product ("A developer builds...", "A platform team runs...") as the
  guide does; a fictional company name from the WWL list is fine. Never a real company.
- **Code language:** Python for code snippets; JSON for API requests, tool schemas and configuration files
  (`settings.json`, `.mcp.json`). Snippets only when the syntax is verified in the documentation.
- **Stable facts:** prefer concepts and design decisions over exact parameter names; name model tiers (Haiku,
  Sonnet, Opus, Fable), never version strings, and do not call Opus the most capable tier (the current docs list
  Fable above it); no prices, no exact limits unless the docs state them and they are central to the skill.
- **Explanations:** every question has an `explanation` (2-4 sentences on the concept) and a `rationale` per
  choice ("Correct: ..." / "Incorrect: ...": what the option does, the stem constraint that rules it out, when it
  would be right), 150-350 characters each (`IMPORTED_SINGLE_EXPLANATION = False`).

## Products and names (current)

Claude Developer Platform, Claude Console, Messages API, Message Batches API, Files API, prompt caching,
adaptive thinking, effort, structured outputs, citations, tool use (client tools, server tools, `tool_choice`),
Claude Agent SDK (agents, subagents, hooks, permissions, sessions), Claude Managed Agents, Claude Code (CLAUDE.md,
settings.json, permission modes, headless mode, Skills, plugins, Rules files, hooks, subagents, slash commands),
Model Context Protocol (MCP servers with tools, resources and prompts; stdio and Streamable HTTP transports;
authorization), and the cloud platforms: Claude in Amazon Bedrock, Claude Models on Google Cloud (formerly
documented as Vertex AI) and Claude in Microsoft Foundry. Use the names the current docs use.

## References

`ref` is a page you actually fetched on one of the sites in `REF_PREFIXES` (platform.claude.com, code.claude.com,
modelcontextprotocol.io, anthropic.com, claude.com). The docs have moved over time: use current URLs
(platform.claude.com/docs/en/..., code.claude.com/docs/en/...). If a fact cannot be verified there, do not test it.
