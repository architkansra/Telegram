# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend 40 hours a week writing code. Now I spend about 22. The other 18 hours go to architecture decisions, code reviews, mentoring, and actually thinking through hard problems instead of typing boilerplate.

Here's exactly what changed.

## The Setup That Actually Works

I don't use AI for everything. That's the mistake most developers make. I use it for three specific things:

**1. Scaffolding and boilerplate**
```bash
# Before: 45 minutes setting up a new Express + TypeScript + Prisma project
# After: 3 minutes with a prompt I've refined over 50 iterations
```

My go-to prompt for new services:
> "Create a production-ready Express + TypeScript + Prisma starter with: structured logging (pino), error handling middleware, request validation (zod), health check endpoint, graceful shutdown, Dockerfile, docker-compose for local dev, and GitHub Actions CI. No auth, no business logic—just the skeleton."

I save this as a snippet in Raycast. One keystroke, paste, done.

**2. Transforming data shapes**
The real time-sink isn't writing logic—it's converting between API responses, database models, DTOs, and frontend types. I feed the AI my Prisma schema and the external API spec, then ask:
> "Generate TypeScript interfaces for the User model, the /users/:id GET response, and the CreateUserDTO. Include zod schemas for runtime validation. Map camelCase to snake_case where needed."

What took 20 minutes of manual typing and inevitable typos now takes 90 seconds plus a quick scan.

**3. Writing tests I'd otherwise skip**
I'm honest: I used to write happy-path tests and call it a day. Now I paste my service function and ask:
> "Generate vitest unit tests covering: happy path, validation errors, not found, database connection failure, and one edge case you think I'll miss."

The "edge case you think I'll miss" phrase is surprisingly effective. It caught a null-pointer bug in a date-formatting utility last month that would've hit production.

## My Actual Workflow

```
Morning (30 min): Review AI-generated PRs from overnight branches
                 Run the test suite, check types, merge or request changes

Deep work (3-4 hrs): Architecture, complex algorithms, domain modeling
                    Zero AI. This is where I earn my salary.

Afternoon (1-2 hrs): Feature implementation using AI for scaffolding,
                     data transformation, test generation
                     I write the business logic. AI writes the glue.

Late afternoon (30 min): Code review, update docs, prep next day's prompts
```

The key insight: **AI handles the *mechanical* work. I handle the *judgment* work.**

## Specific Tools and Numbers

| Task | Before AI | After AI | Tool |
|------|-----------|----------|------|
| New service scaffold | 45 min | 3 min | Custom prompt + Raycast |
| DTO + validation schemas | 20 min | 90 sec | Claude 3.5 Sonnet |
| Unit test suite (15 tests) | 35 min | 4 min | GitHub Copilot Chat |
| Regex / complex types | 15 min trial/error | 30 sec | Phind (code mode) |
| SQL query optimization | 20 min EXPLAIN ANALYZE | 2 min | pgMustard + AI explain |

I pay for **Claude Pro ($20/mo)** and **GitHub Copilot ($10/mo)**. That's $360/year. My hourly rate makes that back in the first week.

## The Honest Trade-off

**My code reviews take longer now.**

When I write everything myself, I know every line. When AI generates 60% of the glue code, I have to *read* it carefully—checking for hallucinated imports, wrong generic constraints, subtle off-by-one errors in pagination logic.

Last sprint, I missed a bug where AI generated `user?.profile?.settings?.theme ?? 'dark'` but the actual type was `theme: 'light' | 'dark' | 'system'`. The fallback worked but hid a real configuration issue. Took 3 hours to trace in staging.

**Mitigation:** I now require AI-generated code to pass stricter linting (`@typescript-eslint/strict: true`) and I added a custom ESLint rule that flags `??` with non-boolean left sides. Still catches me once a month.

## What I Don't Use AI For

- **Architecture decisions** — Service boundaries, data ownership, consistency models
- **Domain modeling** — The core types that represent business concepts
- **Performance-critical paths** — Hot loops, database query plans, memory management
- **Security-sensitive code** — Auth, encryption, input sanitization
- **Anything I can't explain to a junior dev in 2 minutes**

If I can't verify the output, I don't ship it.

## The Prompt Library That Pays Rent

I maintain a private GitHub repo with 47 prompts, each versioned and tested. Three examples:

**`prisma-to-zod.md`** — Converts Prisma schema to zod schemas with proper nullish handling for relations

**`openapi-to-types.md`** — Generates TypeScript + zod from OpenAPI 3.1 spec, handles discriminated unions

**`legacy-refactor.md`** — "Here's a 200-line Express route handler. Extract: validation middleware, service layer, error types. Keep behavior identical. Write characterization tests first."

The last one saved me two weeks on a payment integration rewrite.

## Measuring the Real Gain

It's not lines of code. It's **decision density**.

Before: 40 hours, maybe 10 high-value decisions
After: 22 hours, 15 high-value decisions

The rest was typing. Now it's not.

---

*Want my prompt library? I've open-sourced a sanitized version at `github.com/yourhandle/ai-dev-prompts` — MIT licensed, PRs welcome.*
