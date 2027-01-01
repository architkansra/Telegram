# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI (And Where It Still Falls Short)

I used to spend six hours on a feature that now takes me two and a half. The difference isn't magic—it's knowing exactly where AI accelerates me and where it creates more work than it saves.

## The Setup That Actually Works

I run a local-first workflow with **Cursor** as my primary editor, **Claude 3.5 Sonnet** for architecture discussions, and **GitHub Copilot** for inline completions. I pay for all three because the $50/month combined cost pays for itself in a single afternoon of avoided context-switching.

My rule: AI writes the first draft. I write the second. I never accept a suggestion without reading it line by line.

## Where AI Saves Me Hours

### Boilerplate That Used to Eat Mornings

Last month I needed a REST API with authentication, rate limiting, and OpenAPI docs for a side project. Three years ago this was a full day. With Cursor's `@codebase` context, I described the requirements in a comment block, hit `Cmd+K`, and got:

- Express + TypeScript scaffold with Zod validation
- JWT middleware with refresh token rotation
- Redis-backed rate limiter (100 req/min per IP)
- Swagger UI at `/docs` with all schemas generated from Zod

**Time: 47 minutes.** I spent another 20 minutes fixing the refresh token expiry logic—the AI had set it to 7 days instead of my required 30.

### Test Generation That Catches Real Bugs

I feed the AI my implementation and ask: "Write integration tests for the happy path, then three edge cases a junior dev would miss."

For a payment webhook handler, it generated tests covering:
- Idempotency key replay (caught a duplicate charge bug)
- Malformed signature header (prevented 500 errors from Stripe retries)
- Network timeout during downstream service call (revealed missing circuit breaker)

**Result: 84% coverage in 15 minutes vs. 2 hours manual.** I still write unit tests myself—the AI tends to mock too aggressively.

### Refactoring Legacy Codebases

I inherited a 12,000-line React codebase with zero tests and prop drilling six levels deep. I asked Cursor to:

1. Identify all components using `useContext` for the same three values
2. Extract a single `AppProvider` with TypeScript interfaces
3. Update every consumer component

**Two hours.** Would have taken me two days manually. The AI missed one dynamic import in a lazy-loaded route—I caught it during the smoke test.

## Where AI Creates More Work

### Architecture Decisions It Can't Make

I asked Claude to design a microservice boundary for a monolith split. It gave me a clean domain-driven design with event sourcing. Beautiful on paper. 

**The problem:** It didn't know our team of three can't operate Kafka, our compliance team forbids event replay, and our latency budget is 50ms p99.

I spent three hours explaining constraints, then designed the boundary myself in 45 minutes. AI doesn't know your organizational reality.

### Debugging Production Issues

When our checkout service started returning 502s under load, I pasted the stack trace and Docker configs into Claude. It suggested:
- Increase Node.js `--max-old-space-size`
- Add connection pooling to PostgreSQL
- Implement request queuing

**None worked.** The real issue: a third-party fraud API with a 2-second timeout that our circuit breaker didn't account for. AI sees code, not system behavior.

### The "Almost Right" Trap

This is the biggest time sink. AI generates code that *looks* correct but has subtle bugs:

```typescript
// AI suggestion
const user = await db.users.findUnique({ 
  where: { email }, 
  include: { subscriptions: true } 
});
return user.subscriptions[0]; // Crashes when user has zero subscriptions
```

I now add a comment: `// TODO: handle empty array` before accepting any data access code. Learned this after three production incidents.

## My Actual Workflow

| Task | Tool | Time Before | Time Now | Verification Step |
|------|------|-------------|----------|-------------------|
| New endpoint + tests | Cursor + Copilot | 3-4 hrs | 45 min | Run tests, check OpenAPI |
| Bug fix in unknown codebase | Cursor `@codebase` | 2-3 hrs | 30 min | Add failing test first |
| Database migration | Claude (planning) + Cursor (SQL) | 1 hr | 15 min | Run against staging copy |
| Code review | Manual (AI assists) | 30 min | 20 min | I read every diff |

## The Honest Trade-off

**I've lost some deep understanding of code I didn't write.**

When AI generates a complex regex for log parsing or a recursive tree traversal, I often can't explain *why* it works six months later. I mitigate this by:
- Adding explanatory comments for anything non-obvious
- Rewriting one AI-generated function per week from scratch
- Keeping a "patterns I should know" Notion page

But there's no free lunch. The 50% speedup comes with a maintenance tax I'm still calculating.

## Start Small

Don't overhaul your workflow. Pick **one** repetitive task this week:
- Generate a CRUD endpoint with tests
- Convert a JavaScript file to TypeScript with strict mode
- Write a GitHub Actions workflow from a description

Measure the time. Read every line. Decide if it's worth it for *your* codebase, your team, your constraints.

The AI isn't replacing you. It's handling the typing so you can focus on the decisions that actually matter.
