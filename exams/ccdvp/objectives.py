# Source: official exam guide "Claude Certified Developer - Professional", version 1.0, effective November 2026
# (exam code CCDV-P). Domains, weights and skill titles are quoted from the guide; the objective text after each
# title condenses the guide's skill description. The guide itself is not in this repo.
EXAM = "CCDV-P"
EXAM_TITLE = "Claude Certified Developer - Professional"
STUDY_GUIDE = "https://claude.com/resources/articles/four-role-based-claude-certifications"
# Every question has an explanation and a per-choice rationale.
IMPORTED_SINGLE_EXPLANATION = False
RELAXED_STYLE = False
REF_PREFIXES = ('https://platform.claude.com/', 'https://docs.claude.com/', 'https://docs.anthropic.com/', 'https://code.claude.com/', 'https://modelcontextprotocol.io/', 'https://www.anthropic.com/', 'https://claude.com/',
                # skill 7.1.2 names the OWASP Top 10 for LLM Applications and the NIST AI RMF: allowed for that skill only
                'https://genai.owasp.org/', 'https://owasp.org/', 'https://www.nist.gov/', 'https://nvlpubs.nist.gov/', 'https://airc.nist.gov/')
CATEGORY = "Anthropic"
# 1 entry/business, 2 associate, 3 expert. The Foundations exams are 1; Professional is the top tier of the Claude
# program: it assumes the Foundations scope and targets senior and staff engineers who operate production systems.
LEVEL = 3
CONTENT_DATE = "2026-12"  # month the questions were last checked; the pages warn after six months
# exam simulation as in the guide: 70 scenario-based items (60 scored, 10 unscored), 120 minutes, pass 720 of 1000.
# Every item carries its own scenario, so the simulation draws standalone questions weighted by the domain weights below.
SIM_QUESTIONS = 70
SIM_MINUTES = 120
SIM_PASS = 720

