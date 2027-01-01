# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI (And Where It Still Falls Short)

I used to spend six hours on a feature that now takes me two and a half. The difference isn't talent or experience—it's knowing exactly where AI fits in my workflow and where it actively slows me down.

## My Actual Workflow

**Morning: Spec → Tests → Implementation**

I start by writing a detailed spec in a markdown file. Not a prompt—an actual spec with input/output examples, edge cases, and acceptance criteria. Then I feed that spec to Claude with a system prompt that says: "Write failing tests first. Use pytest. Follow the existing codebase patterns in @/tests."

The model generates tests that actually pass once I implement the feature. About 70% of the time they're usable as-is. The other 30% need fixing—usually because the model invented a helper function that doesn't exist or assumed a database schema I haven't created yet.

**Midday: Refactoring with Context**

When I need to touch legacy code, I paste the relevant files (usually 3-5 files, under 2000 lines total) and ask: "Here's the current implementation. I need to add X without breaking Y. Show me the minimal diff."

Key constraint: I never ask for a full rewrite. I ask for a diff. The model returns unified diff format, which I apply with `git apply --check` first, then `git apply`. If it fails, I paste the error and the model fixes it. Usually takes two rounds.

**Afternoon: Code Review Simulation**

Before I push, I run my changes through a local LLM with this prompt: "Act as a senior engineer reviewing this PR. Check for: SQL injection, race conditions, memory leaks, and inconsistent error handling. Be nitpicky."

It catches about 40% of the issues my human reviewers would catch. The rest are architectural—things like "this service is doing too much" or "we already have a pattern for this in module X." The model doesn't know our codebase history.

## Tools I Actually Pay For

| Tool | Monthly Cost | What I Use It For |
|------|-------------|-------------------|
| Claude Pro | $20 | Spec-to-tests, refactoring diffs, code review simulation |
| GitHub Copilot | $10 | Inline completions in VS Code, mostly boilerplate |
| Cursor | $20 | Multi-file edits, but I cancelled after 3 months—see below |

I cancelled Cursor because its "composer" feature hallucinated file paths in our monorepo about 15% of the time. Claude's manual copy-paste workflow is slower but has zero hallucination on file structure because *I* provide the context.

## The Honest Trade-off

**AI makes me faster at writing code. It makes me slower at understanding code.**

When I write the implementation myself, I build a mental model. When AI writes it, I have to *read* the code to build that same model—and reading unfamiliar code takes me longer than writing familiar code. For a feature I'll own for months, I still write the core logic myself. I only delegate: tests, boilerplate, migration scripts, and one-off internal tools.

Last month I let AI write a payment reconciliation module. It worked. Three weeks later a bug appeared in production. I spent four hours tracing through code I didn't write, adding logging, reconstructing the logic. If I'd written it, I'd have found the bug in twenty minutes.

**Rule I follow now:** If I'll be the one debugging it at 2 AM, I write it. Everything else is fair game.

## Concrete Numbers From My Last Quarter

- **Features delivered:** 23 (vs 14 previous quarter)
- **Lines of code written by me:** ~8,400 (vs ~11,200)
- **Lines of code reviewed from AI:** ~31,000
- **Bugs caught in production:** 3 (vs 5 previous quarter)
- **Time spent debugging AI-generated code:** ~18 hours

The bug count didn't drop proportionally with speed. That's the tax.

## What I'd Tell My Past Self

1. **Invest in context management.** A 50-line spec saves 2 hours of back-and-forth. I keep a `/specs` folder in every repo now.
2. **Never paste secrets.** I use a local `.env.example` template and tell the model "assume standard env vars."
3. **Learn to read diffs fast.** `git diff --color-words` changed my review speed more than any AI tool.
4. **Accept the comprehension tax.** Budget 20% of "saved time" for reading and understanding what the model produced.

The productivity gain is real. But it's not magic—it's a shift from *writing* to *directing and verifying*. If you enjoy the writing part, you'll hate this workflow. If you enjoy the shipping part, you'll wonder how you ever worked without it.
