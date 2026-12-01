EXAM = "CCAR-P"
EXAM_TITLE = "Claude Certified Architect - Professional"
# Public overview of the four role-based certifications (the exam guide itself is a PDF in the Anthropic Partner Academy).
STUDY_GUIDE = "https://claude.com/blog/four-role-based-claude-certifications"
REF_PREFIXES = ('https://platform.claude.com/', 'https://docs.claude.com/', 'https://code.claude.com/', 'https://modelcontextprotocol.io/', 'https://www.anthropic.com/', 'https://claude.com/')
CATEGORY = "Anthropic"
# 3 = expert on the repo scale: the professional tier builds on the Foundations exam (LEVEL 1), assumes it as known,
# and targets mid- to senior-level architects with 3+ years of architecture work and production Claude experience.
LEVEL = 3  # 1 entry/business, 2 associate, 3 expert
CONTENT_DATE = "2026-12"  # month the questions were last checked; the pages warn after six months
# Exam simulation as in the real exam: 70 scenario-based items (the real exam scores 60 of them), 120 minutes,
# weighted by the blueprint domain percentages below. No shared case studies: like the guide's sample items,
# every question carries its own scenario.
SIM_QUESTIONS = 70
SIM_MINUTES = 120
SIM_PASS = 720  # scaled score of 720 on 100-1000

