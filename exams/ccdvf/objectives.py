# Source: official exam guide "Claude Certified Developer - Foundations", version 1.1, effective 7 December 2026
# (exam code CCDV-F). Domains, weights and skill titles are quoted from the guide; the objective text after each
# title condenses the guide's skill description. The guide itself is not in this repo.
EXAM = "CCDV-F"
EXAM_TITLE = "Claude Certified Developer - Foundations"
STUDY_GUIDE = "https://claude.com/resources/articles/four-role-based-claude-certifications"
# Every question has an explanation and a per-choice rationale (kept questions were given one in verification).
IMPORTED_SINGLE_EXPLANATION = False
RELAXED_STYLE = False
REF_PREFIXES = ('https://platform.claude.com/', 'https://docs.claude.com/', 'https://docs.anthropic.com/', 'https://code.claude.com/', 'https://modelcontextprotocol.io/', 'https://www.anthropic.com/', 'https://claude.com/')
CATEGORY = "Anthropic"
LEVEL = 1  # 1 entry/business, 2 associate, 3 expert
CONTENT_DATE = "2026-12"  # month the questions were last checked; the pages warn after six months
# exam simulation as in the guide: 70 scenario-based items (60 scored, 10 unscored), 120 minutes, pass 720 of 1000.
# Every item carries its own scenario, so the simulation draws standalone questions weighted by the domain weights below.
SIM_QUESTIONS = 70
SIM_MINUTES = 120
SIM_PASS = 720

