# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend three hours writing a REST API endpoint with validation, error handling, and tests. Last month I built the same thing in 47 minutes. The difference wasn't skill—it was changing where I apply AI in my workflow.

Most developers either avoid AI entirely or throw entire features at ChatGPT and hope for the best. Both approaches waste time. Here's the specific workflow that actually works for me.

## The Setup That Matters

I use Cursor as my daily driver with Claude 3.5 Sonnet as the default model. I pay for the Pro plan ($20/month) because the context window and speed matter when I'm in flow state. For architectural decisions, I switch to GPT-4o in a separate browser tab—it reasons better about system design.

My `.cursorrules` file contains 200 lines of project-specific context: coding standards, database naming conventions, our error-handling patterns, and the exact TypeScript config we use. This single file saves me from explaining the same constraints every session.

## Where AI Actually Saves Time

**Boilerplate elimination** — I never write CRUD operations, DTOs, or migration files from scratch. I describe the schema once, generate the entire layer, then spend 5 minutes fixing the 10% that's wrong. A typical user service with 5 endpoints went from 90 minutes to 12.

**Test scaffolding** — I paste a function, ask for "comprehensive unit tests covering edge cases," and get 80% coverage in seconds. I still write the integration tests myself—AI hallucinates database state too often.

**Refactoring large files** — I fed a 400-line legacy service to Cursor with "split this into single-responsibility classes following our architecture." It produced 6 clean files in one shot. Manual review caught two incorrect dependency injections.

**Documentation I'd otherwise skip** — OpenAPI specs, README updates, changelog entries. AI writes passable first drafts; I edit for accuracy.

## Where AI Still Slows Me Down

**Complex business logic** — Our pricing engine has 47 conditional rules based on customer tier, usage volume, and contract terms. I tried having AI implement a new tier. It missed three cross-tier interactions that would have caused billing errors. I rewrote it myself in 20 minutes.

**Debugging production issues** — AI can't see your logs, your database state, or your network topology. When the payment webhook started failing intermittently, Cursor suggested five unrelated fixes. The actual issue: a 30-second timeout on the provider's sandbox environment.

**Architecture decisions** — AI optimizes for local correctness, not system coherence. It once suggested adding Redis caching to a service that already had in-memory caching at the load balancer level. Would have created cache invalidation nightmares.

## My Daily Workflow

1. **Morning planning** (5 min): I write the task in plain English in a scratchpad, break it into 3-5 atomic steps, estimate each.

2. **Implementation loop**: For each step, I either:
   - Write it myself if it's core logic (< 50 lines)
   - Prompt Cursor with the exact interface and constraints if it's boilerplate
   - Switch to browser GPT-4o if I'm designing a new module boundary

3. **Review pass** (10 min): I read every AI-generated line. I run tests. I check the diff for unintended side effects.

4. **Commit with context**: My commit messages include "AI-assisted: generated DTOs, manually validated" so future me knows what to audit.

## The Honest Trade-off

I ship faster, but I understand less of the generated code. When something breaks at 2 AM, I spend extra time tracing through code I didn't write line-by-line. I mitigate this by forcing myself to rewrite any AI-generated function that exceeds 30 lines or touches money/data integrity.

The net gain is real—about 40% faster feature delivery on average—but it requires discipline to not become a passenger in your own codebase.

## Tools Worth Paying For

- **Cursor Pro** ($20/mo) — inline editing, composer mode, project-wide context
- **GitHub Copilot** ($10/mo) — better autocomplete for routine patterns, works in any IDE
- **Raycast AI** ($8/mo) — quick questions without leaving keyboard, replaces Stack Overflow tabs

Total: $38/month. My employer covers it. If they didn't, I'd keep Cursor and drop the others.

## Start Small

Don't overhaul your workflow tomorrow. Pick one repetitive task this week—writing DTOs, generating test mocks, updating API docs—and let AI handle just that. Measure the time. Verify the output. Decide if it's worth continuing.

The goal isn't to write less code. It's to spend your cognitive budget on the 20% of decisions that determine whether the system works six months from now.
