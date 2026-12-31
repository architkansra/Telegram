# Developer productivity with AI

# AI Is My Pair Programmer, Not My Replacement

I stopped fighting autocomplete and started treating AI like a junior developer who reads fast but needs constant supervision. It writes code faster than I can type, but I still review every line before it touches production.

Here is the workflow I use, the tools I keep open, and the one trade-off I accept.

## The tools I actually use

I keep three tools in my daily rotation:

- **GitHub Copilot** for inline suggestions inside my IDE.
- **Cursor** for multi-file refactoring and architecture questions.
- **Obsidian** for saving reusable prompt templates so I do not rewrite them from scratch.

I do not switch between ten different AI products. I picked two that integrate with my editor and one place to store prompts, then I stopped looking.

## My concrete workflow

When I start a feature, I follow the same sequence every time:

1. **Write the contract first.** I define the function signatures, input types, and expected outputs before I ask AI for anything. If I cannot describe the interface in plain English, the AI will not produce something I can trust.
2. **Prompt with constraints.** I tell it the language, framework version range, forbidden dependencies, and performance requirements. Example: "Write a Go handler that parses JSON, validates the email field with a regex, and returns a 400 status on invalid input. Do not use external validation libraries. Return the error message as JSON."
3. **Generate in small chunks.** I ask for one function or one test file at a time. Large blocks of AI-generated code are harder to verify and easier to skim over.
4. **Run the tests immediately.** I paste the generated code, run my test suite, and fix compilation errors before I move on. If it does not compile in under two minutes, I rewrite it manually.
5. **Refactor and delete.** I remove unused imports, rename variables to match my codebase conventions, and inline anything that looks generic. I never ship AI-generated variable names like `result1` or `dataArray`.

## Specific numbers from my work

- Writing boilerplate for a new API route used to take me about 25 minutes. With AI generating the route, controller stub, and basic validation, I get to a compile-able skeleton in roughly 3 minutes.
- I usually ask for 5 to 8 unit tests per function. Typically 3 compile without changes, 2 need small fixes, and 1 is wrong enough that I discard it and write it myself.
- I spend roughly 20 percent of my coding time reviewing AI output instead of writing from scratch. That time is not wasted; it is the cost of keeping the code maintainable.

## The review layer I do not skip

AI writes plausible-looking code. It also writes code that imports deprecated functions, catches errors too broadly, or assumes a database column exists that does not. Before I commit anything AI-assisted, I ask:

- Can I explain this logic to a teammate in a code review?
- Does this handle the empty input, the null pointer, and the timeout?
- Did it introduce a dependency I did not approve?

If the answer to any of those is no, I rewrite the block manually.

## The honest limitation

The biggest trade-off is skill atrophy. If I let AI write the logic and never read the result, I become a debugger instead of a developer. When a generated regex backtracks on a long string or a Promise chain swallows an error at 2 a.m., I am the one who has to understand why. AI speeds up delivery, but it does not remove the need to know what the code is doing.

## Bottom line

I use AI to handle the repetitive parts—boilerplate, test scaffolding, and routine refactoring—so I can spend more time on the parts that actually require judgment:
