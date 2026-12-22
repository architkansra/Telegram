# Developer productivity with AI

# How I Cut My Coding Time in Half with AI (And Where It Still Fails Me)

I used to spend three hours writing a GraphQL resolver with proper error handling, pagination, and tests. Last week I did it in forty-five minutes. The difference wasn't skill—it was knowing exactly what to delegate and what to keep.

## The Workflow That Actually Works

**Step 1: Spec first, code second.** I write a markdown file describing the interface, edge cases, and acceptance criteria before opening my IDE. Five minutes of upfront clarity saves an hour of back-and-forth with the model.

**Step 2: One file at a time.** I never ask for "a REST API." I ask for "a FastAPI endpoint at `/api/v1/users/{id}` that returns 404 if not found, 403 if unauthorized, and includes the `X-Request-ID` header." Specificity compounds.

**Step 3: Review like a senior engineer.** The model writes code. I read every line. I catch hallucinated imports, off-by-one errors in pagination, and security issues like missing input validation. This step is non-negotiable.

**Step 4: Test the happy path, then the sad paths.** I run the generated tests, then manually trigger the error cases the model missed—empty payloads, malformed UUIDs, database timeouts.

## Tools I Actually Pay For

- **Cursor** ($20/mo) — inline edits, cmd+K for quick refactors, @codebase for context
- **GitHub Copilot** ($10/mo) — autocomplete that learns my patterns
- **Claude 3.5 Sonnet** (API, ~$15/mo) — for architecture discussions and complex refactors

I've tried the free tiers. They're fine for boilerplate. They fall apart on context windows and reasoning depth.

## Concrete Time Savings

| Task | Before AI | After AI | Notes |
|------|-----------|----------|-------|
| CRUD endpoint + tests | 90 min | 25 min | Spec → code → review cycle |
| Database migration + rollback | 45 min | 12 min | Alembic boilerplate is pure token waste |
| Regex for messy log parsing | 30 min | 3 min | Paste sample logs, get pattern |
| Legacy code explanation | 60 min | 10 min | Feed 500 lines, get annotated summary |
| Documentation (OpenAPI/JSdoc) | 40 min | 5 min | Generate from code, fix by hand |

## The Limitation Nobody Talks About

**AI cannot make architectural decisions for you.**

I learned this the hard way on a payment integration. The model gave me three implementations: webhook-based, polling-based, and server-sent events. All compiled. All passed tests. Only one matched our idempotency requirements and infra constraints—and I only knew that because I'd been burned by duplicate charges two years ago.

The model doesn't know your:
- Compliance requirements
- Team's debugging capabilities
- On-call rotation pain points
- Technical debt budget

It optimizes for "code that works." You optimize for "code that survives."

## My Rules of Engagement

1. **Never commit code I haven't read.** Not even the tests.
2. **No business logic in prompts.** Data structures and interfaces only. Rules live in my head.
3. **One conversation per task.** Context pollution is real. Start fresh for each PR.
4. **Commit the spec.** The markdown file goes in the repo. Future me (or my replacement) needs to know *why*, not just *what*.

## What I Stopped Doing

- Writing boilerplate (DTOs, configs, migrations)
- Googling syntax for languages I use monthly
- Manually formatting JSON for test fixtures
- Explaining my own code to reviewers—I generate the first-pass PR description

## What I Do More Of

- Designing interfaces before implementation
- Writing integration tests that catch real bugs
- Pairing with juniors on *why* we chose this pattern
- Paying down the technical debt AI helped me create faster

---

The multiplier isn't magic. It's discipline. The model is a power tool—dangerous in untrained hands, transformative in practiced ones. I still write the hard parts. I just don't write the boring parts anymore.
