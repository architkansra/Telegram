# Developer productivity with AI

# How I Ship Twice as Much Code With AI Without Losing Quality

I have been writing production software for a decade, and the last two years changed my throughput more than any new framework did. The shift was not a single tool; it was a workflow change. I went from roughly 4 meaningful pull requests a week to 8–9, while keeping review rejection rates flat. This post is the exact setup, the numbers, and the one trade-off that still bites.

## The Stack I Actually Use

I use three tools, each for a different job:

- **Claude Code** for multi-file refactors and anything that touches the database layer. I feed it a short spec in a `PLAN.md` file and let it propose a diff before writing anything.
- **GitHub Copilot** inside VS Code for inline completion while typing tests and boilerplate. I keep it enabled only in test files and data-model files; I disable it in hot-path business logic.
- **Aider** with a local model for sensitive repos where I cannot send code to a cloud API. It is slower, but it keeps the diff on my machine.

I do not use one tool for everything. Each has a failure mode I have learned to respect, and switching tools by task type is what keeps quality stable.

## The Workflow: Spec, Generate, Review, Test

The biggest gain came from changing the order of operations, not from better prompts.

**1. Write a 10-line spec first.** Before touching an AI tool, I write a short spec in a Markdown file: the endpoint or function signature, the inputs, the expected output, the edge cases, and the error behavior. This takes five minutes. It is the single highest-leverage habit I have.

**2. Generate against the spec, not the vague task.** I paste the spec and say "implement this, do not add features not listed." This reduces hallucinated scope dramatically.

**3. Review the diff before running it.** I read every generated line the same way I would read a junior developer's PR. The most common bugs I catch: off-by-one in pagination, swallowed exceptions in retry logic, and incorrect transaction boundaries.

**4. Run the full test suite, not just the new tests.** AI-generated code often passes its own tests while breaking unrelated behavior. I run the whole suite and check coverage deltas.

## The Numbers

On a recent three-month stretch of steady feature work:

- PRs merged per week: 4 → 8.5
- Cycle time from branch to merge: 2.8 days → 1.4 days
- Test coverage on touched modules: 61% → 84%
- Review comments per PR: unchanged (about 3–4)
- Production incidents from my PRs: zero increase

The coverage jump is the part I am most proud of. AI makes writing tests cheap enough that I now test edge cases I would have skipped before.

## The Prompt Patterns That Actually Work

A few concrete patterns I reuse:

- *"Implement only what is in this spec. If a requirement is ambiguous, list the ambiguity as a comment instead of guessing."*
- *"Write the test first, then the implementation. Show both files."*
- *"Refactor this to be testable without changing behavior. Do not rename public APIs."*
- *"Find three ways this could fail in production and add a test for each."*

The last one is my favorite. It forces the model to think adversarially, and it catches real issues about half the time.

## The Honest Trade-Off

Here is the limitation I have not solved: **AI-generated code is harder to debug six months later.**

When I write code by hand, I remember the reasoning behind each branch. When an AI writes it, I remember the spec, but not the implementation details. So when a bug surfaces later, I spend longer re-deriving intent. My mitigation is aggressive: I require the model to leave comments explaining *why* each non-obvious branch exists, and I reject PRs where it does not. That slows generation slightly, but it pays back every time I revisit the code.

## If You Are Starting Today

Do not adopt five tools at once. Pick one task type — I suggest writing tests for existing code — and use AI only there for two weeks. Measure whether your coverage and bug rate improve. Then expand to another task type. The developers I know who got burned tried to automate everything in week one and shipped subtle bugs they did not understand.

AI did not make me a faster typist. It made me a faster reader, reviewer, and spec writer. The code is still mine; I just spend more of my time deciding what to build and less time typing it.
