# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI (And Where It Still Fails Me)

I've been writing production code for twelve years. Six months ago, I started treating AI as a pair programmer rather than a search engine. My throughput on routine tasks dropped from hours to minutes. But the messy middle—architecture decisions, legacy refactors, debugging weird race conditions—barely budged.

Here's what actually changed, with numbers.

## The Setup That Works for Me

**Editor:** VS Code with GitHub Copilot (the $10/month individual plan)  
**Chat:** Claude 3.5 Sonnet via the web interface for anything requiring context > 200 lines  
**Local:** Ollama running CodeLlama-13b for offline work on planes  

I don't use Cursor, Cody, or the JetBrains AI assistant. Tried them. They add latency without better suggestions for my stack (TypeScript/Node/PostgreSQL/React).

## Where AI Saves Me Hours

### 1. Boilerplate Generation: 80% Time Reduction

Writing a new Express route with validation, error handling, logging, and OpenAPI docs used to take 25 minutes. Now:

```typescript
// I type this comment:
// POST /api/v1/projects - create project with validation, returns 201 with location header

// Copilot generates the full handler, Zod schema, error wrapper, and swagger annotations in ~3 seconds
```

I still review every line. But I'm editing, not authoring. The cognitive load difference is massive.

**Measured:** 12 routes last sprint. 4.5 hours → 45 minutes.

### 2. Test Scaffolding: 70% Faster

Give it a function signature and one happy-path example. It generates 15-20 test cases including edge cases I'd forget: empty arrays, null inputs, boundary values, type coercion weirdness.

```typescript
// My prompt:
// generate vitest tests for calculateShippingCost(weightKg: number, zone: 'domestic' | 'intl', fragile: boolean)
// example: calculateShippingCost(2.5, 'domestic', false) === 12.50
```

It catches the `zone` typo I made in the example (I wrote `'domestic'` but the enum is `'DOMESTIC'`). That alone saved a debug cycle.

### 3. SQL Migration Drafts: 60% Faster

Describe the schema change in plain English. Get a reversible migration with proper indexes, foreign keys, and a rollback statement.

```
"Add nullable published_at timestamp to articles table. Backfill with created_at for existing published rows. Add partial index for published articles sorted by published_at desc."
```

Output is PostgreSQL-fluent. I fix the index name convention (it uses `idx_` prefix, we use `ix_`) and ship.

### 4. Regex and One-Liners: Near 100%

Complex regex, jq filters, ffmpeg commands, cron expressions—I stopped memorizing syntax. Describe the input/output. Verify with one test case. Done.

## Where It Still Wastes My Time

### Architecture Decisions: Zero Help

"Should this be a separate service or a module?" "How do I handle eventual consistency between the order and inventory services?" "What's the right boundary for this bounded context?"

AI gives generic textbook answers. It doesn't know our traffic patterns, team size, deployment constraints, or the three-year-old technical debt in the payments module. I've learned to stop asking.

### Legacy Codebase Navigation: Negative Value

Pointing AI at a 50k-line spaghetti codebase and asking "where does the user permission check happen?" produces confident hallucinations. It invents files that don't exist. I waste 20 minutes verifying before realizing it's fiction.

**Better:** `grep -r "checkPermission" --include="*.ts" | head -20`

### Debugging Production Issues: Useless

"Here's a stack trace and the relevant service code. Why does this deadlock happen under load?"

AI suggests textbook fixes: "add a timeout," "use a connection pool," "avoid nested transactions." The real cause is almost always a specific query plan regression, a missing index on a join column, or a lock ordering inversion in code written four years ago by someone who left. AI has zero access to that context.

## The Workflow That Stuck

**Morning (fresh context):**
1. Write the failing test or spec comment for the new feature
2. Let Copilot generate the implementation
3. Review, fix types, run tests
4. Commit

**Afternoon (context degraded):**
1. Use chat for isolated tasks: "write a utility that converts this CSV to JSON with these transformations"
2. Paste result, run, move on
3. Don't ask follow-ups in the same session—context pollution makes it worse

**Never:**
- Ask AI to "refactor this whole module"
- Paste 500 lines and say "fix the bugs"
- Treat it as a code reviewer (it misses logic errors, flags style nits)

## One Honest Trade-off

**I've lost some "muscle memory" for APIs I used daily.**

Three years ago, I could write a full Express middleware chain from memory—error handling, request validation, rate limiting, correlation IDs. Now I tab-complete through Copilot suggestions. When Copilot is wrong (wrong status code, wrong header name), I catch it. But if I'm on a plane without internet, I'm slower.

Is that worth 10 hours/week saved? For me, yes. But it's a real cost.

## What I'd Tell My Past Self

Start with **one** repetitive task you hate. Tests. Migrations. DTOs. Measure the before/after. Don't try to "AI-ify" your whole workflow at once.

And keep a local model running. The day your internet dies or the API rate-limits you mid-sprint, you'll be glad you did.
