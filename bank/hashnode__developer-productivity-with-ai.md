# Developer productivity with AI

# How I Cut My Coding Time in Half With AI (And Where It Still Fails Me)

I've been writing production code for twelve years. Six months ago, I started treating AI as a pair programmer instead of a search engine. The difference changed how I ship features.

## The Setup That Actually Works

I use Cursor as my daily driver with Claude 3.5 Sonnet as the default model. For architectural decisions, I switch to GPT-4o in a separate chat window. I keep a local Ollama instance running CodeLlama-34B for offline work on proprietary codebases.

My context window strategy: I feed the AI one file at a time, plus the test file, plus any directly imported modules. Nothing more. Dumping an entire codebase creates hallucinations.

## Concrete Workflow Changes

**Before AI:** Write failing test → implement → debug → refactor → write docs → 45 minutes average for a CRUD endpoint.

**Now:** Write failing test → prompt "implement this endpoint following the existing pattern in user_controller.py, use the repository pattern, return 404 if not found" → review diff → run test → 12 minutes average.

The 73% reduction comes from eliminating boilerplate and framework-specific syntax lookups. I still write the test first. That hasn't changed.

## Specific Prompts That Save Hours

```
"Add pagination to this endpoint. Use cursor-based pagination with a default limit of 50. Follow the existing pattern in list_users. Include integration tests."
```

```
"Refactor this service to use dependency injection. Extract the payment gateway interface. Keep the existing public API unchanged. Show me the diff."
```

```
"Generate a migration that adds a nullable created_at column to the orders table with a default of NOW(). Include the rollback."
```

Each of these used to take 15-30 minutes of typing and referencing docs. Now: 30 seconds to prompt, 60 seconds to review.

## The Honest Limitation

AI writes code that *looks* correct but introduces subtle bugs in business logic about 15% of the time in my experience. Last week it generated a payment reconciliation job that looked perfect—proper idempotency keys, transaction boundaries, retry logic—but it double-counted refunds because it didn't understand our specific "partial refund creates new transaction" rule.

I caught it in code review. The test I wrote would have caught it too, but only because I knew to write that specific assertion.

**The trade-off:** AI lets me move faster, but it requires *more* rigorous review, not less. I spend the time I saved on deeper code reviews and edge-case testing.

## What I Don't Use AI For

- Database schema design (wrong normalization decisions compound)
- Security-sensitive auth flows (I've seen it miss CSRF protections twice)
- Performance-critical hot paths (it doesn't know your specific indexes)
- Anything requiring deep domain knowledge the model hasn't seen

## The Metrics I Track

| Metric | Before | After |
|--------|--------|-------|
| Time to first working PR | 2.3 hours | 1.1 hours |
| Bugs caught in CI | 12% | 18% |
| Bugs caught in production | 3/month | 1/month |
| Lines of code I type | ~3,000/day | ~800/day |
| Lines of code I review | ~500/day | ~2,500/day |

The review number is the key shift. I'm now a code reviewer first, writer second.

## One Practical Tip

Create a `.cursorrules` file (or equivalent for your editor) with your project's conventions:

```
- Use repository pattern for all data access
- All endpoints return { data, meta, errors } envelope
- Validation via Zod schemas in ./schemas
- Errors: extend AppError with code, status, userMessage
- Tests: Vitest, test files mirror src structure
```

This single file eliminates 80% of "it doesn't follow our patterns" back-and-forth.

---

The bottom line: AI hasn't replaced my judgment. It's replaced my typing. The thinking—architecture, edge cases, trade-offs—that's still entirely mine. And honestly, that's the part I want to keep.
