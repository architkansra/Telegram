# Developer productivity with AI

# How I Cut My Coding Time in Half Using AI (And Where It Still Falls Short)

I used to spend 40 hours a week writing code. Now I spend about 22. The other 18 hours go to architecture decisions, code review, and fixing the subtle bugs AI introduces.

Here's exactly what changed in my workflow.

## The Setup That Actually Works

**Primary tools:**
- Cursor (IDE) with Claude 3.5 Sonnet as the default model
- GitHub Copilot Chat for inline questions
- Aider for multi-file refactoring across the codebase
- Local Ollama with CodeLlama-34B for offline work

**Monthly cost:** ~$45 (Cursor Pro + API usage). Pays for itself in two billable hours.

## My Actual Workflow

### 1. Spec First, Code Second

I stopped asking AI to "build a feature." Instead, I write a SPEC.md:

```markdown
## Feature: User Export API
- Endpoint: GET /api/v1/users/export
- Auth: Bearer token, requires admin role
- Query params: format (csv|json), since (ISO date), fields (comma-separated)
- Response: Streamed file download, max 100k rows
- Rate limit: 5 requests/hour per IP
- Tests: Happy path, auth failure, rate limit, empty result, malformed date
```

Then I feed this to Cursor with: "Implement this spec. Follow the existing patterns in `src/routes/` and `src/services/`."

Result: 80% complete implementation in one pass. The remaining 20% is fixing assumptions AI made about my error-handling middleware and pagination helpers.

### 2. Test-Driven AI Development

I write the test file first, then ask AI to make it pass.

```bash
# My command
aider --test-cmd="npm test -- --testPathPattern=user-export.test.ts" src/routes/user-export.ts src/services/export-service.ts
```

Aider runs the test, sees failures, edits files, re-runs. Usually 3-4 iterations to green. I review the diff, commit.

**Time savings:** Writing tests + AI implementation takes ~45 minutes vs 3 hours manual.

### 3. Refactoring Without Fear

Last month I renamed a core type `UserProfile` → `UserAccount` across 47 files.

```bash
aider --message "Rename UserProfile to UserAccount everywhere. Update imports, types, tests, and docs. Run typecheck after each file."
```

Took 12 minutes. One test failed because a mock used the old type name. Fixed in 30 seconds.

**Manual estimate:** 4-6 hours with high risk of missing references.

### 4. Debugging With Context

When something breaks, I paste the error + relevant files into Cursor Chat:

```
Error: "Cannot read property 'map' of undefined" at ExportService.line 84
Files: export-service.ts, user-repository.ts, types.ts

What's the root cause and fix?
```

Claude traces the data flow, identifies the null case in `userRepository.findByRole()`, and suggests a guard clause. I verify, apply, add regression test.

## Concrete Numbers From My Last 6 Months

| Metric | Before AI | After AI |
|--------|-----------|----------|
| Feature implementation (avg) | 4.2 hours | 1.8 hours |
| Bug fix (avg) | 1.5 hours | 0.7 hours |
| Code review time (my PRs) | 35 min | 22 min |
| Test coverage | 68% | 84% |
| Context-switching fatigue | High | Low |

Lines of code I *write* dropped ~60%. Lines of code I *read and approve* went up ~200%.

## The Honest Limitation

**AI cannot make architectural trade-offs for you.**

Last quarter I needed to choose between:
- Event-driven async processing (complex, scalable)
- Synchronous job queue (simple, blocks requests)

AI gave me pros/cons lists, implementation sketches for both, and migration paths. It could not tell me which fit *my* team's operational capacity, deployment constraints, and hiring pipeline.

I chose synchronous. Three months later, traffic doubled and we're migrating to async. AI would have suggested async upfront—but it would have been premature complexity for a team of three.

**The rule:** AI implements decisions. You make them.

## What I Don't Use AI For

- Database schema design (too many implicit constraints)
- Security-sensitive auth flows (I write these by hand, then ask AI to review)
- Performance-critical hot paths (AI doesn't know my hardware profile)
- Any code that touches payment processing

## One Practical Tip

Create a `.cursorrules` file in your repo root:

```
- Follow existing code style in this repo exactly
- Prefer composition over inheritance
- Use Result<T, E> types for error handling, never throw
- Write tests in Vitest, mock at module boundary
- Max 200 lines per file, extract sooner
- No any types without // @typescript-eslint justification comment
```

This single file eliminates 90% of "AI wrote it differently than our convention" back-and-forth.

## The Bottom Line

AI didn't make me a better developer. It made me a faster *implementer*. The gap between "I know what to build" and "it's in production" shrank dramatically.

But the judgment calls—what to build, when to refactor, how much technical debt is acceptable—those are still entirely mine.

And honestly? That's the part I want to keep.
