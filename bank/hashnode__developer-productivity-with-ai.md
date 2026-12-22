# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend six hours on a feature that now takes me two and a half. The difference isn't typing speed—it's knowing exactly which parts to delegate to AI and which parts require my judgment.

## The Workflow That Actually Works

**Morning: Spec first, code second**

I write a detailed spec in a markdown file before opening my editor. Not user stories—actual technical specifications: function signatures, data structures, error cases, edge conditions. This takes 20-30 minutes but saves hours of back-and-forth with the AI.

Example spec structure I use:

```markdown
## Feature: Batch Invoice Export

### Inputs
- `invoiceIds: string[]` (max 500)
- `format: 'pdf' | 'csv' | 'xlsx'`
- `dateRange?: { from: Date; to: Date }`

### Outputs
- Returns `{ downloadUrl: string; expiresAt: Date }`
- Throws `ValidationError` if >500 IDs
- Throws `NotFoundError` if any ID missing

### Side Effects
- Creates job in `export_jobs` table
- Triggers async worker via Redis queue
- Sends webhook on completion
```

**Mid-morning: Scaffold with context**

I feed the spec to Cursor (my current daily driver) with the repository context. Key prompt pattern:

> "Implement this spec. Use the existing `InvoiceService` class in `src/services/invoice.ts`. Follow the error handling pattern in `src/errors/`. Return only the new/modified files."

The "return only new/modified files" constraint prevents the AI from rewriting unrelated code—a mistake I made constantly early on.

**Afternoon: Review like a senior engineer**

I don't accept diffs blindly. My review checklist:

1. **Does it match the spec exactly?** (Not "close enough")
2. **Are error messages actionable?** Generic "something went wrong" gets rejected
3. **Is the SQL parameterized?** I've caught injection vulnerabilities this way
4. **Are there integration tests for the happy path + 2 error cases?**
5. **Does it pass `npm run lint && npm run typecheck` without new ignores?**

If the AI misses any of these, I fix it myself rather than prompting again. Second-round prompts usually produce worse code.

## Tools That Earn Their Keep

| Tool | Monthly Cost | What I Use It For |
|------|-------------|-------------------|
| Cursor Pro | $20 | Primary IDE, inline edits, chat with codebase context |
| GitHub Copilot | $10 | VS Code fallback, quick completions |
| Claude 3.5 Sonnet (API) | ~$15 | Complex refactoring, architecture decisions |
| Warp AI | Free tier | Terminal commands, git workflow help |

Total: ~$45/month. My employer covers it, but I'd pay personally—the time savings on a single feature pays for a year.

## Specific Patterns That Save Hours

**Database migrations**

Instead of writing migrations manually, I give the AI:
- Current schema (from `pg_dump --schema-only`)
- Desired end state
- Constraint: "Generate reversible migration. No data loss. Include rollback."

It produces correct `up`/`down` pairs 90% of the time. The 10% failure mode: complex data migrations requiring business logic. I write those by hand.

**API client generation**

OpenAPI spec → TypeScript client with `openapi-typescript-codegen`. I maintain the spec by hand (it's the contract), but the 2,000 lines of generated types and fetch wrappers? Never touch them.

**Test data factories**

```typescript
// Before: 50 lines of factory functions per entity
// After: One prompt
"Generate a test factory for the User entity using @faker-js/faker. 
 Include traits: 'withSubscription', 'admin', 'trialExpired'. 
 Follow the pattern in test/factories/organization.ts"
```

Produces consistent, maintainable factories in seconds.

## The Honest Trade-off

**I've lost some muscle memory for boilerplate.**

Six months ago I could write a React query hook with optimistic updates, rollback, and cache invalidation from memory. Now I tab-complete through it. When the AI hallucinates a subtle bug in that pattern (it happens), I catch it slower than I used to.

Mitigation: Once per month, I spend a Saturday building something small without AI—just me, the docs, and the compiler. Keeps the fundamentals sharp.

## Metrics That Matter to Me

- **PR cycle time**: 4.2 hours → 1.8 hours (median)
- **Bugs per 1k lines**: 2.1 → 1.4 (mostly caught in review)
- **Time to first commit on new repo**: 3 hours → 45 minutes
- **Cognitive load (subjective)**: "Exhausted" → "Manageable"

The last one is why I stick with it. I finish features with energy left for architecture decisions—the work that actually compounds.

## Start Small This Week

Pick one repetitive task: writing DTOs, generating migration boilerplate, creating test fixtures. Write a spec. Prompt once. Review ruthlessly. Measure the time.

If it saves 30 minutes, do it again tomorrow. If not, delete the prompt and move on. The goal isn't "AI all the things"—it's reclaiming the hours for problems worth solving.
