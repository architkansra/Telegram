# Developer productivity with AI

# How I Use AI to Ship More Code Without Losing Understanding

I stopped asking AI to “build the feature.” That request produces a large diff that looks finished and hides three decisions I still have to make: data shape, error handling, and ownership. Instead, I use AI as a fast typing assistant inside a workflow I control.

## My default split

- **Copilot-style inline completion** for boilerplate I already know: test setup, DTOs, mapping functions, repetitive CRUD methods.
- **Chat-style assistant** for narrowing a problem: “Given this failing test and this function, what are the three likely causes?”
- **Editor agent** for mechanical refactors across many files: renames, import cleanup, moving a utility into a shared package.

I keep the creative and risky work manual: public API design, database migrations, permission checks, and anything touching money, auth, or user data.

## A concrete workflow for one task

Suppose I need to add a `lastLoginAt` field to a user profile response.

1. I write the failing test first.  
   I want the response to include `lastLoginAt` in ISO 8601 format, or `null` for accounts that have never logged in.

2. I ask the assistant for a patch, not a feature.  
   My prompt includes the controller, serializer, test, and the relevant type definitions. I ask for the smallest change that makes the test pass and nothing else.

3. I cap the diff.  
   If the suggested change is more than 80 lines, I split the task. Large diffs usually mean the assistant invented extra structure I did not request.

4. I review every line before running anything.  
   I look for invented methods, broad `try/catch` blocks, and default values that silently change behavior.

5. I run the targeted test, then the full suite for the affected package.  
   A passing unit test is not enough; I also run type checking and linting.

6. I remove dead code the assistant added.  
   AI tools often create helper functions “just in case.” I delete them unless a test needs them.

## Prompt template I reuse

```text
Context:
- File: src/users/user.serializer.ts
- Current behavior: returns id, email, createdAt
- Required behavior: also return lastLoginAt as ISO string or null
- Failing test: tests/users/serializer.test.ts

Task:
Make the smallest change needed to pass the test.
Do not refactor surrounding code.
Do not add dependencies.
List assumptions before code.
```

The “list assumptions” line matters. It forces the model to expose guesses about time zones, null handling, and field naming before I accept the patch.

## Where AI saves the most time

The biggest win is not writing new code. It is reducing lookup friction.

- I can ask, “Where is the retry logic for this HTTP client?” and get a starting point instead of grepping through five packages.
- I can ask for a migration draft from an existing schema, then verify it line by line.
- I can ask for test cases I missed: empty arrays, expired tokens, duplicate keys, and boundary values.

I still own the final answer. The assistant gives me a draft; the diff is mine.

## A rule that prevents bad habits

I do not accept code I cannot explain in one sentence. If I cannot say, “This reads the cached value first and falls back to the database on miss,” I stop and rewrite it manually. AI makes it easy to ship code that works today and confuses everyone next month, including me.

## Honest limitation

AI is weakest at code with hidden invariants. It may suggest a fix that passes tests but violates an unwritten rule, such as “this endpoint must never return soft-deleted records” or “this queue message must be idempotent.” Tests rarely encode every invariant, so I keep a short checklist of domain rules next to each service and review AI output against it.

## A small habit that compounds

After each AI-assisted change, I add one test that would have caught the mistake I almost accepted. Over time, that turns the assistant from a shortcut into a faster way to build a safer codebase.
