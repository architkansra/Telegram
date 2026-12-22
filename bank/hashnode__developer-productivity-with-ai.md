# Developer productivity with AI

# How I Cut My Coding Time in Half with AI (And Where It Still Falls Short)

I used to spend three hours writing a GraphQL resolver with proper error handling, pagination, and tests. Last week I did it in 45 minutes. The difference wasn't skill—it was changing *where* I apply AI in my workflow.

Most developers treat AI as a code generator. That's the wrong mental model. Here's what actually works.

## The Workflow Shift That Changed Everything

**Before:** I'd ask ChatGPT to "write a function that does X." It would give me plausible-looking code with subtle bugs—off-by-one errors, missing null checks, wrong async patterns. I'd spend more time debugging generated code than writing from scratch.

**After:** I use AI for *scaffolding and transformation*, not generation from scratch.

My actual loop now:
1. **I write the signature and types first** — the contract matters more than implementation
2. **AI fills in the boilerplate** — error handling, logging, serialization, test scaffolding
3. **I refactor the critical paths** — the 20% of code that handles 80% of the complexity
4. **AI writes the tests** — but I review every assertion

Concrete example: building a rate limiter for an API gateway.

```typescript
// I wrote this — the core logic
interface RateLimitConfig {
  windowMs: number;
  maxRequests: number;
  keyGenerator: (req: Request) => string;
}

class TokenBucketRateLimiter {
  private buckets = new Map<string, { tokens: number; lastRefill: number }>();
  
  constructor(private config: RateLimitConfig) {}
  
  async checkLimit(req: Request): Promise<RateLimitResult> {
    const key = this.config.keyGenerator(req);
    const now = Date.now();
    const bucket = this.buckets.get(key) ?? { tokens: this.config.maxRequests, lastRefill: now };
    
    // Refill logic I had to get right myself
    const elapsed = now - bucket.lastRefill;
    const refillAmount = Math.floor(elapsed / this.config.windowMs * this.config.maxRequests);
    bucket.tokens = Math.min(this.config.maxRequests, bucket.tokens + refillAmount);
    bucket.lastRefill = now;
    
    if (bucket.tokens < 1) {
      return { allowed: false, retryAfter: this.config.windowMs - elapsed };
    }
    
    bucket.tokens--;
    this.buckets.set(key, bucket);
    return { allowed: true, remaining: bucket.tokens };
  }
}
```

Then I prompted: *"Add Redis-backed storage with connection pooling, graceful degradation to in-memory if Redis fails, and Prometheus metrics for hit/miss/eviction counters."*

The AI produced 200 lines of production-ready infrastructure code in 30 seconds. I reviewed it, fixed one connection leak, and moved on.

## Specific Tools That Earn Their Keep

**GitHub Copilot** — Best for inline completions inside my IDE. I keep it on for repetitive patterns (DTO mappings, test builders, migration files) and off for business logic.

**Cursor** — The Cmd+K "edit in place" feature replaces my old "extract method → rename → fix imports" cycle. Highlight a 50-line function, type "extract the validation logic into a separate class with unit tests," and it does the mechanical work while I grab coffee.

**Claude (via API)** — My go-to for architecture discussions. I paste my PRD and ask: *"What are the failure modes of this design? Give me three alternative approaches with trade-offs."* It catches distributed systems issues I'd miss—clock skew, partial failures, idempotency gaps.

**Aider** — For multi-file refactors. "Rename `userId` to `accountId` across the codebase, update tests, fix the GraphQL schema, and regenerate the TypeScript client." It handles the grep/sed/git dance across 47 files without me typing a single find-and-replace.

## The Numbers That Matter

| Task | Before AI | After AI | Time Saved |
|------|-----------|----------|------------|
| CRUD endpoint with validation, tests, docs | 2.5 hrs | 35 min | 77% |
| Database migration + rollback + seed script | 45 min | 8 min | 82% |
| OpenAPI spec from existing handlers | 60 min | 4 min | 93% |
| Legacy codebase onboarding (50k LOC) | 2 days | 4 hrs | 75% |
| **Critical path algorithm** | 3 hrs | **3 hrs** | **0%** |

That last row is intentional. AI doesn't help me think through the hard problems—concurrency control, cache invalidation strategies, consistency boundaries. It helps me *execute* once I've decided.

## The Honest Trade-off

**My code reviews take longer now.**

AI-generated code passes CI and looks clean, but it introduces subtle coupling. A test helper generated for one endpoint gets copied to five others, creating hidden dependencies. Variable names follow patterns from the training data instead of our domain language. Error messages are generic ("operation failed") instead of actionable ("payment gateway timeout after 30s").

I now spend 40% of review time on *architectural coherence* instead of syntax. That's a net win, but it's a different skill set. Junior developers on my team struggle more because they can't distinguish "this works" from "this fits our system."

## My Rule of Thumb

**If I can't explain the *why* of every line AI wrote, I don't commit it.**

I treat AI output like a junior PR—read every line, question every assumption, rewrite the parts that matter. The speedup comes from not typing the boilerplate, not from skipping the thinking.

---

*What's your AI workflow look like? I'm always stealing good patterns.*
