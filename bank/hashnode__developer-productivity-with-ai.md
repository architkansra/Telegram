# Developer productivity with AI

# How I Cut My Coding Time in Half with AI (And Where It Still Fails Me)

I used to spend three hours on a Saturday refactoring a legacy authentication module. Last month, I did the same task in forty-five minutes. The difference wasn't skill—it was knowing exactly where to let AI drive and where to keep my hands on the wheel.

Here's the system I've built after six months of trial and error.

## The 80/20 Rule for AI-Assisted Development

AI excels at two things: boilerplate elimination and pattern recognition. It fails at architectural decisions and business logic that requires domain context.

**My split:** I let AI write 80% of the code that doesn't require deep product knowledge—tests, migrations, API clients, configuration files, type definitions. I write the 20% that encodes business rules, security boundaries, and data flow decisions.

Concrete example: building a Stripe webhook handler. AI generates the signature verification, event parsing, and database update scaffolding in seconds. I write the idempotency key logic, the retry policy, and the reconciliation job because those involve money-moving decisions I won't delegate.

## My Daily Workflow

### 1. Spec First, Code Second

I never prompt "write me a function that does X." I write a spec comment first:

```typescript
// SPEC: Process refund for order_id
// - Verify order exists and belongs to user_id
// - Check refund eligibility: delivered > 30 days ago = no refund
// - Calculate refund_amount = subtotal - shipping (non-refundable)
// - Create refund record with status=pending
// - Emit RefundRequested event for async Stripe processing
// - Return { refund_id, estimated_processing_days: 5-10 }
```

Then I feed this to the AI. The spec becomes my contract. If the generated code drifts, the spec catches it during review.

### 2. Context Window Management

I keep a `CONTEXT.md` in every project root:

```markdown
# Project Context for AI

## Stack
- Next.js 14 (App Router), TypeScript strict mode
- PostgreSQL via Prisma, Redis for caching
- Stripe for payments, Resend for email

## Conventions
- Server components by default, 'use client' only when needed
- Zod schemas for all external boundaries
- Error handling: never throw, return Result<T, E>
- Testing: Vitest + React Testing Library, 80% coverage minimum

## Domain Rules
- All monetary values stored as integer cents
- User timezone stored in profile, default UTC
- Soft deletes only: deleted_at timestamp, unique partial indexes
```

When I start a new chat, I paste this first. Saves me from correcting "use client" on server components or floating-point money bugs.

### 3. The Three-Pass Review

**Pass 1: Compile and type-check.** Run `tsc --noEmit` and `eslint .` on generated code. Fix or reject anything that fails.

**Pass 2: Logic verification.** Trace the happy path and two error paths manually. Does the idempotency key actually prevent double-charges? Does the retry policy respect the 24-hour Stripe limit?

**Pass 3: Integration test.** Run the actual test suite. If AI wrote the tests too, I rewrite at least one assertion per test file to verify the test isn't just mirroring the implementation bug.

## Tools That Actually Work

| Tool | Use Case | Cost |
|------|----------|------|
| **Cursor** (Claude 3.5 Sonnet) | Inline editing, multi-file refactors | $20/mo |
| **GitHub Copilot Chat** | Quick questions, regex, SQL queries | $10/mo |
| **Aider** | CLI-driven multi-file changes, git integration | Free (BYOK) |
| **Sourcegraph Cody** | Large codebase navigation, cross-repo search | Free tier |

I use Cursor as my daily driver. Aider for "rename this column across 47 files." Copilot for "what's the Postgres syntax for partial unique index again?"

## Concrete Time Savings

Task | Before AI | With AI | Notes
--- | --- | --- | ---
REST API endpoint (CRUD + validation + tests) | 45 min | 12 min | Spec → routes → controller → service → tests
Database migration + rollback | 20 min | 4 min | Prisma schema → migration → seed update
React form with Zod + React Hook Form | 35 min | 8 min | Including accessibility attributes
Legacy code explanation (500 LOC) | 60 min | 15 min | "Explain this module's data flow and side effects"
Code review (PR < 300 lines) | 25 min | 10 min | AI summarizes changes, I verify logic

These are my actual measured times across ~200 tasks. Your mileage will vary.

## Where It Still Fails Me

**Architectural drift.** AI optimizes for local correctness, not system coherence. Three times last quarter, AI-generated services introduced duplicate validation logic because each service "looked right" in isolation. I now run a weekly `grep -r "validateEmail" --include="*.ts"` to catch this.

**Security blind spots.** AI doesn't know your threat model. It generated a file upload handler that validated MIME type but not file signature. A malicious `.svg` with embedded script would have passed. I now have a checklist: "Did I verify file magic numbers? Did I strip EXIF? Did I serve from a separate domain?"

**Performance regression.** AI wrote a Prisma query that loaded 10,000 records into memory to filter in JavaScript. The SQL `WHERE` clause was three lines. I caught it in review, but only because I knew the table size.

**The honest trade-off:** I spend 30% more time on code review than before. But I spend 60% less time writing. Net win, but the review burden shifts toward architectural thinking—which is exactly where senior engineers should spend time.

## Getting Started This Week

1. **Create your `CONTEXT.md`** — 30 minutes, saves hours of correction
2. **Pick one repetitive task** — API endpoints, migrations, test boilerplate
3. **Write a spec template** — Standardize your prompt structure
4. **Measure** — Time yourself on the same task with and without AI
5. **Build a review checklist** — Start with: types pass, logic traced, security reviewed, performance considered

The goal isn't to write more code faster. It's to eliminate the code that doesn't require your judgment, so you can apply that judgment where it matters.

---

*What's the first task you'd hand off? I'd love to hear what your `CONTEXT.md` looks like.*
