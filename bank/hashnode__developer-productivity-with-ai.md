# Developer productivity with AI

# AI Doesn't Write My Code, But It Writes My Boilerplate

I used to spend entire afternoons writing the same boilerplate files: repository interfaces, DTO mappings, basic React props, and the repetitive setup that makes up the first hour of any feature. Then I started treating AI as a pair programmer instead of a magic box, and my output changed without my fundamentals eroding.

Here is how I actually use it, with the tools and numbers I track.

## 1. Scaffolding in minutes instead of hours

When I start a new feature, I prompt GitHub Copilot (or Cursor, depending on the project) with the exact shape I need:

> Generate a TypeScript React component for a user profile card. Props: name, avatarUrl, role, onEdit. Include validation with Zod, a loading state, and unit tests using Vitest.

What used to take me two hours—setting up the folder, writing the interface, stubbing the test file, configuring mocks—now takes twenty minutes. I still review every line. The AI handles the repetitive syntax; I decide the architecture.

The key is being specific. Vague prompts like "build a dashboard" produce generic code I have to throw away. Specific contracts produce code I can merge.

## 2. Reading legacy code I didn't write

I regularly inherit functions that are 300 lines long with nested conditionals and no documentation. Instead of tracing execution manually for an hour, I paste the function into Claude and ask:

> Explain what this function does. List every edge case it handles, and identify any branches that look unreachable.

It gives me a map in ten minutes. I verify the critical paths against the actual test suite, then refactor with confidence. I never paste production secrets or customer data into the prompt. That boundary is non-negotiable.

## 3. Writing the tests I would otherwise skip

I am honest: I used to skip edge-case tests because writing them felt tedious. Now I highlight a function in my editor, open Continue.dev, and request:

> Write test cases for this function, including invalid inputs, empty arrays, null values, and concurrent calls.

I get fifty lines of test code in seconds. I delete the ones that don't make sense, fix the ones that mock the wrong dependencies, and keep the rest. My test coverage went from roughly 45 percent to over 80 percent on the services I own, not because I became more disciplined, but because the friction dropped.

## 4. Commit messages and pull request descriptions

I feed the staged diff to an AI assistant and ask for a conventional commit message and a one-paragraph PR summary. It saves me five to ten minutes per change. More importantly, it forces me to articulate what changed before I ask a human to review it. If the AI-generated summary sounds confused, I know my diff is too large and I split it.

## The trade-off

The honest limitation is that AI makes it easy to ship code I do not fully understand. I have caught myself accepting a suggested regex or utility function, running the tests, seeing them pass, and merging—only to debug a subtle behavior issue two weeks later because I never internalized how the code worked. I now have a rule: if I cannot explain a block of code to a junior developer in plain language, I do not merge it, regardless of who suggested it.

AI handles the volume. I still own the responsibility.
