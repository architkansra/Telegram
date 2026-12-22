# Developer productivity with AI

# How I Cut My Coding Time in Half with AI (And Where It Still Falls Short)

I used to spend 40% of my day on boilerplate, repetitive refactors, and looking up syntax I'd written a hundred times. Now that's down to maybe 15%. Here's the actual workflow that got me there, the tools I pay for, and the places where AI still wastes my time.

## The Baseline: What I Was Doing Before

Six months ago, a typical feature ticket looked like this:

- 30 minutes reading existing code to understand patterns
- 45 minutes writing the skeleton: interfaces, types, test stubs, error handling
- 60 minutes on the actual logic
- 30 minutes fixing lint errors, adding missing imports, formatting
- 20 minutes writing tests that mostly verify the happy path

Total: ~3 hours for a medium-complexity feature. The logic was maybe 30% of that.

## What Changed: My Current AI Loop

### 1. Context Priming (2 minutes)

I keep a `CONTEXT.md` in every repo root. It contains:

```markdown
# Project Context for AI

## Stack
- Next.js 14 (App Router), TypeScript strict mode
- PostgreSQL via Prisma, Redis for caching
- Tailwind CSS, shadcn/ui components
- Jest + React Testing Library, Playwright for e2e

## Conventions
- Server components by default, 'use client' only when needed
- Zod schemas for all external boundaries
- Error boundaries per route segment
- No barrel exports — explicit imports only
- Tests co-located with source: `*.test.ts` next to `*.ts`

## Patterns to Follow
- See `lib/api/handlers.ts` for request validation pattern
- See `components/forms/` for controlled input patterns
- See `hooks/use-mutation.ts` for server action wrappers
```

I paste this into the chat at the start of every session. It costs 2 minutes and saves 20 minutes of "no, not like that" corrections.

### 2. Skeleton Generation (5 minutes)

Prompt template I use:

> Create the TypeScript interfaces, Zod validation schema, Prisma model additions, and empty function signatures for: [feature description]. Follow the patterns in `lib/api/handlers.ts` and `components/forms/`. Return only the file paths and code blocks.

I get back 4-6 files with correct imports, naming, and structure. I review, adjust maybe 10% of it, and save. What used to take 45 minutes now takes 5.

### 3. Logic Implementation (25 minutes)

This is where I actually think. I write the core algorithm, the business rules, the edge cases AI misses. I use Copilot inline for:

- Completing repetitive conditionals
- Suggesting variable names that match my codebase
- Writing the boring middleware glue

But I **don't** ask it to "implement the payment flow." That produces subtle bugs I spend hours debugging. I implement the payment flow. AI writes the retry wrapper around it.

### 4. Test Generation (8 minutes)

Prompt:

> Write Jest tests for `lib/payments/process.ts`. Cover: happy path, insufficient funds, network timeout, idempotency key reuse, invalid currency. Use the test utilities in `test/utils.ts`. Follow the pattern in `lib/api/handlers.test.ts`.

Output needs ~30% edits — usually missing edge cases or wrong mock shapes. But it's faster than writing from scratch.

### 5. Review & Polish (10 minutes)

- Run lint, typecheck, tests
- Fix the 3-4 things AI got wrong (usually import paths or null handling)
- Commit

Total: ~50 minutes vs 3 hours. The logic portion stayed the same; everything around it compressed.

## Tools I Actually Pay For

| Tool | Cost | What I Use It For |
|------|------|-------------------|
| GitHub Copilot (Business) | $19/mo | Inline completions, chat in IDE |
| Cursor Pro | $20/mo | Multi-file edits, codebase indexing, `@codebase` references |
| Claude Pro | $20/mo | Large context refactors, architecture discussions |

Total: $59/month. My rate is $150/hr. If this saves me 2 hours a week, it pays for itself in one day.

## The Honest Limitation

**AI cannot maintain conceptual integrity across a codebase over time.**

I learned this the hard way on a 6-month project. I let AI generate several features independently. Each looked fine in isolation. Together they created:

- Three different error-handling patterns
- Two incompatible validation approaches
- Duplicate utility functions with subtle behavioral differences
- Inconsistent naming across modules

The code worked. But onboarding a new dev took twice as long because there was no "one way" to do things. I spent a sprint consolidating — work AI *could* have done if I'd given it the right constraints upfront, but didn't because I was moving fast.

Now I enforce: **one canonical pattern per concern, documented in CONTEXT.md, enforced by lint rules.** AI follows the pattern. It doesn't invent new ones.

## What I Don't Use AI For

- Architecture decisions (service boundaries, data models, trade-off analysis)
- Security-sensitive code (auth, crypto, payment integrations)
- Performance-critical paths (I profile, then optimize manually)
- Code reviews — I read every line. AI misses logic bugs that pass tests.

## The Metric That Matters

Not "lines of code per hour." That's a vanity metric.

My metric: **time from ticket pickup to production deploy.**

Before: 3-4 hours for a typical feature.
After: 1-1.5 hours.

The 2+ hours saved go to: deeper testing, documentation, mentoring juniors, and the architectural work AI can't do.

---

*If you try this workflow, start with the CONTEXT.md file. That single artifact determines whether AI amplifies your expertise or amplifies your confusion.*
