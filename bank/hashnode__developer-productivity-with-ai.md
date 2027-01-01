# Developer productivity with AI

# Shipping Code Faster with AI: My Daily Workflow

I spent three hours debugging a regex that should have taken twenty minutes. The pattern looked correct in isolation, but it failed against real input in ways I did not anticipate. That afternoon, I started treating AI as a pair programmer rather than a search engine. It changed how I ship code, though not in the way most tutorials describe.

## My stack

I work primarily in TypeScript and Go. My editor setup is Cursor for AI-native editing, Continue for local model integration, and GitHub Copilot for inline completions. I run a small Ollama instance on my machine for private repositories so I never send source code to a public API. The repo I maintain has roughly 50,000 lines across services, shared packages, and infrastructure definitions.

I accept about 40 percent of Copilot’s inline suggestions. The rest I reject or rewrite. My rule is simple: if I do not understand a suggestion well enough to explain it in a code review, I do not commit it.

## Step 1: Generate boilerplate, then delete half of it

When I start a new feature, I write a comment describing the contract, not the implementation.

```typescript
// Fetches user preferences from the cache layer.
// Falls back to the database if the cache misses.
// Returns null if the user does not exist.
async function getUserPreferences(userId: string): Promise<Preferences | null>
```

I trigger completion and let the AI draft the function. A typical first pass is 60 lines with error handling, logging, and retries. I review it line by line and usually cut it to 30 lines by removing redundant checks the framework already handles. The AI draft saves me from typing the happy path, but I still write every error branch myself.

## Step 2: Refactor with context

I select a block of code and ask the assistant to extract a method or rename a variable across the file. Before I accept, I run the test suite. My test command takes about 90 seconds. If the refactor breaks anything, I revert immediately rather than debugging AI-generated indentation errors.

Example prompt I use repeatedly:

> Extract the validation logic in this function into a pure function. Keep all error messages identical. Do not change the public API.

This works best when the selected block is under 80 lines. Larger refactors tend to introduce subtle behavior changes that tests do not catch.

## Step 3: Debug with hypotheses, not answers

When an error occurs, I copy the stack trace and the surrounding 40 lines into the chat window. I ask for three possible causes, ranked by likelihood. I do not ask it to fix the bug directly. Instead, I pick the most plausible hypothesis and verify it with a debugger or a targeted unit test.

Last month, this approach caught a nil pointer in a Go service that the AI had attributed to a JSON parsing issue. The real problem was a missing database migration. The AI saved me from guessing, but I still had to confirm the root cause myself.

## Step 4: Write documentation last

I generate docstrings after the code is stable. The AI produces reasonable descriptions of parameters and return values, but it often invents edge cases that do not exist. I treat its documentation draft as a first pass and trim anything I cannot verify by reading the implementation.

## The honest limitation

AI writes plausible-looking code faster than I can review it. That speed becomes a liability in security-sensitive paths, such as authentication or cryptography, where a subtle bug compiles cleanly and passes tests. I spend extra time reviewing those sections manually, which means the net time savings for critical code is closer to 15 percent than the 40 percent I see for routine feature work.

## What I keep in mind

AI handles syntax and boilerplate well. It does not understand my product requirements
