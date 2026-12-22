# Developer productivity with AI

# How I Cut My Coding Time in Half with AI (And Where It Still Falls Short)

I used to spend three hours writing a GraphQL resolver with proper error handling, pagination, and tests. Last month I did it in 45 minutes. The difference wasn't skill—it was knowing exactly what to delegate and what to keep.

## The Setup That Actually Works

I don't use chat interfaces for coding. I use **Cursor** with **Claude 3.5 Sonnet** as the default model, and I've configured three custom rules that save me hours every week:

```json
// .cursor/rules/typescript.mdc
---
description: TypeScript patterns for this codebase
globs: ["**/*.ts", "**/*.tsx"]
alwaysApply: true
---
- Prefer `type` over `interface` unless extending
- Use `zod` for runtime validation, infer types from schemas
- Never use `any` — use `unknown` and narrow
- Export types from `@/types` barrel file
```

```json
// .cursor/rules/testing.mdc
---
description: Testing standards
globs: ["**/*.test.ts", "**/*.spec.ts"]
alwaysApply: true
---
- Use Vitest, not Jest
- Test behavior, not implementation
- One `describe` per function under test
- Mock at module boundary with `vi.mock`
```

```json
// .cursor/rules/architecture.mdc
---
description: Project structure rules
globs: ["**/*"]
alwaysApply: true
---
- Colocate: component + test + styles + stories in same folder
- Server actions in `app/actions/`, utilities in `lib/`
- No barrel exports except `types/` and `lib/`
```

These rules mean I never have to explain our conventions. The model just follows them.

## My Actual Workflow

### 1. Specification First (5 minutes)

I write a `SPEC.md` before touching code:

```markdown
## Feature: User Export API

### Input
- GET /api/users/export
- Query params: format (csv|json), since (ISO date), role (optional)

### Output
- Streamed response, appropriate Content-Type
- Filename: `users-export-{date}.{format}`

### Edge Cases
- Empty result set → empty file with headers
- Invalid date → 400 with Zod error format
- 10k+ rows → stream, don't buffer
- Unauthorized → 401, forbidden → 403

### Tests Needed
- Happy path CSV and JSON
- Each validation error
- Streaming behavior with large dataset
- Auth middleware integration
```

This takes five minutes. It forces me to think through edge cases *before* the model hallucinates them.

### 2. Scaffold with Context (2 minutes)

In Cursor, I hit `Cmd+K` on the spec file and prompt:

> Create the route handler, service layer, and tests per SPEC.md. Follow all .cursor/rules. Use the existing `prisma` client from `lib/db.ts` and `createExportStream` from `lib/export.ts`.

The model generates:
- `app/api/users/export/route.ts` (15 lines, delegates to service)
- `lib/services/user-export.ts` (60 lines, streaming logic)
- `lib/services/user-export.test.ts` (80 lines, 7 test cases)

### 3. Review and Fix (10 minutes)

I read every line. Typical fixes:
- The model forgot to close the stream on error → add `finally` block
- It used `Date.now()` for filename → replace with `new Date().toISOString().split('T')[0]`
- Test used `vi.fn()` for Prisma → swap to `vi.mock('@/lib/db')` per our rules

### 4. Run Tests and Iterate (3 minutes)

```bash
pnpm test lib/services/user-export.test.ts
# 7 passing, 1 failing → streaming test times out
```

The streaming test failed because the mock didn't simulate backpressure. Fixed in 30 seconds by adding a `ReadableStream` that yields chunks with `setTimeout`.

**Total: 20 minutes vs. 3 hours.**

## Where This Breaks Down

**The model cannot design your data model.**

I asked it to "design a schema for a multi-tenant billing system with usage-based pricing, trials, and proration." It gave me 200 lines of Prisma schema that looked reasonable but had a fatal flaw: it stored prices as `Float` instead of `Decimal`, and the proration logic required reading every invoice line item to calculate—no aggregate column.

I spent two hours fixing that schema. The model doesn't understand your business constraints, your scale, or your migration path. It only knows syntax.

**Honest trade-off:** I move faster on implementation, but I spend *more* time upfront on architecture decisions. The net win is real, but it's not "AI does the work for me." It's "AI types the boilerplate while I make the hard calls."

## Tools I Actually Pay For

| Tool | Cost | Why |
|------|------|-----|
| Cursor Pro | $20/mo | Inline edit, rules, tab completion |
| Claude 3.5 Sonnet API | ~$15/mo | Better reasoning than GPT-4o for code |
| GitHub Copilot | $10/mo | Fallback when Cursor lags (rare) |

Total: ~$45/month. My rate is $150/hr. If this saves me 20 minutes a day, it pays for itself in two days.

## What I Don't Use

- **ChatGPT/Claude web UI** for coding — context switching kills flow
- **Auto-commit agents** — I review every diff
- **PR description generators** — they miss the "why"
- **Codebase-wide refactoring prompts** — too risky without surgical precision

## The Real Productivity Gain

It's not typing speed. It's **cognitive load**.

Before: Hold the entire feature in working memory — types, error cases, test scenarios, streaming logic, auth checks.

After: Offload the mechanical translation to the model. Keep only the decisions that matter: *Is this the right abstraction? Does this handle backpressure? What happens when the DB times out?*

I still make mistakes. The model still hallucinates. But I catch them in the 10-minute review because I'm not exhausted from writing the boilerplate.

---

**Bottom line:** Treat AI like a senior intern who types fast, knows every API, but has zero context on your business. Give it tight specs, enforce conventions via rules, and never skip the review. That's the whole system.
