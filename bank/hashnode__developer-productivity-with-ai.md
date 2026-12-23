# Developer productivity with AI

# How AI Actually Changed My Development Workflow (And Where It Still Falls Short)

I've been writing code professionally for twelve years. The last two have been the first time I've genuinely changed how I work day to day.

Not because of a new framework. Not because of a language shift. Because I started treating AI as a pair programmer who never gets tired, never judges my variable names, and occasionally hallucinates entire APIs.

Here's what that looks like in practice.

## The Setup That Stuck

I use Cursor as my daily driver. Before that, VS Code with Copilot. Before that, ChatGPT in a browser tab I kept alt-tabbing to. Each step reduced friction.

My current configuration:
- **Cursor** with Claude 3.5 Sonnet as the default model
- **Custom instructions** that encode my team's conventions: TypeScript strict mode, functional components, React Query for server state, Zod for validation, no default exports
- **A `.cursorrules` file** that's 80 lines long and grows every sprint

The custom instructions matter more than the model choice. Without them, the AI writes code that *works* but doesn't match the codebase. With them, it writes code that passes code review on the first pass about 70% of the time.

## What I Actually Delegate

### Boilerplate That Follows Patterns

Last week I needed a new admin dashboard section: list view with filtering, detail drawer, create/edit modal, delete confirmation. Three related entities. Standard CRUD.

I described the data model and the UI requirements in a single prompt. Cursor generated:
- Zod schemas for all three entities
- React Query hooks with proper invalidation
- A reusable `DataTable` component with column definitions
- The modal form with field-level validation
- Optimistic updates for mutations

Time: 22 minutes. Would have taken me 3-4 hours. The code wasn't perfect—I had to fix a few TypeScript errors and adjust the date picker formatting—but the structure was solid.

### Exploring Unfamiliar Codebases

I joined a project using NestJS with a custom CQRS implementation. Instead of spending two days reading source, I asked Cursor to:
1. Map the command/query bus architecture
2. Show me how validation pipes integrate
3. Find where audit logging happens

It produced a markdown diagram with file references. I verified the key paths in 30 minutes. Saved me roughly a week of orientation.

### Refactoring With Guardrails

We had 40+ components using a deprecated `useApi` hook. The replacement `useQuery`/`useMutation` pattern required different error handling.

I wrote a codemod specification, had Cursor generate the jscodeshift transform, ran it on a test branch, fixed the three edge cases it missed (custom error types, optimistic update rollbacks, and one component that manually managed loading state), then applied it across the repo.

Total time: 2 hours. Manual migration would have been two days.

## The Workflow That Emerged

**Morning**: I write a spec in markdown. One to three paragraphs describing the feature, the data shapes, the edge cases I'm worried about. I save it as `specs/feature-name.md`.

**Planning**: I ask Cursor to break the spec into tasks, estimate complexity, and flag dependencies. We iterate until the task list looks right. This replaces my old "stare at the ceiling" phase.

**Implementation**: I work through tasks one at a time. For each:
1. Write a failing test (or describe the test I want)
2. Ask Cursor to implement
3. Review the diff line by line
4. Run tests, fix what breaks
5. Commit with a conventional message

**Review**: Before pushing, I ask Cursor to review my own changes against the spec and the team's style guide. It catches things I miss—missing error boundaries, inconsistent naming, forgotten cleanup functions.

## Concrete Numbers From My Last Sprint

| Metric | Before AI | After AI |
|--------|-----------|----------|
| Time to first working prototype (CRUD feature) | 4-6 hours | 45-90 minutes |
| Code review iterations per PR | 2-3 | 1-2 |
| Time spent on boilerplate | ~30% | ~8% |
| Time spent on architecture decisions | ~15% | ~25% |
| Bugs caught in review vs production | 60/40 | 80/20 |

The architecture percentage went *up* because I'm not drowning in implementation details. That's the real gain.

## Where It Still Fails Me

**It cannot design systems.**

I asked it to propose a migration strategy for moving from a monolithic PostgreSQL database to a polyglot persistence layer with event sourcing. It gave me a reasonable-sounding plan with diagrams and code samples.

But it missed:
- The operational complexity of running Kafka in our current infrastructure
- The team's actual capacity for running distributed systems
- The regulatory requirements around data residency that drove the current architecture
- The fact that three other teams depend on direct database access for reporting

It optimized for *technical elegance* without *organizational context*. That's not a model limitation—it's a context limitation. No amount of prompt engineering fixes "you don't know what you don't know."

I still make architectural decisions. I just make them faster because the research phase is compressed.

## The Honest Trade-off

**I've lost some muscle memory.**

Six months ago, I could write a React Query mutation with optimistic updates, rollback logic, and proper TypeScript generics from memory. Now I often tab-complete through Cursor's suggestion and realize I couldn't reconstruct it from scratch without reference.

Is that a problem? For me, no—I've internalized the *patterns* even if the syntax lives in the tool. But a junior developer using this workflow might never build the mental model that lets them debug when the AI is wrong.

If you're early in your career: write the boilerplate by hand at least once. Understand why the pattern works. Then automate it.

## What I'd Tell My Past Self

Start with the `.cursorrules` file. Spend two hours documenting your team's actual conventions—not the ideal ones, the *real* ones. The inconsistent error handling pattern. The weird date format the backend expects. The component naming scheme everyone follows but nobody documented.

That file is the difference between "AI writes code" and "AI writes *your* code."

And keep a `specs/` folder. Writing specs forces clarity. The AI is a mirror—if your thinking is fuzzy, the output is fuzzy. The spec is where you make it sharp.

---

The tools will change. The models will improve. But the loop—specify, generate, review, integrate—is the durable part. That's the skill worth building.
