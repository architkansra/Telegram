# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend 40 hours a week writing code. Now I spend about 22. The other 18 hours go to architecture decisions, code reviews, and the kind of deep thinking that actually moves projects forward.

Here's the workflow that got me there.

## The Setup That Actually Works

**IDE**: VS Code with GitHub Copilot (not Copilot Chat — the inline completions)  
**Terminal**: Warp with AI command suggestions enabled  
**Context**: A `CLAUDE.md` file in every project root that explains the stack, conventions, and gotchas

The `CLAUDE.md` is the force multiplier. Mine looks like this:

```markdown
# Project Context

## Stack
- Next.js 14 (App Router), TypeScript strict mode
- PostgreSQL via Prisma, Redis for caching
- Tailwind CSS, shadcn/ui components

## Conventions
- Server components by default, 'use client' only when needed
- API routes under /app/api, never /pages/api
- Database migrations: `pnpm prisma migrate dev --name descriptive_name`
- Error handling: try/catch with typed errors, never throw raw strings

## Gotchas
- Middleware runs on Edge runtime — no Prisma client there
- Image optimization requires next.config.js remotePatterns config
- Auth uses NextAuth v5 beta — session type extends DefaultSession
```

When I open a new chat or Copilot session, I paste this. The AI stops guessing and starts producing code that passes CI on the first try.

## My Daily Loop

### 1. Spec First, Code Second

I write a `SPEC.md` before touching implementation:

```markdown
# Feature: Bulk Invoice Export

## Input
- Array of invoice IDs (max 500)
- Date range filter (optional)
- Format: CSV or XLSX

## Output
- Streamed file download, named `invoices-YYYY-MM-DD.csv`
- Progress updates via Server-Sent Events every 50 records

## Edge Cases
- Empty result set → return 404 with { error: "no_matching_invoices" }
- Timeout at 30s → return partial file with header row + processed rows
- Memory: stream directly to response, never load all in memory
```

This takes 10 minutes. It saves hours of back-and-forth.

### 2. Scaffold With Context

```bash
# In Warp terminal
> create Next.js API route for bulk invoice export with streaming CSV
```

Warp suggests the file structure. I accept, then open the file and hit `Tab` through Copilot completions. The first pass handles:
- Route handler with proper types
- Prisma query with cursor-based pagination
- CSV stringifier streaming to `ReadableStream`
- SSE progress endpoint

### 3. The "Review Like a Senior" Pass

This is where most people fail. They accept the AI output and ship. I spend 5 minutes doing what a senior reviewer would catch:

- **Type safety**: Copilot often uses `any` for stream chunks. I fix to `Uint8Array | string`
- **Resource cleanup**: Added `finally` block to release Prisma connection
- **Header injection**: Verified `Content-Disposition` uses `encodeURIComponent` for filenames
- **Rate limiting**: Added Redis-backed check before starting export

### 4. Test the Happy Path + Two Failure Modes

```bash
pnpm test -- --testNamePattern="bulk export"
```

I write exactly three tests:
1. Happy path with 100 invoices → verify CSV structure and SSE events
2. Empty result → verify 404 response shape
3. Timeout simulation → verify partial file with header

No snapshot tests. No 90% coverage theater. Three tests that catch regressions.

## Where AI Still Falls Short

**It cannot design your data model.**

I learned this the hard way on a billing system. Asked Copilot to "design the subscription schema." It gave me a normalized relational model with `plans`, `subscriptions`, `invoices`, `payments` — textbook correct. But it missed that we needed:
- Proration calculations on plan changes mid-cycle
- Usage-based billing with tiered pricing
- Grace period handling for failed payments
- Audit trail for compliance

The AI produced *valid* code for the schema it imagined. But the schema was wrong for the business. I spent three weeks refactoring because I trusted the design output.

Now I treat AI as a **implementation accelerator**, never a **design partner**. I draw the ERD, write the migration, then ask AI to generate the Prisma client wrappers and repository methods.

## The Numbers

| Metric | Before AI | After AI |
|--------|-----------|----------|
| Boilerplate API route | 45 min | 8 min |
| React form with validation | 60 min | 15 min |
| Database migration + types | 20 min | 5 min |
| Code review feedback cycles | 3-4 | 1-2 |
| Bugs shipped to staging | ~2/week | ~1/2 weeks |

The bug reduction isn't from AI writing better code. It's from me having bandwidth to think through edge cases instead of racing to finish syntax.

## One Trade-off You Should Know

**You lose the "muscle memory" of framework internals.**

Six months ago, I could write a Next.js middleware from memory. Now I tab-complete through it. When something breaks in a way the AI hasn't seen — like a streaming response hanging on Vercel's Edge runtime — I'm slower to debug because I never built the mental model.

Mitigation: Once per sprint, I build something small *without* AI. A CLI tool, a custom hook, a webpack loader. Keeps the intuition sharp.

## Start Small

Don't overhaul your workflow. Pick one repetitive task this week — maybe writing Prisma schema from a spec, or generating Tailwind component variants. Use AI for that one thing. Measure the time. Compare to your baseline.

The goal isn't to write more code. It's to spend your cognitive budget on the decisions that compound: architecture, data flow, user experience. Let the autocomplete handle the semicolons.
