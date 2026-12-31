# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend four hours writing a feature that now takes ninety minutes. The difference isn't working faster—it's eliminating the blank-page problem and the repetitive boilerplate that eats most of a developer's day.

Here's exactly what changed in my workflow, the tools I actually pay for, and where this approach still falls short.

## The Baseline: What I Was Doing Before

Six months ago, a typical feature—say, a REST endpoint with validation, database migration, tests, and documentation—looked like this:

- 45 minutes designing the data model and API contract
- 60 minutes writing the handler, validation, and error handling
- 30 minutes writing the migration and model
- 45 minutes writing unit and integration tests
- 20 minutes updating OpenAPI specs and README
- 30 minutes fixing linting, formatting, and CI failures

Total: ~3.5 hours for something that felt mechanical.

## What Changed: The Actual Tools

I don't use "AI" as a monolith. I use three specific tools for three specific jobs:

### 1. Cursor (IDE) — $20/month
Replaced VS Code entirely. The `Cmd+K` inline edit and `Cmd+L` chat are where 80% of my gains come from.

**Concrete example:** I need a new endpoint `/api/v1/teams/:id/members` with pagination, role filtering, and proper authorization.

Old way: Write the route, controller, service, DTO, validator, test factory, and pagination logic from memory and docs.

New way: Highlight the existing `teams` controller, hit `Cmd+K`, type: "Add paginated members endpoint with role filter, reuse existing auth middleware, follow the same pattern as `/projects/:id/members`"

Cursor writes the handler, adds the route, creates the DTO with class-validator decorators, and stubs the service method. I review, fix the authorization logic (it missed the org-level check), and move on.

**Time saved:** ~55 minutes per endpoint.

### 2. GitHub Copilot Chat (included with Copilot Business) — $19/user/month
Better for "how do I do X in this codebase?" questions than generation.

**Concrete example:** I need to add a composite index to a Prisma schema but can't remember the syntax for partial indexes with `where` clauses.

Old way: Search Prisma docs, find example, adapt, test migration.

New way: Ask in Copilot Chat: "Prisma composite partial index syntax for Postgres where status = 'active'"

Get the exact syntax, apply, migration passes first try.

**Time saved:** ~15 minutes per schema change.

### 3. Claude 3.5 Sonnet (API via Cursor or web) — ~$50/month in API costs
For architecture decisions, refactoring plans, and code review.

**Concrete example:** I have a 400-line service class handling webhook processing, retry logic, and idempotency. It's becoming untestable.

Old way: Spend two hours reading, planning extraction, writing interfaces, moving code, fixing tests.

New way: Paste the file into Claude with: "This service violates SRP. Propose a refactoring extracting webhook verification, retry policy, and idempotency into separate classes. Keep the public API identical. Show the new class structure and wiring."

Get a solid plan with code. Implement in 45 minutes instead of two hours.

**Time saved:** ~75 minutes per major refactor.

## The New Workflow: Step by Step

### 1. Spec First (10 minutes)
Write a markdown file: `specs/teams-members-endpoint.md`

```markdown
## Endpoint: GET /api/v1/teams/:id/members

### Auth
- Requires valid JWT
- User must be member of team's organization
- Role: admin, owner, or member (view only)

### Query Params
- page (default: 1)
- limit (default: 20, max: 100)
- role (optional: admin | member | owner)

### Response
- 200: { data: Member[], meta: { page, limit, total, totalPages } }
- 403: Not org member
- 404: Team not found
```

### 2. Generate Scaffold (5 minutes)
In Cursor, create `src/modules/teams/controllers/teams-members.controller.ts` and hit `Cmd+K`: "Generate controller for GET /teams/:id/members per spec in specs/teams-members-endpoint.md. Use existing pagination helper, auth guard, and validation pipe."

### 3. Fill Business Logic (15 minutes)
The generated code has TODO comments. I implement the actual query—this is where domain knowledge matters. AI can't know our specific authorization rules or database quirks.

### 4. Generate Tests (10 minutes)
Highlight the controller, `Cmd+K`: "Generate integration tests for this controller. Use existing test factories. Cover: auth failure, org membership check, pagination, role filter, empty result."

### 5. Review and Fix (15 minutes)
Run tests. Fix the inevitable issues:
- AI used wrong factory method name
- Missed a required header in test setup
- Pagination meta shape doesn't match spec

### 6. Documentation (5 minutes)
`Cmd+K` on controller: "Update OpenAPI decorators per spec. Add examples."

**New total: ~60 minutes.** Plus 30 minutes for the migration if schema changes.

## Where This Breaks Down: The Honest Limitation

**AI cannot maintain conceptual integrity across a codebase.**

Three times in the last month, I accepted AI-generated code that:
1. Introduced a circular dependency between modules because it didn't see the full import graph
2. Duplicated a validation rule that already existed in a shared pipe, creating a maintenance burden
3. Used a deprecated pattern (class-validator on DTOs) instead of our new Zod-based approach because the training data was outdated

Each time, I caught it in review—but only because I knew the codebase well. A junior developer would have merged technical debt.

**The trade-off:** You move faster on implementation but must spend *more* attention on architecture review. The "senior developer tax" shifts from writing code to verifying the AI didn't silently rot your design.

## What I Won't Delegate

- **Database migrations** — One wrong `down` script costs hours. I write these by hand.
- **Authentication/authorization logic** — Security boundaries need human intent.
- **Public API contracts** — Breaking changes propagate to mobile apps and partners.
- **Performance-critical paths** — AI doesn't know your query plans or cache invalidation strategy.

## The Numbers After Three Months

| Metric | Before | After |
|--------|
