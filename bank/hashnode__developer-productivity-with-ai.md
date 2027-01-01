# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI (And Where It Still Falls Short)

I used to spend 40% of my day writing boilerplate, searching Stack Overflow, and rewriting the same validation logic across projects. Now that number sits around 15%. Here's exactly what changed, what didn't, and the specific workflow I use.

## The Setup That Actually Works

I don't use AI for everything. I use it for three specific things:

**1. First-draft generation for known patterns**
When I need a REST endpoint with validation, pagination, and error handling, I give the AI a one-paragraph spec. It returns 80% working code in 30 seconds. I spend 2 minutes fixing the imports and adjusting the error messages to match our team's conventions.

**2. Exploratory refactoring**
I paste a 200-line service class and ask: "What are the three biggest code smells here?" It catches the duplicate null checks, the God method doing four things, and the hardcoded timeout I forgot about. I still make the architectural decisions — it just shows me the map.

**3. Test scaffolding**
Give it a function signature and three example inputs/outputs. It generates the happy path, two edge cases, and a mock setup. I delete the brittle tests, keep the useful ones, and add the integration test it couldn't write.

## My Daily Workflow

```
Morning:  Plan tasks in Linear (15 min)
          → For each task, decide: AI-first or human-first?
          
AI-first tasks:
  1. Write spec in markdown (3-5 bullets)
  2. Prompt with context: "Here's our User model, here's the existing AuthService, generate..."
  3. Review diff, fix imports, run tests
  4. Commit

Human-first tasks:
  - Database schema changes
  - Security-sensitive auth flows
  - Performance-critical hot paths
  - Anything requiring product decisions
```

The key insight: **I never paste code into chat without context.** I include the relevant models, interfaces, and one example of the pattern I want followed. Without that, the AI hallucinates imports that don't exist and patterns we don't use.

## Concrete Time Savings

| Task Type | Before AI | After AI | Notes |
|-----------|-----------|----------|-------|
| CRUD endpoint + tests | 45 min | 12 min | Most time now in review |
| Data migration script | 60 min | 20 min | AI writes SQL, I verify |
| Regex / validation logic | 15 min | 3 min | One-shot usually works |
| Debugging mystery bug | 2-4 hours | 2-4 hours | **No improvement** |
| Architecture decisions | 30 min | 30 min | **No improvement** |

The debugging number is honest: AI hasn't reduced my time staring at logs and adding console.log statements. It occasionally suggests a hypothesis I hadn't considered, but the investigation loop is still mine.

## The Limitation Nobody Talks About

**AI makes you faster at writing code, but slower at reading it.**

When I write the code myself, I hold the mental model. When AI writes it, I have to reconstruct the model by reading. For a 50-line function, that's fine. For a 500-line module generated across three prompts, I spend 20 minutes tracing through to understand the data flow before I can safely modify it.

My rule now: **If I can't explain the generated code to a junior dev in 2 minutes, I rewrite it myself.** This has saved me from three production incidents where AI-generated code had subtle off-by-one errors in pagination and timezone handling that tests missed.

## Tools I Actually Pay For

- **Cursor** ($20/mo) — inline editing, Cmd+K for quick changes, knows my codebase
- **GitHub Copilot** ($10/mo) — autocomplete in VS Code when I'm not in Cursor
- **Claude 3.5 Sonnet** (API, ~$15/mo) — for the big refactoring prompts where I paste entire files

I've tried local models (CodeLlama, DeepSeek Coder). They're impressive for free, but the context window and reasoning quality gap shows up on complex refactors. Worth it if you can't expense the APIs; not worth the friction if you can.

## What I Stopped Doing

- Writing `map`, `filter`, `reduce` chains by hand
- Looking up library APIs (date-fns, zod, lodash) — AI knows them better than I do
- Writing commit messages — `czg` + AI generates conventional commits from my diff
- Creating mock data for tests — one prompt: "generate 10 realistic User objects matching this schema"

## What I Still Do Manually

- Database indexes and query plans
- Redis key design and TTL strategies
- API contract decisions (REST vs GraphQL, field naming, versioning)
- Security reviews — I run `npm audit` and `gosec` myself, then ask AI to explain findings

## The Metric That Matters

I track **time-to-first-working-prototype**. For a new feature branch with 3-5 endpoints, that used to be 4-6 hours. Now it's 90 minutes. The remaining time goes to: making it production-ready, handling the edge cases AI missed, and the code review back-and-forth that no tool eliminates.

---

**Bottom line:** AI is a power tool, not an autopilot. It cuts the tedious 40% but demands more rigor on the remaining 60%. If you treat it like a senior dev who types fast but occasionally lies about edge cases, you'll get the speed without the scars.
