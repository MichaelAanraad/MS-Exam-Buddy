# Change these lines (plus DOMAINS and GROUPS) to build a practice exam for another certification.
EXAM = "GH-300"
EXAM_TITLE = "GitHub Copilot"
CATEGORY = "GitHub"  # start-page group
LEVEL = 2  # 1 entry/business, 2 associate, 3 expert
STUDY_GUIDE = "https://learn.microsoft.com/credentials/certifications/resources/study-guides/gh-300"
# The study guide points to GitHub Docs for most topics, so refs may come from either site.
REF_PREFIXES = ("https://learn.microsoft.com/", "https://docs.github.com/")
CONTENT_DATE = "2026-12"  # month the questions were last checked; the pages warn after six months
# The exam page (https://learn.microsoft.com/credentials/certifications/github-copilot/) lists no question
# count or duration, so the simulation keeps the repo default (50 questions, 100 minutes, pass at 700).

# Source: STUDY_GUIDE, skills measured as of August 7, 2026 (fetched 2026-12-18).
# "Skills at a glance" lists the features domain twice ("Use GitHub Copilot features" and "GitHub Copilot
# features", both 25-30%); the detailed section has it once, so this bank treats it as one domain.
# The weight ranges do not add up to 100: the midpoints are 17.5 + 27.5 + 12.5 * 4 = 95. Normalized:
# D1 17.5/95 = 18.4%, D2 27.5/95 = 28.9%, D3-D6 12.5/95 = 13.2% each.
# Of 500: D1 92.1, D2 144.7, D3-D6 65.8 each. Allocation: D1 92, D2 144, D3-D6 66 each = 500
# (18.4% / 28.8% / 13.2% each).
DOMAINS = {
    "1": ("Use GitHub Copilot responsibly", "15-20%"),
    "2": ("Use GitHub Copilot features", "25-30%"),
    "3": ("Understand GitHub Copilot data and architecture", "10-15%"),
    "4": ("Apply prompt engineering and context crafting", "10-15%"),
    "5": ("Improve developer productivity with GitHub Copilot", "10-15%"),
    "6": ("Configure privacy, content exclusions, and safeguards", "10-15%"),
}
# group id: (title, questions per objective, objectives)
GROUPS = {
    "1.1": ("Understand responsible AI principles", 18, [
        "Describe risks and limitations of Generative AI tools",
        "Describe ethical and responsible AI usage",
        "Identify potential harms and mitigation strategies of AI usage"]),
    "1.2": ("Validate and operate AI tools", 18, [
        "Explain the need to validate AI output",
        "Identify how to operate GitHub Copilot responsibly"]),
    "2.1": ("Use GitHub Copilot in the IDE", 8, [
        "Enable Copilot in the IDE",
        "Trigger Copilot through inline suggestions, chat, CLI, and agent mode",
        "Configure content exclusions for specific files or repositories (app knowledge)"]),
    "2.2": ("Use GitHub Copilot CLI", 8, [
        "Define GitHub Copilot CLI and how it benefits developers",
        "Identify the steps for installing GitHub Copilot CLI",
        "Describe key GitHub Copilot CLI features and commands",
        "Use GitHub Copilot CLI interactively and in sessions",
        "Generate scripts and manage files with GitHub Copilot CLI"]),
    "2.3": ("Use GitHub Copilot features and capabilities", 12, [
        "Use Agent Mode, Copilot Edits, and MCP for enhanced development and workflows; manage Agent Sessions "
        "and delegate tasks to Sub-Agents for optimized context usage",
        "Use Copilot for code review and coding assistance",
        "Utilize Spaces, Spark, Pull Request summaries, and customizable review standards via instructions files",
        "Understand the limits, options, feedback, and commands of GitHub Copilot Chat; include prompt file "
        "reuse for consistent responses"]),
    "2.4": ("Manage organization-wide settings and policies", 8, [
        "Configure organization-wide policy management; enable Copilot Code Review policies and manage feature "
        "availability across IDEs and github.com",
        "Utilize audit log events",
        "Manage subscriptions using the REST API"]),
    "3.1": ("Describe data handling and flow", 13, [
        "Explain data usage, flow, and sharing",
        "Describe input processing and prompt building",
        "Explain proxy filtering and post-processing"]),
    "3.2": ("Understand lifecycle and limitations", 13, [
        "Visualize code suggestion lifecycle",
        "Describe limitations of LLMs and Copilot"]),
    "4.1": ("Craft effective prompts", 11, [
        "Describe prompt structure and context",
        "Understand how context is determined",
        "Use zero-shot and few-shot prompting",
        "Apply best practices for prompt crafting"]),
    "4.2": ("Engineer prompts for performance", 11, [
        "Explain prompt engineering principles",
        "Describe prompt process flow and chat history usage"]),
    "5.1": ("Enhance productivity and code quality", 11, [
        "Use Copilot for code generation, refactoring, and documentation",
        "Accelerate learning and reduce context switching",
        "Generate sample data and modernize legacy code"]),
    "5.2": ("Support testing and security", 11, [
        "Generate unit and integration tests",
        "Identify edge cases and write assertions",
        "Suggest security improvements and performance optimizations"]),
    "6.1": ("Manage privacy settings and exclusions", 16, [
        "Configure content exclusions and editor settings",
        "Describe ownership and limitations of outputs"]),
    "6.2": ("Apply safeguards and troubleshoot", 16, [
        "Enable suggestions matching public code filtering",
        "Resolve issues with suggestions and content exclusions"]),
}
TOTAL = 500  # question bank size; validate.py and build.py check against it
# Exceptions to the per-group count so the domain totals above hold; broad objectives get more questions,
# narrow ones fewer.
# D1 (92): 1.1 55, 1.2 37. D2 (144): 2.1 26, 2.2 43, 2.3 47, 2.4 28; 2.3.1 names five features, so it gets
# the most. D3 (66): 3.1 39, 3.2 27. D4 (66): 4.1 44, 4.2 22. D5 (66): 5.1 32, 5.2 34. D6 (66): 6.1 33, 6.2 33.
OVERRIDE = {
    "1.1.3": 19, "1.2.2": 19,
    "2.1.2": 10,
    "2.2.2": 7, "2.2.3": 10, "2.2.4": 10,
    "2.3.1": 13, "2.3.2": 10,
    "2.4.1": 12,
    "3.2.2": 14,
    "4.1.3": 10, "4.1.4": 12,
    "5.1.2": 10, "5.2.3": 12,
    "6.1.1": 17, "6.2.2": 17,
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
