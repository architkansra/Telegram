# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend six hours on a feature that now takes me two and a half. The difference isn't typing speed—it's knowing exactly where AI saves time and where it creates more work than it solves.

## The Setup That Actually Works

I run two editor windows side by side: VS Code with GitHub Copilot on the left, Cursor on the right. Copilot handles boilerplate and test scaffolding. Cursor handles refactoring and architecture questions. I pay for both because the $30/month total saves me roughly 40 hours.

My actual workflow for a new feature:

1. **Write the failing test first** — AI generates the test file structure, I write the assertions. This forces me to define the interface before implementation exists.

2. **Prompt for implementation with constraints** — "Write a TypeScript function that validates email formats per RFC 5322, returns a Result type, zero dependencies, under 50 lines." The constraints matter more than the request.

3. **Review every line** — I've caught off-by-one errors, wrong regex patterns, and missing edge cases that would've passed CI but failed in production.

4. **Refactor in Cursor** — "Extract the validation logic into a composable validator chain pattern." This is where Cursor beats Copilot—it understands the broader codebase context.

## Where the Time Actually Goes

| Task | Before AI | With AI | Notes |
|------|-----------|---------|-------|
| Boilerplate (types, interfaces, configs) | 45 min | 3 min | 93% reduction |
| Unit tests (happy path + 3 edge cases) | 60 min | 18 min | Still need to think through cases |
| Complex business logic | 120 min | 85 min | Only 29% reduction |
| Code review prep (docs, changelog) | 30 min | 8 min | AI writes decent first drafts |
| Debugging AI-generated bugs | 0 min | 25 min | **New cost center** |

The debugging row is the honest trade-off. AI writes plausible-looking bugs that pass linting and tests but fail under specific conditions. I now budget 20-30 minutes per feature for "AI archaeology"—tracing why the generated code behaves differently than intended.

## Prompts That Consistently Work

**For new modules:**
> "Create a TypeScript module for [domain concept]. Export a single class with these public methods: [list]. Use Result<T, E> for error handling. No external dependencies. Include JSDoc for public API. Write 5 unit tests covering happy path, empty input, invalid input, boundary conditions, and one domain-specific edge case."

**For refactoring:**
> "This function has grown to 180 lines. Extract pure functions for each logical step. Keep the public API identical. Preserve all existing behavior. Show me the diff."

**For legacy code:**
> "Explain what this 200-line function does in 3 sentences. Then list 3 specific risks if we modify it. Don't rewrite yet."

## The Limitation Nobody Talks About

AI makes me faster at *writing* code but slower at *understanding* code I didn't write. When I generate a solution, I skip the mental model building that happens during manual implementation. Two months later, I stare at my own code wondering why I chose that approach.

My fix: I force myself to rewrite one AI-generated function per feature from memory without looking at the original. If I can't, I didn't understand it well enough to own it.

## What I Stopped Doing

- Asking AI to "fix this bug" without a failing test first
- Accepting generated code without reading the imports it added
- Using AI for architectural decisions (database schema, service boundaries, caching strategy)
- Letting AI write migration scripts—those require human intent

## The Metric That Matters

I track **time from "feature spec written" to "PR merged."** My six-month average dropped from 4.2 hours to 2.6 hours. But the *variance* increased—some features take 45 minutes, others take 5 hours when AI leads me down a wrong abstraction path.

The 40% average improvement is real. The consistency isn't there yet. That's the trade-off I accept.
