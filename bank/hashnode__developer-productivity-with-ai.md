# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI (And Where It Still Fails Me)

I used to spend three hours writing a REST API endpoint with proper validation, error handling, and tests. Last week I did it in 45 minutes. The difference wasn't skill—it was changing *where* I apply AI in my workflow.

Here's what actually works for me after six months of daily use.

## The Workflow That Stuck

**1. Specification first, code second**

I stopped asking "write me a function that does X." Instead, I write a markdown spec:

```markdown
## POST /api/v1/users/{id}/preferences
- Auth: JWT required, user can only modify own preferences
- Body: { theme: "light|dark|system", notifications: boolean, timezone: string }
- Validation: theme enum, timezone IANA format
- Returns: 200 with updated preferences, 400 on validation error, 401/403 on auth failure
- Tests: happy path, each validation error, auth scenarios
```

Then I feed this to the AI. The output is usable because the constraints are explicit. I estimate this saves me 60% of the boilerplate time.

**2. Use AI for the "second draft," not the first**

I write the core logic myself—the business rules, the tricky algorithm, the architectural decisions. Then I paste my messy working code and ask: "Refactor this for readability, add proper error handling, and write unit tests."

This preserves my intent while offloading the grunt work. When I tried having AI write the first draft, I spent more time debugging subtle logic errors than writing it myself.

**3. Context window management is a skill**

I keep a `CONTEXT.md` in my project root:

```markdown
# Project Context
- Stack: Node 20, Fastify, TypeScript, Prisma, PostgreSQL
- Patterns: Repository pattern for data access, Zod for validation
- Conventions: async/await only, no exceptions for control flow
- Existing modules: ./src/modules/auth, ./src/modules/users
```

Every AI session starts with this file. Without it, the AI invents patterns that don't match my codebase, creating more cleanup work.

## Concrete Time Savings

| Task | Before AI | After AI | Notes |
|------|-----------|----------|-------|
| CRUD endpoint with tests | 2.5 hrs | 40 min | Spec-driven |
| Database migration + types | 45 min | 8 min | Prisma schema → migration |
| Regex/validation logic | 30 min | 5 min | Describe rules, get Zod schema |
| Refactor legacy module | 4 hrs | 2.5 hrs | Still requires manual review |
| Debug obscure TypeScript error | 60 min | 15 min | Paste error + relevant files |

The numbers aren't scientific—they're my stopwatch across ~50 tasks. Your mileage will vary based on codebase familiarity and task complexity.

## The Honest Trade-off

**I've lost some "muscle memory" for boilerplate.**

Six months ago I could write a Fastify route with Zod validation from memory in two minutes. Now I hesitate, waiting for the autocomplete. When the AI is wrong (happens ~15% of the time on complex types), I'm slower to catch it because I'm not holding the pattern in my head.

I mitigate this by doing one "no-AI day" per week. Forces me to stay sharp on the fundamentals.

## Tools I Actually Pay For

- **Cursor** ($20/mo) — inline editing, project-wide context, the `CONTEXT.md` trick works natively
- **GitHub Copilot** ($10/mo) — better for quick completions in VS Code when I don't need full context
- **Claude 3.5 Sonnet** (API, ~$5/mo usage) — best for architectural discussions and complex refactors

I drop Copilot when Cursor's agent mode improves. Currently they serve different modes: Cursor for "build this feature," Copilot for "complete this line."

## What I Don't Use AI For

- **Architecture decisions** — AI optimizes for local coherence, not system-level trade-offs
- **Security-sensitive code** — auth flows, crypto, payment integration. I write these, then ask AI to review
- **Performance-critical paths** — AI doesn't know my latency budget or hardware constraints
- **Code reviews** — AI misses team context, tribal knowledge, and "this looks fine but will bite us in six months"

## Starting Point for Your Next Session

Try this tomorrow:

1. Create `CONTEXT.md` in your project (15 minutes, one-time)
2. Pick a well-scoped task you'd normally spend 2+ hours on
3. Write a spec in markdown (5 minutes)
4. Feed spec + context to AI, ask for implementation + tests
5. Time it. Compare.

Don't overthink the prompt engineering. Specificity beats clever phrasing every time.

---

*What's your current AI workflow? I'm always looking for better patterns—especially around testing strategies and legacy code modernization.*
