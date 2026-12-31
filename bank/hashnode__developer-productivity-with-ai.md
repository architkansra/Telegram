# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI (And Where It Still Falls Short)

I used to spend three hours writing a REST API with proper error handling, validation, and tests. Last month I built the same thing in 47 minutes. The difference wasn't skill—it was changing how I work with AI tools.

Here's the workflow that actually works for me, the tools I pay for, and the honest trade-offs I've accepted.

## My Actual Setup

**Primary:** Cursor (Pro, $20/month) — I switched from VS Code + Copilot because Cursor's Composer mode lets me edit multiple files in one conversation. That matters when you're refactoring across routes, services, and tests simultaneously.

**Secondary:** Claude 3.5 Sonnet via API ($0.003/1K tokens) — For architecture decisions and code reviews. I paste a 2,000-line file and ask "what's the technical debt here?" It catches circular dependencies I missed.

**Local:** Ollama with CodeLlama-34B — For offline work and proprietary codebases. Slower, but zero data leaves my machine.

## The Workflow That Stuck

### 1. Spec First, Code Second

I write a `SPEC.md` before touching code. Example:

```markdown
## POST /api/v1/orders
- Auth: Bearer token (JWT, 15min expiry)
- Body: { items: [{ sku, qty }], shippingAddressId }
- Validation: sku must exist, qty 1-99, address belongs to user
- Returns: 201 { orderId, estimatedShipDate }
- Errors: 400 (validation), 401 (expired), 404 (sku/address), 409 (inventory)
- Side effects: decrement inventory, emit OrderCreated event
```

I feed this to Cursor Composer: "Implement this spec. Use our existing patterns in `src/routes/orders.ts`, `src/services/inventory.ts`, and `src/events/publisher.ts`. Write tests in `tests/orders.test.ts`."

It generates ~80% correct code on first pass. I fix the rest.

### 2. Test-Driven AI Development

I write the test file first—happy path, edge cases, error states. Then I ask AI to make them pass. This forces me to define behavior upfront and gives the AI a verifiable target.

My test count went from ~40% coverage to 87% in two months because writing tests became the *easy* part.

### 3. Incremental Context Feeding

Don't dump the whole codebase. I use `@file` references in Cursor:

```
@src/middleware/auth.ts @src/utils/errors.ts @src/config/env.ts
Add rate limiting to the order endpoint. 100 req/min per user. Return 429 with Retry-After header.
```

Three files, focused context, clean result. Dumping 50 files produces hallucinated imports and broken patterns.

### 4. The "Explain This" Loop

When AI generates something I don't fully understand, I highlight it and ask: "Explain the race condition risk here and how your solution prevents it."

If it can't explain clearly, I don't merge it. This caught a distributed lock bug that would've caused duplicate orders under load.

## Concrete Numbers From My Last 6 Months

| Metric | Before AI | After AI |
|--------|-----------|----------|
| New feature (CRUD + tests) | 3-4 hours | 45-75 min |
| Bug fix (root cause + fix + test) | 1-2 hours | 20-40 min |
| Code review time (per PR) | 25 min | 12 min |
| Test coverage | 42% | 87% |
| Context switching (tabs/day) | ~40 | ~18 |

The review time dropped because AI writes clearer commit messages and PR descriptions than I do. I still read every line—but I'm reading *intent* first, syntax second.

## Where It Still Fails Me

**Architecture decisions.** AI optimizes for local correctness, not system coherence. It'll happily add a fifth microservice when a module would've sufficed. I've reverted three "AI-suggested" service extractions that created deployment nightmares.

**Domain logic with implicit rules.** My pricing engine has 47 business rules accumulated over 6 years. AI hallucinates rules that sound plausible but don't exist. I now keep a `RULES.md` and feed it explicitly—but even then, it misses interactions between rules.

**Performance tuning.** Ask it to "optimize this query" and it adds indexes that help the query but wreck write throughput. I still run `EXPLAIN ANALYZE` myself.

**The honest trade-off:** I ship faster but understand *less* of the codebase deeply. When something breaks at 2 AM, I'm debugging code I didn't write line-by-line. I mitigate this by forcing myself to rewrite one AI-generated module per week from scratch—no Copilot, no Cursor. Just me and the docs. It keeps my mental model current.

## What I'd Tell My Past Self

1. **Pay for the good tools.** The $20/month for Cursor Pro pays for itself in one afternoon. Free tiers have context limits that break flow.

2. **Build a prompt library.** I have 12 saved prompts for recurring tasks: "add structured logging," "implement idempotency key," "generate OpenAPI spec." Consistency compounds.

3. **Don't abdicate responsibility.** AI is a power tool, not an autopilot. You're still the pilot.

4. **Measure what matters.** Track cycle time, not lines of code. My LOC/day dropped 30% but value delivered doubled.

---

The tools will change. The principle won't: use AI for the mechanical 80%, keep the architectural 20% for yourself. That ratio feels sustainable.
