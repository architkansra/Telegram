# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend three hours on a feature that now takes ninety minutes. The difference isn't typing speed—it's knowing exactly where AI saves time and where it creates technical debt I have to clean up later.

## The Workflow That Actually Works

**Morning: Spec-first, code-second**

I write a detailed spec in a markdown file before opening my editor. Five to ten bullet points covering inputs, outputs, edge cases, and the one weird business rule nobody remembers. Then I feed that spec to the AI with a prompt like:

> Implement this spec in TypeScript. Use the existing `UserService` pattern from `src/services/user.ts`. Return a Result type, never throw. Include unit tests for the happy path and the three error cases listed.

The key constraint: *reference existing patterns*. Without that, the AI invents its own architecture and I spend more time rewriting than writing.

**Midday: The review loop**

I don't accept the first output. I run the tests, check the diff, and ask for specific fixes:

- "Move the validation logic to `validators/user.ts` to match the pattern in `validators/order.ts`"
- "The error message for duplicate email should include the conflicting ID"
- "Add a test for the race condition when two requests hit this endpoint simultaneously"

Three to four iterations usually gets me production-ready code. Total time: twenty minutes of prompting versus ninety minutes of writing from scratch.

**Afternoon: Refactor with context**

This is where most people stop. I take the working code and ask:

> Review this for: 1) duplicate logic that should be extracted, 2) any violation of our domain-driven design boundaries, 3) test coverage gaps.

The AI catches things I miss—unused imports, a service that knows too much about the database schema, a missing integration test. But I still read every line. The AI is a second pair of eyes, not a replacement for mine.

## Tools I Actually Pay For

| Tool | Monthly Cost | What It Replaces |
|------|--------------|------------------|
| GitHub Copilot (Business) | $19 | Stack Overflow searches, boilerplate |
| Cursor Pro | $20 | Context switching between files |
| Claude API (pay-per-use) | ~$15 | Complex refactoring, architecture reviews |

Total: ~$54/month. My billable rate makes that back in one hour.

## The Honest Trade-off

**I've lost some muscle memory.**

Six months ago I could write a React custom hook with `useReducer` and `useCallback` from memory. Now I tab-complete through it and occasionally forget the dependency array rules. When the AI hallucinates a hook that looks right but causes stale closures, I catch it—but only because I *used to know* the pattern cold.

Junior developers using this workflow from day one won't build that intuition. They'll ship faster but debug slower when the AI is wrong in subtle ways.

## My Guardrails

1. **Never paste code I haven't read and run.** Obvious, but violated constantly.
2. **AI writes tests, I write the tricky ones.** Property-based tests, contract tests, anything requiring domain knowledge.
3. **One file per prompt.** Multi-file refactors get messy. I do them file by file with a shared context document.
4. **Commit after every successful iteration.** `git commit -m "ai: add user validation per spec"` lets me bisect when something breaks later.

## The Metric That Matters

Not lines of code. Not commits per day.

**Time from "I understand the problem" to "tests pass in CI."**

That dropped from 2.5 hours to 1.2 hours on average across my last twenty tickets. The variance also shrank—fewer "this took all day because I got stuck on a type error" days.

The code isn't better. It's just as good, faster. That's the win.
