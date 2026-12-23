# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Breaking Production)

I resisted AI coding tools for a long time. My fear was simple: I'd stop thinking and start pasting. What changed my mind wasn't a demo or a benchmark — it was a Tuesday night deploy that failed because I'd hand-written a regex wrong. I realized I was already wasting hours on mechanical work that a model could do in seconds, and that the real skill was learning where to hand off and where to stay in control.

This is the workflow I've settled into after roughly eighteen months of daily use across three codebases. It's not a "10x developer" pitch. It's a set of habits that consistently saves me four to six hours a week and, more importantly, has not increased my production incident rate.

## What I measure

I track four numbers in a simple spreadsheet:

- **Time to first working implementation** of a feature (planning to green tests)
- **Review time** (my own and peers')
- **Bugs found in review** vs. bugs found in production
- **Lines of code written by me** vs. generated

The headline result: feature delivery time dropped about 35%. Review time stayed flat. Production bugs did not increase. The trade-off is that I now write more code per feature, because generated solutions tend to be more verbose than what I'd hand-write.

## The stack I actually use

I keep three tools in rotation:

1. **Cursor** with Claude for the editor loop. I use it for inline completions and multi-file edits.
2. **ChatGPT (API, GPT-4 class)** for architecture questions, test generation, and explaining unfamiliar code.
3. **A local model** (Llama 3 8B via Ollama) for anything touching proprietary code that can't leave my machine.

I don't use one tool for everything. Each has a different failure mode, and matching the tool to the task matters more than picking "the best" one.

## The workflow, step by step

### 1. I write the spec in comments before touching AI

Before I generate anything, I write a 5–10 line comment block describing the function signature, inputs, outputs, and edge cases. This is the highest-leverage habit I've developed. A model given a precise spec produces code I can actually use. A model given "write a function to parse dates" produces something I have to rewrite.

Example:

```python
# parse_iso_date(value: str) -> datetime | None
# Accepts ISO 8601 with or without timezone.
# Returns None for empty string, whitespace, or unparseable input.
# Does NOT raise. Logs a warning on failure.
```

That comment block takes 30 seconds to write and saves me five minutes of correction.

### 2. Generate, then immediately run

I never read generated code carefully before running it. I run it against the test suite first. Reading code that might be wrong is demoralizing and slow; running it gives me concrete failures to triage. My rule: if there are no tests, I write a smoke test before accepting the generation.

### 3. Use AI for tests, not just implementation

This is where the biggest time savings live. I paste the implementation and ask for tests covering edge cases, including ones I wouldn't think of. I then delete the trivial tests (testing that `add(1,2) == 3`) and keep the boundary cases. Typically I keep 60–70% of generated tests.

### 4. Refactor in a separate pass

I never combine "make it work" and "make it clean" in one AI prompt. First pass: functionality. Second pass: I paste the working code and ask for a refactor targeting a specific smell — "extract this into a pure function", "remove the nested conditionals", "name these variables by intent". Focused prompts get focused results.

### 5. Documentation last

I generate docstrings and README updates at the end, when the code is final. Generating docs early guarantees they'll drift.

## Where AI genuinely saves me time

- **Boilerplate**: serializers, DTOs, migration scripts, CRUD endpoints. Easily 2 hours/week.
- **Regex and parsing**: the single highest-value use case. I describe the pattern in English and test the output.
- **Debugging unfamiliar errors**: paste the stack trace plus the relevant code. Works about 70% of the time; the other 30% it hallucinates a fix that doesn't apply.
- **Onboarding to new repos**: "Explain what this service does and list its external dependencies" is a great first prompt.

## Where it wastes my time (and yours, if you're not careful)

- **Complex stateful logic**: anything with ordering dependencies, retries, or partial failure. The model produces plausible-looking code that fails on the third run. I write this by hand.
- **Performance-sensitive paths**: generated code is usually correct but rarely optimal. It allocates where it shouldn't and loops where it could vectorize.
- **Security-sensitive code**: auth flows, crypto, input sanitization. I read every line and often rewrite. The model's confident tone on security code is dangerous.
- **Large refactors spanning many files**: context windows are the bottleneck. The model loses track of invariants across files. I break these into file-by-file prompts manually.

## My guardrails

1. **Never merge generated code I haven't run.** Obvious, but I've watched senior engineers violate this under deadline pressure.
2. **Review diffs, not files.** I look at what changed, not the whole file. Generated code tends to reformat everything, which hides real changes.
3. **One concern per prompt.** "Add validation, logging, and retry logic" produces a tangled mess. Three separate prompts produce three clean diffs.
4. **Keep a "no AI" list.** Auth, payments, data migrations, anything touching P
