# CCAR-F objectives: the 30 task statements of the official exam guide.
# Source: "Claude Certified Architect - Foundations Certification Exam Guide", version 0.2, last updated 30 June 2026
# (the guide gives no separate effective date). Objective ids and titles are the guide's task-statement numbers and
# titles; domain weights are the guide's. The guide itself is not in this repository.
EXAM = "CCAR-F"
EXAM_TITLE = "Claude Certified Architect - Foundations"
# no exam-specific public page exists; this Anthropic article describes the certification (same URL as CCDV-F)
STUDY_GUIDE = "https://claude.com/blog/four-role-based-claude-certifications"
# Imported banks have one explanation per question and no per-choice rationale; new questions add a rationale.
IMPORTED_SINGLE_EXPLANATION = True
RELAXED_STYLE = True
REF_PREFIXES = ('https://docs.anthropic.com/', 'https://docs.claude.com/', 'https://platform.claude.com/', 'https://code.claude.com/', 'https://modelcontextprotocol.io/', 'https://www.anthropic.com/', 'https://claude.com/')
CATEGORY = "Anthropic"
LEVEL = 1  # 1 entry/business, 2 associate, 3 expert
CONTENT_DATE = "2026-12"  # month the questions were last checked; the pages warn after six months
SIM_CASES = 4  # the real exam: four scenarios drawn at random from six (this bank has six pools)
SIM_QUESTIONS = 60
SIM_MINUTES = 120
SIM_PASS = 720  # scaled score 100-1,000, pass at 720
SIM_PER_CASE = 15  # the simulation draws 15 questions from each scenario's pool
# start screen: the student chooses a question set first (scenario questions form the 'sim' track)
TRACKS = (
    ("bank", "Generated question bank",
     "Standalone practice questions written from public Anthropic documentation, mapped to the 30 task statements of the official exam guide. Practice mode with instant feedback, filters per domain and difficulty."),
    ("sim", "Exam simulation: four scenarios from six",
     "Four scenarios drawn at random from six, 15 questions each (60 questions, 120 minutes), as on the real exam. The multi-agent research and developer productivity scenarios are written from the public scenario descriptions in the official exam guide. The customer support, contract extraction and two Claude Code scenarios were reconstructed from one candidate's report of the exam taken on 30 November 2026 and from the Anthropic documentation. These are not the real exam questions."),
)