# Source: Claude Certified Architect - Professional Exam Guide, version 1.1, effective 7 December 2026
# (exam code CCAR-P; section 5, exam content outline). Domain titles, weights and skill titles are the official
# ones; the text after each skill title is a short paraphrase of the official skill description.
# Allocation: TOTAL = 300, proportional to the weights (54 / 39 / 63 / 51 / 48 / 21 / 24).
DOMAINS = {
    "1": ("Solution Design and Architecture", "18%"),
    "2": ("Claude Models, Prompting, and Context Engineering", "13%"),
    "3": ("Integration", "21%"),
    "4": ("Evaluation, Testing, and Optimization", "17%"),
    "5": ("Governance, Safety, and Risk Management", "16%"),
    "6": ("Stakeholder Communication and Lifecycle Management", "7%"),
    "7": ("Developer Productivity and Operational Enablement", "8%"),
}
# group id: (title, questions per objective, objectives); OVERRIDE holds the exceptions
GROUPS = {
    "1.1": ("Solution Design and Architecture", 9, [
        "Task Delegation Between Claude and Humans: decide which parts of a business process go to Claude, stay with humans, or are shared, judged on reversibility, stakes and accountability",
        "End-to-End Architecture Evaluation: test an input-processing-output-feedback design against scalability, maintainability and access-control requirements, and find the component that fails first",
        "Architectural Pattern Selection: choose between workflow, agentic, augmented-LLM and Skills-based patterns under reuse, governance and risk constraints, and justify the delegation boundary",
        "Orchestrator and Subagent Decomposition: judge an orchestrator/subagent split against observability and error-recovery needs, and find where task boundaries, control flow or result synthesis break",
        "Value-Based Architectural Decisions: pick the option with the best measurable business outcome under a cost or SLA ceiling, weighing proposals against business value pillars",
        "Deployment Surface and Agent Runtime Selection: choose the Anthropic API, Amazon Bedrock, Google Vertex AI or Microsoft Foundry, and a Messages API loop, self-hosted Agent SDK or headless Claude Code, or Claude Managed Agents, under residency, compliance, availability and ownership constraints",
    ]),
    "2.1": ("Claude Models, Prompting, and Context Engineering", 7, [
        "Model Tier Selection: choose the Claude model tier that meets every binding latency, cost and quality constraint of a workload, and say why each alternative fails",
        "System Prompt Diagnosis and Revision: find the underspecification behind degraded or inconsistent output, and choose a revision that constrains scope, format and behavior without over-constraining",
        "Prompting Technique Selection: apply zero-shot, few-shot, prompted reasoning versus native thinking, or structured output to an observed failure pattern without unnecessary token cost",
        "Context Composition and Token Economics: analyze context composition and caching against a token budget and call volume to cut consumption without losing task-relevant information",
        "Cache Breakpoints and Reusable Packaging: place cache breakpoints and modular or Skill-based packaging so stable content precedes dynamic content and reuse is maximized",
        "Reasoning Effort and Context Lifecycle: allocate reasoning effort and choose context editing, the memory tool or compaction to sustain a long-running agent within latency and accuracy needs",
    ]),
    "3.1": ("Integration", 8, [
        "Least-Privilege Tool Configuration: review an agent or subagent tool configuration for least privilege and minimal footprint, and decide which connections to remove, scope down or replace with a context-efficient pattern",
        "Authentication and Authorization Posture: find credential exposure and privilege escalation risks in an integration design, and specify the mitigation for each",
        "Relieving the Binding Performance Constraint: compare retrieval depth, model tier, caching and call-pattern changes, and pick the one that relieves the binding accuracy or latency constraint at least cost to the other",
        "Instrumentation and Monitoring Gaps: find the instrumentation gap that let a failure in a scaled agentic system go undetected, and choose the monitoring that would have surfaced it",
        "Retrieval Architecture Selection: choose a pre-built RAG pipeline, agentic search with tools, or full-corpus context, and when indexing, specify contextual retrieval and fallbacks",
        "Connection Mechanism Selection: choose between MCP, direct API or CLI, and agent-to-agent handoff under latency, security and statefulness constraints",
        "Progressive Discovery vs. Monolithic Context Loading: choose between progressive discovery and loading everything up front, based on context demands and latency tolerance",
        "Production Reliability Controls: read error traces or throughput data and specify rate-limit handling, retry and backoff, idempotency for side-effecting tools, or fallback routing without duplicate effects",
    ]),
    "4.1": ("Evaluation, Testing, and Optimization", 7, [
        "Evaluation Coverage Gaps: after a production failure, find the missing metric dimension (accuracy, groundedness, latency, cost, safety, security) or grading target, and specify the metric that would have caught it",
        "Deriving Evaluations from Business Processes: decide which part of a business process is a valid evaluation for a model change, prompt change or release gate, derive the success criterion, and pick the test mix",
        "LLM-as-Judge Design and Bias: correct an LLM-as-judge or rubric evaluation that disagrees with human review, addressing position, verbosity, self-preference or judge-drift bias",
        "Experimental Design for Configuration Comparison: design a comparison of two prompt or model configurations within a sample and cost budget, including trials per case to separate the effect from run-to-run variance",
        "Root-Cause Isolation from Logs and Traces: isolate prompt failure, retrieval failure, hallucination, tool or subagent error, or model mismatch from logs or traces, and specify the fix",
        "Cost and Latency Optimization: read cost and latency telemetry, including cache hit rates, to find where spend or latency concentrates, and reduce it without breaking the quality floor",
        "Model Version Migration: judge migration readiness from a deprecation timeline and regression results, and choose to pin, re-tune prompts, re-baseline evaluations or defer",
    ]),
    "5.1": ("Governance, Safety, and Risk Management", 8, [
        "Guardrail Placement: analyze guardrail placement against a misuse path, and choose the control that closes it without degrading a legitimate use case",
        "Prompt Injection Surface and Controls: analyze the injection surface of retrieved documents, tool results, MCP server responses or third-party Skills, and specify controls so untrusted content is not treated as instruction",
        "Risk Assessment and Ranking: identify attack surface, failure modes, token and quota exhaustion, and dependency or supply-chain risks in a deployment, and rank them by exposure",
        "Human-in-the-Loop Checkpoints: place human checkpoints before irreversible or high-stakes agent actions, with gates that pause execution without stalling acceptable-risk paths",
        "Architectural Controls for Compliance Obligations: map a compliance obligation to data residency and deployment surface, retention and zero data retention, PII redaction, audit logging or tenant isolation",
        "Bias Source Identification and Mitigation: weigh evidence of disparate results across groups, and choose the mitigation for its source: data bias, prompt framing or evaluation design",
    ]),
    "6.1": ("Stakeholder Communication and Lifecycle Management", 7, [
        "Unsupportable Commitments in Requirements and SLAs: spot a commitment in discovery notes or a draft SLA that the Claude architecture cannot meet, and specify the clarification or architectural change",
        "Architecture Decision Records: revise a draft ADR so it addresses a stakeholder constraint and states the trade-off and residual risk without overstating certainty about model behavior",
        "Operational Handoff Completeness: find the missing assumption, dependency or runbook element that would block the team taking over a Claude system, and specify the documentation that closes the gap",
    ]),
    "7.1": ("Developer Productivity and Operational Enablement", 8, [
        "Packaging and Distributing Claude Code Workflows: package a proven Claude Code workflow as a plugin (skills, hooks, subagents, commands, MCP configuration) with a marketplace and managed settings, and decide which controls are central",
        "Agent SDK and Claude Code Configuration: configure permission modes, hooks, subagent definitions and headless or CI operation in the Claude Agent SDK or Claude Code within stated safety and automation guardrails",
        "Accountability for AI-Generated Code: analyze a team's review and accountability process for AI-assisted development, and identify the control that keeps human ownership of AI-generated code",
    ]),
}
TOTAL = 300  # question bank size; validate.py and build.py check against it
OVERRIDE = {
    "2.1.4": 6,
    "2.1.5": 6,
    "2.1.6": 6,
    "3.1.7": 7,
    "4.1.1": 8,
    "4.1.5": 8,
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
