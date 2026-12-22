# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend three hours on a feature that now takes ninety minutes. The difference isn't typing speed—it's knowing exactly where AI helps and where it creates more work than it saves.

## The Setup That Actually Works

I use Cursor as my daily driver with Claude 3.5 Sonnet for the heavy lifting. For quick questions, I keep a terminal open with `aider` running against my local Ollama instance (Codellama 34B). This costs me zero API calls for the 80% of questions that don't need frontier models.

My `.cursorrules` file is the single highest-leverage file in my workflow. Here's the condensed version:

```markdown
# Project Context
- Stack: Next.js 14, TypeScript, Tailwind, Prisma, PostgreSQL
- Architecture: Feature-based folders, server components by default
- Testing: Vitest + React Testing Library, 80% coverage minimum

# Code Standards
- No `any` types. Use `unknown` and narrow.
- Prefer composition over inheritance.
- Server actions for mutations, SWR for client fetching.
- Error boundaries at every route segment.

# AI Instructions
- Never generate mock data in production code.
- Write tests before implementation when logic is complex.
- Flag security implications in every PR description.
- Stop and ask before adding new dependencies.
```

This file saves me roughly forty minutes per session because the model stops suggesting patterns that don't match my codebase.

## Where AI Earns Its Keep

### 1. Boilerplate That Follows My Patterns

I needed a new feature flag system last month. Instead of writing the Prisma schema, the server action, the client hook, and the admin UI from scratch, I gave Cursor this prompt:

> Create a feature flag system following the patterns in `lib/flags/` and `components/admin/`. Use the existing `FeatureFlag` type from `types/flags.ts`. Server action should validate permissions via `checkAdminAccess()`. Client hook should use SWR with 30-second revalidation.

It produced four files in thirty seconds. I spent ten minutes reviewing and fixing two type errors. Total time: forty minutes versus the three hours it would have taken me to write, test, and integrate manually.

### 2. Refactoring Large Files Safely

I had a 400-line server action handling order processing. It worked but was untestable. I highlighted the file and prompted:

> Extract pure business logic into `lib/orders/processing.ts` with explicit types. Keep the server action as a thin wrapper handling auth, validation, and DB transactions. Write Vitest tests for the extracted functions covering: insufficient inventory, invalid payment method, and idempotency key reuse.

The model extracted eight pure functions with 94% test coverage. I added two edge cases it missed (currency mismatch, partial fulfillment). The refactor took two hours including my review. Doing it manually would have been a full day with higher risk of regressions.

### 3. Debugging Obscure Errors

Last week Prisma threw `P2003: Foreign key constraint failed on field 'userId'` on a relation that looked correct. I pasted the schema, the migration, and the error into Cursor:

> The error happens on `User.settings` relation. Schema shows `userId` on `UserSettings` model with `@relation(fields: [userId], references: [id])`. Migration creates the FK. Why the constraint failure?

It spotted that my migration added the column as nullable, then backfilled data, then added the FK—but the backfill missed three rows where `userId` was null. The fix: `UPDATE "UserSettings" SET "userId" = (SELECT id FROM "User" WHERE email = "UserSettings"."userEmail") WHERE "userId" IS NULL;`

Five minutes versus the hour I'd have spent staring at migration files.

## Where AI Creates More Work

### Generated Tests That Look Right But Test Nothing

I asked for tests for a complex pricing calculator. The model produced forty tests that all passed. On review, thirty-five tested implementation details (function calls, internal state) rather than behavior. When I refactored the internals, those tests broke despite identical outputs.

Now I write the first three tests myself to establish the pattern, then ask the model to extend coverage for specific edge cases I enumerate. This adds fifteen minutes upfront but saves hours of test maintenance.

### TypeScript Types That Satisfy the Compiler But Lie

AI loves generating `type Result = { data: T; error: null } | { data: null; error: Error }` discriminated unions. Looks great. Compiles. But when `error` is actually a `ZodError` with a `flatten()` method, the type says `Error` and I lose autocomplete on the actual shape.

I now paste my actual error types into the context window before asking for typed code. Extra thirty seconds per prompt, eliminates the mismatch.

### Dependency Suggestions That Bloat the Bundle

Three times last quarter, AI suggested `date-fns` for a single `formatDistanceToNow` call, `lodash` for `groupBy`, and `zod` for a schema I could write in five lines with native `Record<string, unknown>` checks. Each added 15-40KB gzipped.

My rule now: **no new dependencies without my explicit approval**. I added this to `.cursorrules` and the suggestions stopped.

## My Actual Workflow

**Morning (thirty minutes):** Review PRs, update `.cursorrules` with new patterns from merged code.

**Feature work (two to four hours):**
1. Write the failing test or type signature first
2. Prompt for implementation with explicit constraints
3. Review, run tests, fix the two to three things the model got wrong
4. Commit with a message the model drafts, I edit

**Afternoon (one hour):** Refactoring, debt paydown, or learning new patterns by asking the model to explain unfamiliar code in the codebase.

**Evening (fifteen minutes):** Update `.cursorrules` with any new conventions discovered today.

## The Honest Trade-off

I ship features faster but I understand the codebase less deeply.

When I write every line, I build a mental model of data flow, edge cases, and failure modes. When AI writes sixty percent, I only deeply understand the parts I reviewed carefully. Twice in the past year, this bit me during production incidents where I couldn't trace a bug through AI-generated code I'd only skimmed.

My mitigation: I now require myself to **rewrite one AI-generated function per feature from scratch without looking at the generated version**. Forces me to internalize the logic. Adds twenty minutes per feature. Worth it.

## What This Looks Like in Numbers

| Metric | Before AI | After AI | Change |
|--------|-----------|----------|--------|
| Feature cycle (avg) | 6
