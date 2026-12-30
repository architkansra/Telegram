# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend four hours on a feature that now takes me ninety minutes. The difference isn't typing speed—it's knowing exactly what to delegate to AI and what to keep in my own hands.

## The Setup That Actually Works

I run a local-first workflow. My IDE is VS Code with Continue.dev pointed at a local Llama 3.1 70B model via Ollama. For anything involving secrets, proprietary logic, or customer data, nothing leaves my machine. For boilerplate, tests, and refactoring, I use Claude 3.5 Sonnet through the Anthropic API with a strict system prompt that forbids hallucinated APIs.

The key insight: **context window management matters more than model choice.**

I keep a `CONTEXT.md` file in every project root. It contains:
- Architecture decisions and why we made them
- Current tech stack versions (Node 20.11, PostgreSQL 15, React 18.2)
- Naming conventions we actually follow
- Known gotchas: "The payment webhook expects camelCase but our database uses snake_case"

Before any AI session, I paste the relevant section. This cuts hallucination rates from ~30% to under 5% in my experience.

## What I Delegate (And the Prompts That Work)

### 1. Test Generation — 70% Time Savings

```typescript
// My prompt template:
"Write unit tests for this function using Vitest. 
Follow our convention: describe blocks for each behavior, 
test names as 'should [expected behavior] when [condition]'.
Mock external dependencies only. 
The function handles [specific edge case: null input, empty array, rate limit 429].
Return only the test file."
```

I still review every assertion. Last month, the AI missed a race condition in our idempotency key generator because the test didn't simulate concurrent requests. I added that test manually. The AI wrote the other forty-seven tests in three minutes.

### 2. Boilerplate CRUD — 85% Time Savings

Give it the schema, get the repository, service, controller, and DTOs. But I specify:

> "Use our existing BaseRepository pattern. Throw AppError with ERROR_CODES.ValidateFailed for validation errors. Paginate with cursor-based pagination, not offset. Include the exact TypeScript types from our shared package."

Without those constraints, it invents patterns that don't exist in our codebase.

### 3. Refactoring Legacy Code — 60% Time Savings

I paste a 300-line function and ask:

> "Extract pure functions. Keep the same public interface. Add JSDoc for each extracted function. Flag any side effects you find."

It finds side effects I missed twice last quarter. But it also once "optimized" a database query by removing a `FOR UPDATE` lock that prevented double-spending. **Always verify business logic changes against requirements, not just syntax.**

## What I Never Delegate

- **Architecture decisions** — AI optimizes for local coherence, not system-wide tradeoffs
- **Security-sensitive code** — Auth, encryption, payment flows stay human-written
- **Performance-critical paths** — The hot path in our ingestion pipeline (50k events/sec) is hand-tuned
- **API contract changes** — Breaking changes require product discussion, not code generation

## The Honest Trade-off

My pull request size increased 3x. Reviewers now spend more time reading generated code than hand-written code. I mitigate this by:

1. **Smaller, focused PRs** — One AI-assisted task per PR
2. **Explicit comments** — `// AI-generated: test coverage for validateWebhookSignature` so reviewers know what to scrutinize
3. **Running the full test suite locally** — Not just the changed files. CI catches what I miss, but local runs save the round-trip

## My Metrics After Six Months

| Metric | Before | After |
|--------|--------|-------|
| Feature cycle time (avg) | 4.2 hrs | 1.6 hrs |
| Bugs per 1k lines | 2.1 | 1.8 |
| PR review time | 45 min | 38 min |
| Time writing tests | 35% | 12% |

Bug rate dropped slightly because I write *more* tests now, not fewer. The review time barely moved because reviewers caught AI-specific issues: invented constants, wrong error codes, missing null checks.

## The Workflow in Practice

```bash
# 1. Start feature
git checkout -b feat/webhook-retry-logic

# 2. Update CONTEXT.md with new decisions
# 3. Ask AI for test file first (TDD)
# 4. Implement to make tests pass
# 5. Ask AI for integration test scaffolding
# 6. Manual verification against staging
# 7. PR with context summary for reviewers
```

Step 3 is the force multiplier. Writing tests first forces me to define the contract clearly. The AI then implements to that contract. When the implementation drifts, the tests fail immediately.

## One Tool That Changed Everything

`git worktree` + AI. I spin up a worktree for each AI task:

```bash
git worktree add ../feature-ai-task feat/webhook-retry-logic
cd ../feature-ai-task
# Run AI prompts, iterate, test
# When done, commit and remove worktree
```

This keeps my main working tree clean. I can run the full test suite in the main tree while the AI experiments in the worktree. No stashing, no conflicts, no "wait, which version am I looking at?"

---

The productivity gain isn't magic. It's discipline: strict context, explicit constraints, human verification at the boundaries. The AI writes code. I remain responsible for the system.
