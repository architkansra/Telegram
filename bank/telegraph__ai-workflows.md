# AI workflows

# How I Built AI Workflows That Actually Ship Code to Production

I spent six months last year wrestling with AI coding assistants. The first three produced impressive demos that fell apart the moment I asked them to touch a real codebase. The last three gave me something I can actually deploy.

Here's what changed.

## The Problem With Most AI Coding Setups

Most people treat AI like a smarter autocomplete. They paste a file into ChatGPT, ask for a refactor, copy the response back, and wonder why the tests fail.

The failure mode is consistent: context loss. The model doesn't know your conventions, your test patterns, your dependency graph, or the three tickets you closed last month that explain why this module looks the way it does.

I tried solving this with bigger context windows. Didn't work. A 128k context window filled with irrelevant files is worse than a 4k window with the right five files.

## The Workflow That Works

### 1. Repository Mapping First

Before I ask an AI to write code, I generate a map. I use a simple script that walks the repo and outputs:

```
src/
├── auth/
│   ├── middleware.ts (247 lines) - JWT validation, role checks
│   ├── tokens.ts (89 lines) - refresh/access token logic
│   └── types.ts (34 lines) - User, Role, Permission interfaces
├── billing/
│   ├── stripe.ts (312 lines) - webhook handlers, subscription sync
│   └── plans.ts (67 lines) - plan definitions, feature flags
└── shared/
    ├── errors.ts (156 lines) - AppError subclasses, error codes
    └── logger.ts (43 lines) - pino wrapper with request context
```

This lives in `AI_CONTEXT.md` at the repo root. Every AI session starts by reading it.

### 2. Convention Documents

I maintain three markdown files the AI reads before touching code:

**`AI_CONVENTIONS.md`** — 200 lines of non-negotiable patterns:
- Error handling: always return `Result<T, AppError>` from services, never throw
- Database: use the query builder, raw SQL only in migrations
- Testing: vitest, mock external services with MSW, 80% coverage gate
- Naming: `getUserById` not `fetchUser`, `createSubscription` not `subscribe`

**`AI_ARCHITECTURE.md`** — 150 lines on module boundaries:
- Auth knows nothing about billing
- Billing imports auth types only through `shared/types`
- Webhooks are pure functions, side effects pushed to edges

**`AI_PITFALLS.md`** — 80 lines of "don't do this":
- Don't add fields to `User` interface — extend via `UserMetadata`
- Don't import Stripe types outside `billing/stripe.ts`
- Don't write integration tests for pure logic

### 3. The Prompt Template

Every task uses this structure:

```
## Task
[One sentence: what changes, why, acceptance criteria]

## Context Files
@AI_CONTEXT.md
@AI_CONVENTIONS.md
@AI_ARCHITECTURE.md
@AI_PITFALLS.md
@src/auth/middleware.ts
@src/auth/types.ts
@tests/auth/middleware.test.ts

## Constraints
- No new dependencies
- Must pass existing tests
- Add tests for new branches
- Follow Result<T, E> pattern from shared/errors.ts

## Output Format
Return only the changed files as unified diffs.
```

I paste this into Cursor's chat with the relevant files @-referenced. The model returns diffs. I apply, run tests, iterate.

### 4. Verification Loop

The AI doesn't get to say "done." I run:

```bash
npm run typecheck && npm run lint && npm run test -- --run
```

If any fail, the error output goes back to the AI with the same prompt template. Usually resolves in 2-3 rounds.

## Concrete Results

On a 40k LOC TypeScript codebase:

| Metric | Before | After |
|--------|--------|-------|
| Time to implement a new webhook endpoint | 2.5 hours | 35 minutes |
| Bugs caught in PR review | ~3/PR | ~0.5/PR |
| Test coverage on new code | 62% | 91% |
| Context-switching fatigue | High | Low |

The 35 minutes includes: writing the prompt, applying diffs, running verification, fixing the inevitable type error on round two.

## Where This Breaks

**The honest limitation:** this workflow assumes the codebase already has consistent conventions. I tried onboarding it to a legacy PHP codebase with zero tests, mixed patterns, and global state everywhere. The AI hallucinated patterns that didn't exist, and the convention documents became a fiction.

It took me two weeks to clean up the mess.

If your codebase doesn't have enforced patterns — linters that fail CI, architectural boundaries that the compiler checks, a test suite that actually runs — the AI will amplify the chaos. Fix the foundation first. The workflow is a force multiplier, not a foundation builder.

## Tools I Actually Use

- **Cursor** — for the @-referencing and diff application
- **Aider** — when I need to make coordinated changes across 8+ files
- **Custom context generator** — 120 lines of Node that builds `AI_CONTEXT.md` on every commit
- **Git hooks** — regenerate context on `pre-commit`, validate conventions on `pre-push`

The context generator is the only custom tool. Everything else is off-the-shelf configured deliberately.

## One More Thing

I don't use this for everything. Exploratory spikes, throwaway scripts, one-off data migrations — I just write those myself. The workflow overhead isn't worth it for code that lives less than a week.

But for anything that touches the main branch? The template, the context, the verification loop — it's become muscle memory. The AI handles the boilerplate and the mechanical refactors. I handle the decisions that require knowing why the system exists at all.

That division of labor is the only one that's survived contact with production.