DOMAINS = {
    "1": ("Agents and Workflows", "17%"),
    "2": ("Applications and Integration", "20%"),
    "3": ("Claude Code", "8%"),
    "4": ("Eval, Testing, and Debugging", "10%"),
    "5": ("Model Selection and Optimization", "12%"),
    "6": ("Prompt and Context Engineering", "15%"),
    "7": ("Security and Safety", "8%"),
    "8": ("Tools and MCP", "10%"),
}
# group id: (title, questions per objective, objectives); OVERRIDE holds the real counts
GROUPS = {
    "1.1": ("Agents and Workflows", 17, [
        "Architecture and Runtime Selection: choose a workflow or an agentic architecture for the business requirements, error tolerance and audit constraints, decompose the work into an orchestrator and subagents, and pick a self-hosted harness or a managed, sandboxed agent runtime",
        "Agent SDK Construction and Hooks: build and correct Claude Agent SDK agent definitions, custom agent loops and harnesses, and hook configurations so that required actions run deterministically instead of at the model's discretion",
        "Agent Pattern Diagnosis: diagnose a misbehaving agent from a trace or description, name the missing or misapplied pattern (tool-use loop termination, subagent isolation, memory, context-window management) and select the pattern that corrects it",
    ]),
    "2.1": ("Applications and Integration", 15, [
        "Messages API Mechanics: apply message structure, tool use, streaming, vision, thinking, prompt caching, structured output and stop reasons in application code and API requests, and choose between realtime and batch processing",
        "Application Boundary and Surface Behavior: evaluate how Claude interprets instructions on different surfaces, what content crosses the application boundary, and whether the schema and session decisions meet the stated requirements",
        "Configuration and SDLC Integration: determine the correct configuration from CLAUDE.md files, settings.json, model version pinning, prompt versioning, plugin dependencies and CI integration, and assess how a configuration change affects each environment",
        "Integration Resilience: find the defect in failing integration code and its error output and correct it in line with documented API error semantics: streaming and terminal events, retries and fallbacks per error class (rate limit, overloaded, invalid request, timeout), and Files API ingestion",
    ]),
    "3.1": ("Claude Code", 12, [
        "Claude Code Operation: operate Claude Code across the CLI, desktop, IDE, web and mobile surfaces, including sessions, the CLAUDE.md hierarchy and precedence, settings.json, permission modes, headless and streaming modes, and built-in commands",
        "Claude Code Customization and Extension: choose the extension mechanism that fits a repeatable team workflow (Skill, plugin, Rules file, hook, subagent or slash command), then author and package it for distribution",
    ]),
    "4.1": ("Eval, Testing, and Debugging", 15, [
        "Evaluation Design: construct an evaluation for a stated quality goal with LLM-as-judge harnesses calibrated against human-labeled data, golden sets, regression tests and behavioral checks, and select defensible metrics",
        "Failure-Mode Diagnosis: identify the failure mode in a trace or reproduction (hallucination, refusal, under-acting, context loss, format drift, inconsistent output), isolate whether it comes from the integration layer or the model output, and fix the cause rather than the symptom",
    ]),
    "5.1": ("Model Selection and Optimization", 12, [
        "Generation Mechanics and Model Options: use tokens, context windows, sampling and non-determinism, and model options such as adaptive thinking and effort levels to predict, explain and control an observed behavior",
        "Model Tier Selection and Release Planning: weigh model tiers on quality, latency and cost against the task and its binding constraints, justify the choice, and plan for behavior change across model releases with regression evaluations",
        "Cost Diagnosis and Optimization: find the dominant cost driver in usage or cost data, select the optimization that addresses it (prompt caching with single, layered and rolling breakpoints, batch processing, token budgets) and quantify the expected impact",
    ]),
    "6.1": ("Prompt and Context Engineering", 11, [
        "Context Management for Long-Running Sessions: diagnose context bloat or drift in a long-running session or agent and restore the intended behavior with compaction, tool-output pruning, subagent isolation or a fresh session",
        "Prompt Revision: revise a prompt to close a gap that regression evaluations exposed, using instruction clarity, system-versus-user placement, zero-, single- or multi-shot examples, output constraints and input sanitization, and keep the gap closed",
        "Structured Output and Defensive Parsing: apply structured outputs with strict schema validation, response validation and defensive parsing of free-text fallbacks to protect downstream code from malformed or unexpected output",
        "Grounding and Source Citation: build a request that grounds answers in the supplied documents, cites the source and returns 'not found' when the documents lack the answer, and decide between the full document set in context and retrieval by corpus size, cost and freshness",
    ]),
    "7.1": ("Security and Safety", 8, [
        "Prompt Injection and Jailbreak Defense: analyze the injection and jailbreak exposure of an agent that processes untrusted content and select layered mitigations that prevent data leakage and unintended actions without breaking its function",
        "Deterministic Guardrails and Least Privilege: layer guardrails, apply least privilege and use hooks as deterministic enforcement so that destructive actions cannot run even under adversarial instructions",
        "API Key and Credential Handling: handle Anthropic API keys and credentials in development and production with server-side proxying instead of client embedding, workspace-scoped versus admin keys, environment separation, rotation and access monitoring",
    ]),
    "8.1": ("Tools and MCP", 10, [
        "Tool Design and Response Shaping: implement a tool with a function schema, a description that drives correct invocation, a minimal and actionable response, error handling, the right execution side and an approval pattern, and assemble the tool set for performance",
        "MCP Server Development and Integration: build, deploy and integrate an MCP server with its resources, tools and prompts, choose the transport (stdio or HTTP) and set up authentication",
        "Capability Mechanism Selection: choose among built-in tools, custom tools, Skills and MCP servers based on where the capability must live, who maintains it and how Claude discovers and invokes it",
    ]),
}
TOTAL = 300  # question bank size; validate.py and build.py check against it
# counts proportional to the domain weights (300 x weight), split evenly over each domain's skills
OVERRIDE = {
    "6.1.2": 12,  # Prompt Revision is the broadest skill in domain 6 (45 questions)
}


def objectives():
    """{objective id: (text, target count)}"""
    out = {}
    for g, (_, n, objs) in GROUPS.items():
        for i, text in enumerate(objs, 1):
            oid = f"{g}.{i}"
            out[oid] = (text, OVERRIDE.get(oid, n))
    return out


if __name__ == "__main__":
    o = objectives()
    by_dom = {d: sum(n for k, (_, n) in o.items() if k[0] == d) for d in DOMAINS}
    print(len(o), "objectives,", sum(n for _, n in o.values()), "questions", by_dom)
    assert sum(n for _, n in o.values()) == TOTAL
    for g, (title, n, objs) in GROUPS.items():
        print(g, title, [o[f"{g}.{i}"][1] for i in range(1, len(objs) + 1)])