DOMAINS = {
    "1": ("Agentic Architecture & Orchestration", "27%"),
    "2": ("Tool Design & MCP Integration", "18%"),
    "3": ("Claude Code Configuration & Workflows", "20%"),
    "4": ("Prompt Engineering & Structured Output", "20%"),
    "5": ("Context Management & Reliability", "15%"),
}
# group = domain; objective id = task-statement number (1.1 ... 5.6); OVERRIDE holds the counts
GROUPS = {
    "1": ("Agentic Architecture & Orchestration", 0, [
        "Design and implement agentic loops for autonomous task execution",
        "Orchestrate multi-agent systems with coordinator-subagent patterns",
        "Configure subagent invocation, context passing, and spawning",
        "Implement multi-step workflows with enforcement and handoff patterns",
        "Apply Agent SDK hooks for tool call interception and data normalization",
        "Design task decomposition strategies for complex workflows",
        "Manage session state, resumption, and forking",
    ]),
    "2": ("Tool Design & MCP Integration", 0, [
        "Design effective tool interfaces with clear descriptions and boundaries",
        "Implement structured error responses for MCP tools",
        "Distribute tools appropriately across agents and configure tool choice",
        "Integrate MCP servers into Claude Code and agent workflows",
        "Select and apply built-in tools (Read, Write, Edit, Bash, Grep, Glob) effectively",
    ]),
    "3": ("Claude Code Configuration & Workflows", 0, [
        "Configure CLAUDE.md files with appropriate hierarchy, scoping, and modular organization",
        "Create and configure custom slash commands and skills",
        "Apply path-specific rules for conditional convention loading",
        "Determine when to use plan mode vs direct execution",
        "Apply iterative refinement techniques for progressive improvement",
        "Integrate Claude Code into CI/CD pipelines",
    ]),
    "4": ("Prompt Engineering & Structured Output", 0, [
        "Design prompts with explicit criteria to improve precision and reduce false positives",
        "Apply few-shot prompting to improve output consistency and quality",
        "Enforce structured output using tool use and JSON schemas",
        "Implement validation, retry, and feedback loops for extraction quality",
        "Design efficient batch processing strategies",
        "Design multi-instance and multi-pass review architectures",
    ]),
    "5": ("Context Management & Reliability", 0, [
        "Manage conversation context to preserve critical information across long interactions",
        "Design effective escalation and ambiguity resolution patterns",
        "Implement error propagation strategies across multi-agent systems",
        "Manage context effectively in large codebase exploration",
        "Design human review workflows and confidence calibration",
        "Preserve information provenance and handle uncertainty in multi-source synthesis",
    ]),
}
# The 29 objectives of the CCAR-F score report of 30 November 2026 that the bank was first aligned to, under the
# task statement they map to (old objective id: wording). Documentation only; the tools do not read it.
SCORE_REPORT = {
    "1.1": [
        ("1.1.1", "Design orchestration-layer safeguards ensuring every agent session ends with a completed resolution or human escalation, regardless of how the agentic loop terminates."),
        ("1.1.4", "Explain how the agentic loop uses model responses and stop_reason signals to decide whether to continue tool execution or terminate and return a final response."),
    ],
    "1.4": [
        ("1.1.2", "Design structured handoff packages that preserve accumulated context, findings, and authorization state when transferring control between agent steps or to a human operator."),
    ],
    "1.5": [
        ("3.1.1", "Apply PreToolUse and PostToolUse hook patterns to enforce business rules and policy constraints not delegated to model discretion."),
        ("3.1.2", "Implement PostToolUse hooks that automatically enforce code quality constraints - such as formatting, linting, or test execution - after every file edit, independent of model instruction-following."),
        ("3.1.5", "Distinguish instructions that must be enforced through settings permissions or hooks from those appropriately placed in CLAUDE.md, and restructure configurations accordingly."),
    ],
    "1.6": [
        ("1.1.3", "Decompose complex tasks into dynamically generated subtasks that adapt as new information is discovered, rather than executing a fixed sequence regardless of intermediate findings."),
    ],
    "1.7": [
        ("5.1.1", "Apply session resumption techniques - including targeted re-analysis of changed files and context injection - to restore agent state accurately without repeating prior work."),
    ],
    "2.1": [
        ("2.1.2", "Improve tool selection reliability by expanding tool descriptions with use-case examples, input format specifications, and explicit disambiguation guidance for semantically similar tools."),
    ],
    "2.2": [
        ("2.1.1", "Implement MCP tool error handling that surfaces structured, type-specific error information to the agent - including recoverability status and suggested next actions - rather than generic failure messages."),
    ],
    "2.3": [
        ("2.1.4", "Configure the tool_choice parameter to guarantee tool invocation when structured output is required, and sequence multi-tool workflows so prerequisite data is obtained before dependent tools are called."),
    ],
    "2.4": [
        ("2.1.3", "Integrate MCP servers into Claude Code and agent applications by selecting the correct server scope, configuring authentication via environment variable expansion, and verifying tool discovery."),
        ("3.1.7", "Configure MCP servers and project settings at the correct scope - project-level for shared team tooling and user-level for personal or experimental configurations."),
    ],
    "2.5": [
        ("5.1.2", "Apply systematic codebase exploration strategies using Grep, Glob, and Read tools that build incremental understanding while managing context window constraints."),
    ],
    "3.1": [
        ("3.1.6", "Select the correct Claude Code configuration mechanism - CLAUDE.md, .claude/rules/ with glob patterns, Skills, hooks, or settings permissions - based on guidance type and when it should apply."),
        ("3.1.8", "Select the appropriate method for providing project context to Claude Code - @ references, CLAUDE.md, or inline description - based on reusability, specificity, and cross-session need."),
    ],
    "3.2": [
        ("3.1.3", "Create and deploy custom slash commands in the correct project or user directory so they are available to intended users and invoked on demand for task-specific workflows."),
    ],
    "3.4": [
        ("3.1.4", "Determine when to use plan mode versus direct execution based on task scope, reversibility, architectural uncertainty, and the need for stakeholder review before implementation."),
    ],
    "3.5": [
        ("4.1.1", "Structure iterative refinement workflows by providing concrete input-output examples, targeted feedback on specific failures, and batched issue descriptions for consolidated evaluation."),
    ],
    "4.2": [
        ("4.1.5", "Apply extraction accuracy patterns - structured schemas with optional fields, format normalization instructions, and few-shot examples - to reduce hallucination and improve consistency across varied document formats."),
    ],
    "4.3": [
        ("4.1.2", "Select and implement the most reliable structured output method - tool use with JSON schema, prompt-based formatting, or prefilled responses - based on required schema compliance strictness."),
        ("4.1.3", "Implement tool use with defined JSON schemas to enforce structured output compliance, and configure tool_choice to guarantee tool invocation when conversational responses would cause downstream failures."),
        ("4.1.4", "Design extraction schemas with optional fields, nullable values, and appropriate enum definitions that allow the model to accurately represent missing or ambiguous information without fabricating values."),
    ],
    "4.4": [
        ("4.1.6", "Design feedback loop mechanisms that capture structured metadata about model errors and use those patterns to improve prompts, schemas, or few-shot examples in future iterations."),
    ],
    "4.5": [
        ("4.1.8", "Select the appropriate API processing mode - synchronous Messages API or asynchronous Message Batches API - based on latency requirements, workflow blocking behavior, and acceptable processing windows."),
    ],
    "5.1": [
        ("5.1.4", "Explain why conversation history must be explicitly included in each API request and identify the correct mechanism for maintaining state across multiple turns in a stateless API."),
    ],
    "5.2": [
        ("1.1.5", "Apply escalation decision criteria to determine when an agent should immediately honor a human escalation request versus attempt autonomous resolution using available tools."),
    ],
    "5.4": [
        ("5.1.3", "Apply context management strategies - subagent isolation, scratchpad files, and targeted file reading - to sustain coherent codebase exploration across sessions exceeding context limits."),
    ],
    "5.5": [
        ("4.1.7", "Design human review routing strategies that direct extractions to reviewers based on confidence scores, document characteristics, and field-level ambiguity rather than random sampling."),
    ],
}
TOTAL = 325  # question bank size; validate.py and build.py check against it
OVERRIDE = {
    "1.1": 13,
    "1.2": 11,
    "1.3": 13,
    "1.4": 13,
    "1.5": 14,
    "1.6": 11,
    "1.7": 13,
    "2.1": 12,
    "2.2": 11,
    "2.3": 11,
    "2.4": 11,
    "2.5": 13,
    "3.1": 15,
    "3.2": 11,
    "3.3": 9,
    "3.4": 10,
    "3.5": 10,
    "3.6": 10,
    "4.1": 10,
    "4.2": 10,
    "4.3": 14,
    "4.4": 11,
    "4.5": 10,
    "4.6": 10,
    "5.1": 8,
    "5.2": 8,
    "5.3": 8,
    "5.4": 10,
    "5.5": 7,
    "5.6": 8,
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
    by_dom = {d: sum(n for k, (_, n) in o.items() if k.split(".")[0] == d) for d in DOMAINS}
    print(len(o), "objectives,", sum(n for _, n in o.values()), "questions", by_dom)
    assert sum(n for _, n in o.values()) == TOTAL
    for d, (title, w) in DOMAINS.items():
        print(d, title, w, "target", round(TOTAL * int(w.rstrip("%")) / 100), "actual", by_dom[d],
              [o[f"{d}.{i}"][1] for i in range(1, len(GROUPS[d][2]) + 1)])