DOMAINS = {
    "1": ("Advanced Agent Architecture and Orchestration", "17%"),
    "2": ("Production Integration, Reliability, and Knowledge Grounding", "20%"),
    "3": ("Observability and Production Monitoring", "12%"),
    "4": ("Advanced Debugging and Incident Response", "10%"),
    "5": ("Evaluation Engineering and Quality Assurance", "12%"),
    "6": ("Cost and Latency Optimization at Scale", "8%"),
    "7": ("Runtime Guardrails and Production Security", "11%"),
    "8": ("Agent Fleet Operations for Software Delivery", "10%"),
}
# group id: (title, questions per objective, objectives); OVERRIDE holds the counts that differ
GROUPS = {
    "1.1": ("Advanced Agent Architecture and Orchestration", 13, [
        "Multi-Agent Orchestration: evaluate orchestration patterns for production multi-agent designs and inter-agent failures: supervisor/worker hierarchies, parallel subagent dispatch, delegation and context-isolation boundaries, inter-agent communication, and human-in-the-loop and approval flows",
        "Durable Execution and State Management: apply session persistence, checkpointing, resumability and memory architecture patterns to long-running agents that must survive interruption, restart and model version change",
        "Architecture Selection at Scale: use production cost, reliability and quality data to decide whether to evolve a running system between workflow and agentic patterns, and select the agent harness, framework and reusable-pattern standards a team adopts",
        "Context and Memory Architecture: evaluate context policies for long-running agents near context limits or cost ceilings: context compaction and editing, persistent memory, cache-safe instruction changes mid-conversation, and tool-use techniques that keep large tool catalogs out of the context window",
    ]),
    "2.1": ("Production Integration, Reliability, and Knowledge Grounding", 15, [
        "Reliability Engineering for Claude Services: evaluate and apply resilience patterns: retry and backoff design, circuit breakers, graceful degradation, and cross-model, cross-region and cross-platform fallbacks that tell rate limits, safety refusals and context-window stops apart while respecting per-platform feature parity",
        "Scale and Throughput Management: analyze rate-limit strategy, queueing and backpressure, batch pipeline design, multi-tenant quota and isolation, and capacity planning for high-volume workloads, and identify whether rate limits, token throughput or batch economics is the binding constraint",
        "Production MCP and Change Management: operate and change MCP server deployments, model version migrations and prompt updates: remote MCP deployment and authentication, tool and schema versioning, migration testing against breaking behavior changes, platform configuration parity and gateway/routing architectures, prompt versioning, and progressive rollout with rollback",
        "Retrieval and Knowledge Grounding at Scale: evaluate retrieval architecture for knowledge-grounded applications (agentic search versus RAG, chunking and embedding strategy, hybrid search, reranking), design grounding practices (source citation, uncertainty declaration, confidence signals), and diagnose retrieval-quality failures by stage",
    ]),
    "3.1": ("Observability and Production Monitoring", 12, [
        "Telemetry and Instrumentation: instrument production Claude systems under debuggability and privacy requirements: distributed traces for agent loops and tool calls, token and cost metrics, cache-performance diagnostics, grounding and reasoning traceability, structured log events, and content capture under privacy constraints such as zero data retention",
        "Production Monitoring and Alerting: analyze production signals from LLM-backed services to define SLIs and SLOs, design alerting and dashboards (including token and cost telemetry), and detect quality drift, behavioral regressions and anomalous usage, including drift after model updates",
        "Trace Analysis at Scale: analyze high-volume trace data with sampling strategies, aggregation and failure-cohort analysis to surface and quantify systemic issues that are not visible in individual traces",
    ]),
    "4.1": ("Advanced Debugging and Incident Response", 15, [
        "Complex Failure Diagnosis: analyze evidence from complex production failures (multi-turn, multi-agent and non-deterministic) to isolate the origin among model output, agent harness, tools and data, including model refusals as a failure class and retrieval-grounding failures",
        "Incident Response and Learning Loops: evaluate incident-response options during an LLM-system outage or quality regression (triage, mitigation, rollback, communication) and convert the incident into regression evaluations, monitoring coverage and postmortem findings",
    ]),
    "5.1": ("Evaluation Engineering and Quality Assurance", 12, [
        "Evaluation System Design: evaluate and design offline evaluation systems: golden sets, regression suites, behavioral checks, CI/CD evaluation gates, retrieval precision and groundedness metrics, and release criteria for prompt, model and agent changes, and keep the suite valid against contamination, saturation and coverage gaps",
        "LLM-as-Judge Engineering: analyze LLM-as-judge evaluator quality against human-labeled data: calibration, rubric design, bias and position effects, inter-rater reliability, and judge drift across model versions",
        "Online Quality Measurement: analyze quality on live production traffic with live-traffic sampling, A/B testing and feedback loops, and select metrics matched to the task type (extraction, generation, agentic, retrieval-grounded)",
    ]),
    "6.1": ("Cost and Latency Optimization at Scale", 12, [
        "Cost Architecture at Scale: evaluate fleet-level optimization strategies from usage and cost data: cost modeling and forecasting, model routing and cascades across the Claude model family, caching strategy and cache diagnostics, batch-versus-realtime economics, and per-tenant budget enforcement",
        "Latency Engineering: analyze the latency profile of a Claude application against a latency target, distinguish time to first token from total latency, and apply streaming, parallel tool execution, cache checkpointing and effort-level tuning",
    ]),
    "7.1": ("Runtime Guardrails and Production Security", 11, [
        "Runtime Guardrail Systems: evaluate layered guardrail architectures against a production agent's risk profile: input/output filtering, PII redactors, hook-based policy enforcement, destructive-action prevention, sandboxing that grants tool and web access without exposing production systems, approval gates, refusal handling and safety fallbacks, deterministic enforcement for irreversible actions, and false-positive/false-negative tuning",
        "Threat Defense and Adversarial Testing for Agentic Systems: analyze the attack surface of tool-using agents that process untrusted content (prompt injection, tool and memory poisoning, data exfiltration paths, unsafe autonomy, and the combination of private data access, untrusted input and external communication) and apply defense-in-depth mitigations, red-team exercise design and secure MCP configuration, drawing on the OWASP Top 10 for LLM Applications and the NIST AI Risk Management Framework with its Generative AI Profile",
        "Identity, Secrets, and Audit at Scale: apply enterprise identity and secrets practice to production Claude deployments: agent identity, workload identity federation instead of static API keys, credential and secrets management, least-privilege tool permissioning, and audit logging of security-relevant agent actions",
    ]),
    "8.1": ("Agent Fleet Operations for Software Delivery", 7, [
        "Parallel Agent Orchestration for Engineering Work: evaluate parallel fan-out patterns for large engineering tasks (parallel agents on isolated worktrees, task decomposition, merge and conflict strategy) and diagnose fleet-level failure modes from fleet telemetry",
        "Verification and AI Code Review Operations: analyze verification in delivery pipelines where generation outpaces review: AI code review introduced in shadow mode, calibration against human review before merge gating, and human oversight design",
        "Unattended and Event-Driven Agent Operations: apply unattended-operation patterns to goal- or schedule-driven engineering tasks: agents that run toward goals, on schedules or as event-driven responders such as CI/CD incident first response, with checkpointing, notification and escalation design",
        "Organization-Wide Coding Agent Configuration: apply enterprise configuration for organizations adopting coding agents: managed settings and policies, MCP allowlists, telemetry, gateway routing, and governance with a quality and safety bar for sharing prompts, Skills and MCP servers across teams",
    ]),
}
TOTAL = 300  # question bank size; validate.py and build.py check against it
# counts proportional to the domain weights (300 x weight: 51, 60, 36, 30, 36, 24, 33, 30), split evenly over each
# domain's skills; where a domain does not divide evenly, the skills with the most named sub-topics get the extra one
OVERRIDE = {
    "1.1.3": 12,  # domain 1: 13 + 13 + 12 + 13 = 51
    "8.1.1": 8,   # domain 8: 8 + 7 + 7 + 8 = 30
    "8.1.4": 8,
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
