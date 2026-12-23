# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Fooling Myself)

I've been writing production code for over a decade, and AI tooling has changed my day-to-day more than any other shift. The honest version: it makes me faster on the parts of the job that were already mechanical, and it is dangerous on the parts that require judgment. This is the workflow I've settled on after burning time on both sides of that line.

## Where AI Genuinely Saves Me Hours

**Scaffolding and boilerplate.** Generating a DTO, a migration, a repository interface, and matching unit-test skeletons for a 12-field entity used to take me roughly 45 minutes. With inline completion, the same set takes about 8 minutes, and most of that is me reading the diff. Across a feature with five entities, that's a real, measurable chunk of a day returned to me.

**Explaining code I didn't write.** Pasting a 200-line function and asking for a plain-language summary plus a list of side effects beats stepping through it manually, especially in a legacy module where the original author is gone. I still verify, but I start from a map instead of from scratch.

**Test generation for pure functions.** Give the model the function signature and three example inputs, ask for edge cases plus tests. I expect roughly 70% of the generated tests to be usable as-is and the remaining 30% to need fixes for bad assertions or hallucinated imports. Even with that rework, it's faster than writing from a blank file.

**Mechanical refactors.** Renaming a concept across 30 files, converting callback-style code to async/await, or migrating a config format. These are high-volume, low-reasoning tasks where the model's speed compounds.

## My Actual Workflow

I treat the model like a very fast junior developer who has read every tutorial but has never shipped to production.

1. **Write the spec first.** Inputs, outputs, error cases, invariants. If I can't state these, I'm not ready to prompt; I'm still thinking.
2. **Generate a first draft** with Copilot in the editor or Cursor for multi-file edits.
3. **Run the full test suite and the type checker.** Feed compiler errors and failing test output back into the prompt verbatim.
4. **Review the diff line by line.** I check for changed behavior, missing error handling, swallowed exceptions, and anything that touches auth, money, or data deletion.
5. **Commit only what I can explain** to a teammate in under 30 seconds per file.

Roughly 60% of the lines in my merged PRs are AI-drafted. 100% are human-reviewed. That ratio is the whole game.

## Prompts That Actually Work

Vague prompts produce vague code. These patterns hold up:

- "Implement this function. Signature and three example input/output pairs are below. Do not change the signature."
- "List edge cases for this input validation, grouped by category, then generate tests for each."
- "Refactor to remove duplication. Preserve the public API exactly. Show a diff."
- "Explain what this function does, what it assumes, and what could throw."

The constraint clauses
