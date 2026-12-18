# GH-300: audience and exam-specific rules

Audience (intermediate level, from the study guide and the exam page): people
who use GitHub Copilot to improve software development productivity, quality
and security: developers, DevOps engineers, app makers and technology managers.
Covers responsible AI use, prompt engineering, Copilot features across the
plans, and privacy safeguards. Knows GitHub fundamentals and works in one or
more programming languages. The exam is language-neutral.

- **Depth: conceptual first.** Test what a feature or setting is for, which one
  fits a scenario, who can configure it (the user, an organization owner, an
  enterprise owner), and which risk it addresses or leaves open. A hard question
  is hard through judgment in a realistic scenario (which feature, which
  setting, which risk, who owns it), not through recalling an exact flag, key
  name or menu path. Do not test exact menu paths, UI labels or keyboard
  shortcuts unless the objective is about them.
- **Difficulty mix:** weight toward easy and medium. Per objective, use the
  fewest hard questions the validator allows (it accepts a count within 1.5 of
  an even third), easy/medium/hard: 7 -> 3/3/1, 8 -> 3/3/2, 10 -> 4/4/2,
  11 -> 4/4/3, 12 -> 5/4/3, 13 -> 5/5/3, 14 -> 5/5/4, 16 -> 6/6/4,
  17 -> 6/6/5, 18 -> 7/6/5, 19 -> 7/7/5. Across the bank that is about 37.5%
  easy, 37.5% medium, 25% hard.
- **Formats:** mostly scenario `single` questions. `order` items are ordered
  steps of a setup or workflow that the docs describe (install and sign in,
  enable a policy, set up a content exclusion, the suggestion lifecycle), not
  command recall; this overrides the "two thirds command sequences" rule in
  `CONVERT.md`. `dropdown` items complete a short config file or prompt that a
  fetched page shows (instructions file, prompt file, `mcp.json`, content
  exclusion paths, a short code snippet), not a command line full of flags.
- **Code language:** short snippets in more than one common language: Python,
  JavaScript or TypeScript, Java, Go, SQL, shell. Not C# or .NET: the shared
  validator rejects them. Config files as GitHub uses them:
  `.github/copilot-instructions.md`, `.github/instructions/*.instructions.md`
  (`applyTo`), `.github/prompts/*.prompt.md`, `AGENTS.md`, MCP server JSON,
  content exclusion path lists. Verify every key on a fetched page.
- **Sources:** the study guide links to the Microsoft Learn paths *GitHub
  Copilot Fundamentals Part 1* (`/training/paths/copilot/`) and *Part 2*
  (`/training/paths/gh-copilot-2/`) and to GitHub Docs (plans, prompt
  engineering, content exclusion). Search Microsoft Learn first; for product
  behavior, fetch the GitHub Docs page and use it as `ref` (`REF_PREFIXES`
  allows both sites). Never invent a URL. Where a Learn module and the current
  GitHub Docs disagree on how a feature works today, GitHub Docs wins; say so
  in your report.
- **This product changes monthly.** Use the docs as they are today, not what
  you remember. Do not test volatile numbers (prices, premium request
  allowances, model lists, context window sizes, rate limits). Test what a plan
  or feature is for and who can configure it. Most questions cover GA
  features; test a preview feature only where the docs show it as commonly
  used, and keep it to what a fetched page says.
- **GitHub Copilot CLI** is the standalone, agentic `copilot` command-line tool
  (installed with npm, WinGet, Homebrew or an install script; started with
  `copilot`; signs in with `/login`). The older GitHub CLI extension
  (`gh copilot suggest` / `gh copilot explain`) stopped working on October 25,
  2025. It may appear only as a distractor whose rationale says it is retired.
  Confirm every command, slash command and option on a current GitHub Docs page.
- **Product names (current; check each on a fetched page):** GitHub Copilot;
  Copilot Free, Pro, Pro+, Business, Enterprise; inline suggestions (code
  completions) and next edit suggestions; Copilot Chat (ask, edit and agent
  modes in the IDE); Copilot Edits; agent mode; Copilot cloud agent (formerly
  Copilot coding agent; use the name the fetched page uses); Copilot code
  review; Copilot CLI; Copilot Spaces; GitHub Spark; Copilot pull request
  summaries; custom instructions; prompt files; Model Context Protocol (MCP);
  content exclusion; the "Suggestions matching public code" policy and code
  referencing; audit log; the REST API for Copilot user management.
- **Overlapping objectives, one angle each** (no near-duplicates across groups):
  - Content exclusion: 2.1.3 = where and how you set it up in practice (repo,
    organization or enterprise settings, path patterns, who can do it);
    6.1.1 = what it does and does not cover (which features and IDEs honor it,
    what still reaches the model) plus editor settings; 6.2.2 = troubleshooting
    (why an excluded file still gets suggestions, how long changes take, what
    to check).
  - Responsible use: domain 1 = principles, harms, mitigations, validating
    output, operating Copilot responsibly; domain 3 = the technical side (how
    data flows, what is retained, prompt building, proxy filters, the
    suggestion lifecycle, model limitations). 6.1.2 = ownership of output and
    its limitations.
  - Code review: 2.3.2 = using Copilot code review as a developer; 2.3.3 =
    review standards through instructions files; 2.4.1 = the organization
    policies that enable it.
- **Distractors:** same family. For example four Copilot surfaces (IDE chat,
  agent mode, Copilot CLI, Copilot cloud agent), four places to store guidance
  (repository custom instructions, path-specific instructions, prompt file,
  personal instructions), four plans, four policy scopes (user, repository,
  organization, enterprise), four safeguards (content exclusion, public code
  filter, code referencing, audit log).
- **Fictional names:** only the WWL list in
  `.claude/skills/ms-cert-item-creator/SKILL.md` (A. Datum Corporation,
  Fabrikam, Inc., Litware, Inc., Tailspin Toys, Woodgrove Bank, ...), full name
  every time, varied across the file. People: "a developer", User1, User2.
- **Never** use, extend or paraphrase real exam content, exam dumps, or the
  items of Microsoft's free practice assessment.
