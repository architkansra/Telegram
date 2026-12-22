# Developer productivity with AI

# How I Cut My Coding Time by 60% Using AI (Without Shipping Garbage)

I used to treat AI coding assistants the way most developers do: as a fancy autocomplete that occasionally hallucinated an import statement. That changed after I tracked my time for six weeks and realized I was spending roughly 40% of my day on work that had nothing to do with solving the actual problem—boilerplate, repetitive refactors, writing tests for obvious edge cases, and digging through documentation. I decided to rebuild my workflow around AI, not as a crutch, but as a force multiplier with strict guardrails. Here is exactly what I did, what it cost me, and where it still breaks down.

## The Baseline I Started From

Before changing anything, I logged every task in a simple spreadsheet for six weeks. The numbers that mattered:

- **Average feature PR:** 4.2 hours from branch creation to review-ready
- **Test coverage on new code:** 61%
- **Time spent on tests:** 1.1 hours per PR
- **Time spent on refactoring existing code:** 0.9 hours per PR
- **Documentation lookups:** ~12 per day

I was not slow. I was doing what every competent developer does: typing the same shapes repeatedly and looking things up. The question was whether AI could absorb that tax without introducing defects.

## The Stack I Settled On

I tried four tools seriously over a three-month window before locking in a combination. Each tool failed in a specific way, which taught me what to keep and what to drop.

**GitHub Copilot (in VS Code):** Excellent for completing lines and small blocks inside files I was already editing. Bad at understanding project-wide context. I kept it for inline completion but disabled its chat panel, which kept suggesting rewrites that ignored my architecture.

**Cursor:** Became my primary editor. The multi-file edits and codebase-aware chat saved me from context-switching between terminal and browser. I pay for the Pro tier. The trade-off is that it indexes my entire repo, which means I had to add a `.cursorignore` file excluding `node_modules`, build artifacts, and a `secrets/` directory I use for local-only config. That took 20 minutes and prevented one very embarrassing near-miss.

**Claude (via API in a custom script):** I wrote a 120-line Python script that takes a git diff and a ticket description, then asks Claude to generate a PR description, suggest test cases, and flag anything that touches authentication or payment code. This runs as a pre-push hook. It costs me about $4/month in API tokens.

**Tabnine:** I used it for two weeks and uninstalled it. Its suggestions were consistently one step behind Copilot for my stack (TypeScript + Go). Not a bad product—just not the right fit.

## The Workflow That Actually Worked

The single biggest change was not the tools. It was the order of operations. I used to write code, then tests, then docs. Now I do this:

**1. Scaffold with constraints, not vibes.**
Before writing any feature, I open a Cursor chat and paste the ticket plus my repo's architecture doc (a 400-word markdown file I keep in `docs/architecture.md`). My prompt is always the same shape:

> "Given this ticket and this architecture, propose a file-by-file implementation plan. Do not write code yet. List assumptions you are making. Stop after the plan."

I review the plan, correct assumptions, and only then ask for code. This cut my rework from "rewrite entire approach" to "adjust one or two files" in roughly 80% of cases.

**2. Generate tests before implementation.**
I ask for failing tests first. Given the plan and existing test patterns in my repo, Cursor generates a test file that I review and adjust. Then I implement against the tests. This single change pushed my test coverage on new code from 61% to 89%. More importantly, it caught three bugs in my own logic before they reached review.

**3. Let AI do the mechanical refactors.**
Renaming a field across 14 files, updating a deprecated API call, reformatting error handling to a new pattern—these are tasks where AI is genuinely faster than me and less error-prone. I use Cursor's multi-file edit mode. My rule: if the refactor touches more than 5 files, I do it in a separate PR with its own review, so a bad change is easy to revert.

**4. Documentation last, with a human pass.**
I generate docstrings and README updates with AI, then read them. The AI consistently over-explains the obvious and under-explains the non-obvious. I spend 5 minutes fixing that. Net time saved: about 15 minutes per PR.

## The Numbers After Three Months

- **Average feature PR:** 1.6 hours (down from 4.2)
- **Test coverage on new code:** 89%
- **Time spent on tests:** 0.3 hours (down from 1.1)
- **Time spent on refactors:** 0.2 hours (down from 0.9)
- **Documentation lookups:** ~3 per day

I did not measure lines of code, because that metric is meaningless. I measured hours per shipped feature, and the hours dropped without a corresponding rise in bug reports. My team's review turnaround stayed flat, which tells me the code quality did not degrade.

## The Honest Limitation

Here is the trade-off nobody advertises: AI makes me faster at producing code, but it makes me slower at understanding code I did not write. When a teammate's PR lands, or when I inherit a service, I still have to read it the old-fashioned
