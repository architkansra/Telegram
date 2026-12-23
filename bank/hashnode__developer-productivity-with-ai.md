# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I write production backend code every day, and AI has become part of my workflow the same way a second monitor did a few years ago. It is not a magic button. It is a fast, occasionally wrong junior partner that I have learned to manage. Here is the exact system I use to get real speed without letting hallucinated APIs or bloated diffs into my repositories.

## The Setup I Actually Use

I keep three tools in rotation and use each for one job:

- **GitHub Copilot** in VS Code for inline completions while typing
- **Claude** in a browser tab for architecture questions, refactoring plans, and anything where I need to paste more than a screen of context
- **Cursor** only when I want the editor to apply a multi-file edit and I am willing to review every hunk manually

I do not let any of them commit or open PRs. Every line that reaches the codebase passes through my hands first.

## Where the Speed Actually Comes From

Most of my gains come from four small habits, not from asking an AI to "write the feature."

### 1. I write the spec in comments before any code

Before touching implementation, I write a short block comment describing inputs, outputs, error cases, and edge cases. Then I ask the AI to propose an approach in plain English, not code. If the approach is wrong, I correct it in one sentence. Only then do I let it draft implementation. This single habit cut my rework time roughly in half because the model stops guessing at intent.

### 2. Boilerplate and tests, never logic I do not understand

I happily generate CRUD endpoints, DTO mapping, serialization, and unit test scaffolding. I do not generate business rules I have not reasoned about. The test scaffolding is especially valuable: I prompt with "write tests for these three behaviors: X, Y, Z" and then delete the cases that assert implementation details instead of outcomes.

### 3. Debugging with a forced root-cause step

When a test fails or a request 500s, I paste the error, the relevant function, and the stack trace. I explicitly ask: "Give me three possible root causes ranked by likelihood, and do not propose a fix yet." Forcing the diagnosis first prevents the model from applying a patch that makes the error disappear while hiding a real bug.

### 4. Refactoring in small, reviewed chunks

I never accept a "refactor this whole module" prompt. I ask for one transformation at a time: "extract this validation into a pure function," then "rename these parameters for clarity," then "move this to the repository layer." Each diff is small enough to review in under a minute, which keeps me the actual author of the code.

## The Numbers

On a typical week I ship about the same feature count as before, but I spend noticeably less time on mechanical work. Roughly six hours a week move from typing and debugging toward design and review. My PRs are smaller, and review comments from teammates focus on intent rather than syntax. Test coverage on new code is higher because generating tests became cheap.

## The Honest Limitation

The biggest trade-off is confidence theater. AI suggestions look finished. They compile, they pass the obvious happy path, and they use plausible names. But they regularly invent methods on libraries that do not exist, especially for less popular frameworks or newer versions of common ones. I once accepted a generated migration that referenced a column rename API that sounded right and was completely fictional. It failed only at runtime in staging.

My fix is boring: I verify every external API call against the actual documentation or source, and I run the generated code before I trust it. The speed gain disappears if I skip review. That is the tax, and it is non-negotiable.

## A Rule I Never Break

If I cannot explain every line of a diff in a code review without looking it up, I do not merge it. AI makes me faster at producing code. It does not make me faster at owning it. The moment I blur that line, the productivity gain becomes technical debt with a clean commit message.
