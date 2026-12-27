# Developer productivity with AI

# How I Ship Code Faster with AI

I used to spend afternoons writing boilerplate API endpoints by hand. Now I spend those same afternoons reviewing code an AI wrote for me. The difference isn't that I write less code; it's that I write less *dumb* code.

Here is the workflow I actually use, the tools I pay for, and the one trade-off I refuse to ignore.

## My Stack

- **GitHub Copilot** for inline autocomplete inside VS Code
- **Cursor** for multi-file refactoring and chat-driven edits
- **Claude** for architecture decisions and explaining legacy code
- **Obsidian** for writing specifications before I touch a codebase

I do not use AI to generate entire applications from a one-sentence prompt. I use it to remove the mechanical friction between knowing what to build and having it compile.

## Step 1: Write the spec first

Before I open my editor, I write a short markdown file describing the feature. I include inputs, outputs, error cases, and the database tables involved. Then I paste that spec into Claude and ask for a suggested file tree and interface definitions.

This forces me to think through the design before autocomplete starts suggesting code. It also gives me a reference point to check the AI's output against later.

## Step 2: Scaffold with autocomplete

Once I have the file tree, I create the empty files and let Copilot fill in the imports and type definitions. I write a function signature and a docstring describing what the function should do, then accept the suggested body line by line.

For example, I recently needed a data transformer that normalized inconsistent timestamp formats from a third-party API. I wrote:

```ts
export function normalizeTimestamp(raw: unknown): Date | null {
  // Accepts ISO strings, Unix milliseconds, or null
  // Returns null for unparseable input
}
```

Copilot suggested the parsing logic. I reviewed it, adjusted the timezone handling, and moved on. A task that used to take me about forty-five minutes of looking up regex patterns and edge cases took me eight minutes.

## Step 3: Refactor with context

When a file grows past two hundred lines, I select the whole block in Cursor and ask it to extract repeated logic into a service layer. I specifically request that it keep existing error-handling patterns and add JSDoc comments.

The key is to review every change before accepting it. AI tends to introduce "plausible" bugs—off-by-one errors in loops, missing null checks, or imported modules that don't exist in my project. I treat every suggestion as a pull request from a junior developer who is fast but occasionally careless.

## Step 4: Generate tests last

I write tests for the happy path manually, then ask the AI to generate edge-case tests: empty inputs, malformed JSON, rate-limit responses, concurrent writes. I run them, fix the failures, and keep the ones that actually catch regressions.

On one module, this pushed my test coverage from forty percent to seventy-eight percent in a single focused session. More importantly, it caught a date-parsing bug that only appeared in February.

## The Honest Limitation

AI writes code faster than I can verify it. I spend more time reading and reviewing now than I used to spend typing. If I accept suggestions without running the test suite, I ship subtle bugs that take longer to fix than the time I saved writing the code in the first place. Speed without review is just technical debt with better formatting.

## Bottom Line

AI does not replace my judgment. It replaces the tedious parts of implementation—boilerplate, syntax lookup, and repetitive refactoring. My job is still to decide what to build, verify that it works, and maintain it when it breaks. The tools just get me to a working draft sooner.
