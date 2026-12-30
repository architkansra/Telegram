# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI Assistants

I've been writing production code for twelve years. Six months ago, I started treating AI coding assistants as pair programmers rather than autocomplete tools. The difference changed how I ship features.

## The Setup That Actually Works

I use Cursor as my primary editor with Claude 3.5 Sonnet as the default model. For architectural decisions, I switch to GPT-4o in a separate chat window. I keep a local Ollama instance running CodeLlama-34B for offline work and sensitive codebases.

My `.cursorrules` file contains project-specific context: coding standards, common patterns, database schema, and the three APIs we integrate with. This context gets injected into every prompt automatically.

## Concrete Workflow Changes

**Before AI:** I'd spend 45 minutes writing a GraphQL resolver with proper error handling, pagination, and type safety.

**Now:** I write a comment describing the resolver's contract, hit Tab, and review the generated code. I fix the inevitable off-by-one error in pagination, add the custom validation we need, and move on. Same resolver: 12 minutes.

**Refactoring a 2,000-line service class:** Previously a two-day task with high regression risk. I pasted the class into Claude with "extract the payment logic into a separate service, keep the same public interface." Got back clean separation with 95% test coverage preserved. Took three hours including manual verification.

**Writing tests:** I highlight a function, press Ctrl+K, type "generate unit tests covering edge cases." The first pass catches about 70% of what I'd write. I add the remaining contract tests and integration scenarios myself.

## Specific Prompts That Save Hours

```
"Add structured logging to this function using our correlation ID pattern. Include request ID, user ID, and timing."
```

```
"Convert this callback-based API to async/await. Preserve the exact error types."
```

```
"Generate a database migration for adding these three columns with proper indexes. Use our naming convention."
```

```
"Write an OpenAPI spec for this REST endpoint based on the implementation."
```

Each of these used to take 20-60 minutes. Now: 2-5 minutes of review.

## Where It Still Fails

AI cannot reliably handle our domain-specific business logic. I asked it to implement our pricing engine — tiered discounts, volume pricing, promotional stacking rules — and it produced plausible-looking code that failed six of our eight integration tests. The rules live in tribal knowledge and scattered Jira tickets, not in the codebase.

I still write the pricing engine myself. AI writes the plumbing around it.

## The Numbers

- **Boilerplate reduction:** ~80% less typing for CRUD, migrations, config, DTOs
- **Code review time:** Down from 45 minutes to 15 minutes per PR (smaller diffs, fewer style nits)
- **Onboarding new devs:** They reach productive velocity in 3 days instead of 2 weeks — they ask the AI "how does auth work here?" instead of reading stale docs
- **Bug rate:** No measurable change. AI introduces different bugs (hallucinated API parameters, wrong nullability) but catches my careless ones (missing null checks, off-by-one errors)

## One Honest Trade-off

I understand the codebase less deeply. When something breaks in production at 2 AM, I sometimes need to re-read AI-generated sections to remember how they work. The mental model I'd build by writing every line myself is thinner.

I mitigate this by rewriting any AI-generated code that touches core business logic or has caused incidents. The rest — controllers, mappers, config, tests — I accept as-is.

## What I'd Tell My Past Self

Start with a single file. Add a `.cursorrules` with your project's actual conventions. Use the AI for the work you'd delegate to a junior dev who knows syntax but not your domain. Keep writing the hard parts yourself.

The productivity gain is real. The understanding cost is manageable if you're deliberate about where you draw the line.
