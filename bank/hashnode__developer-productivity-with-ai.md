# Developer productivity with AI

# How I Cut My Coding Time in Half with AI (And Where It Still Falls Short)

I used to spend three hours writing a GraphQL resolver with proper error handling, pagination, and tests. Last month I did it in forty-five minutes. The difference wasn't skill—it was knowing exactly what to delegate and what to keep.

Here's my actual workflow, the tools I pay for, and the one place AI still burns me.

## My Daily Stack

**Cursor** ($20/month) — My primary editor. The inline edit (Cmd+K) and chat (Cmd+L) stay open side-by-side. I use Claude 3.5 Sonnet for architecture questions, GPT-4o for quick refactors.

**GitHub Copilot** ($10/month) — Still the best autocomplete for boilerplate. I keep it enabled but treat suggestions as drafts.

**Raycast AI** (free tier) — Quick lookups without leaving the keyboard. "What's the TypeScript utility type for making all properties optional?" Done in two seconds.

Total: $30/month. Pays for itself if it saves me one hour.

## The 80/20 Tasks I Delegate

### 1. Scaffolding New Features

```
Prompt: "Create a NestJS module for user notifications with:
- PostgreSQL entity (id, userId, type, payload, readAt, createdAt)
- Service with create, markRead, getUnreadCount methods
- Controller with GET /notifications?unreadOnly=true&page=1&limit=20
- Swagger decorators
- Unit tests for service using Jest"
```

Cursor generates ~200 lines across four files. I spend ten minutes fixing imports, adjusting the pagination default from 20 to 50, adding an index on `userId, readAt`. The alternative: forty minutes of typing.

### 2. Transforming Data Shapes

Backend returns snake_case. Frontend needs camelCase. Old me wrote mappers by hand. Now:

```
Prompt: "Write a TypeScript function that recursively converts all object keys from snake_case to camelCase. Handle arrays, nested objects, null/undefined. No lodash."
```

Returns a fifteen-line utility I've reused across three projects. Added one edge case: it was converting `user_id` to `userId` but also `API_KEY` to `aPIKey`. Fixed with a regex exception for consecutive uppercase.

### 3. Writing Tests I'd Otherwise Skip

I hate writing tests for happy-path CRUD. AI doesn't.

```
Prompt: "Generate Jest tests for this service method. Cover: success case, not found, validation error, database timeout. Use the existing test utilities in __mocks__/prisma.ts"
```

Output needs cleanup—usually mocks are too loose—but it catches the error branches I'd forget. Coverage on my notification module went from 12% to 87% in one afternoon.

### 4. Explaining Legacy Code

Inherited a 2,000-line webpack config with custom plugins. Instead of reading line-by-line:

```
Prompt: "Explain what this webpack config does. Focus on: entry points, code splitting strategy, the custom plugin at line 340, and why there are two separate outputs."
```

Got a structured breakdown in thirty seconds. Verified the plugin actually does what the comment claims (it didn't—dead code from a migration two years ago).

## The Workflow That Actually Works

**Step 1: Write the spec first.** One paragraph describing inputs, outputs, edge cases, performance constraints. Paste it into the chat. This prevents the "vibe coding" trap where AI solves the wrong problem elegantly.

**Step 2: Generate in small chunks.** One file per prompt. If the response exceeds 150 lines, I've asked for too much. Break it down.

**Step 3: Review diffs, don't read generated code.** Cursor shows a diff view. I scan for: wrong imports, missing null checks, hardcoded values that should be config, SQL injection vectors. Accept or revert per hunk.

**Step 4: Run the test suite immediately.** `npm test` before I touch anything. If tests pass, I move on. If they fail, I paste the error back to AI with "fix this."

**Step 5: One manual integration test.** Hit the actual endpoint with Postman or curl. AI hallucinates response shapes sometimes.

## Concrete Numbers From My Last Project

| Task | Before AI | After AI | Time Saved |
|------|-----------|----------|------------|
| REST CRUD endpoint (with validation, tests, docs) | 90 min | 25 min | 65 min |
| Database migration + seed script | 45 min | 12 min | 33 min |
| React form with Zod validation + error handling | 60 min | 18 min | 42 min |
| Dockerfile + docker-compose for local dev | 30 min | 8 min | 22 min |
| **Total for typical feature** | **~3.5 hrs** | **~1.2 hrs** | **~65%** |

These are real timestamps from my Toggl logs. Your mileage varies by codebase familiarity and complexity.

## Where AI Still Fails Me (The Honest Trade-off)

**Architectural decisions with long-term consequences.**

I asked Cursor to "design a caching layer for our product catalog." It gave me a clean Redis wrapper with TTL, cache-aside pattern, and cache invalidation on write. Looked great.

Three months later: cache stampede on Black Friday. The invalidation strategy didn't account for concurrent writes to the same product. We needed a distributed lock or write-through with eventual consistency. AI gave me the textbook answer, not the production answer.

Now I treat AI as a *drafter* for architecture. I'll prompt: "List five caching strategies for a read-heavy product catalog with 10k SKUs, including trade-offs for each." I get a comparison table. I pick. I implement the critical path myself.

**The rule:** AI proposes. I dispose. Any code that touches money, user data, or system stability gets my eyes on every line.

## One Prompt Template I Use Daily

Save this. Use it constantly.

```
Context: [One sentence: what service, what language, key constraints]
Task: [Specific, bounded outcome]
Constraints:
- Use existing patterns from [file/path]
- No external dependencies beyond [approved list]
- Must handle [specific edge case]
- Follow our error handling convention: [link or description]
Output: [Single file / diff / test file only]
```

Example:
```
Context: NestJS order service, TypeScript, PostgreSQL via Prisma
Task: Add idempotency key support to POST /orders
Constraints:
- Use existing patterns from src/common/guards/idempotency.guard.ts
- No external dependencies beyond prisma, @nestjs/common
- Must handle duplicate key within 24hr window returning original response
- Follow our error handling convention: throw
