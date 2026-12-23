# Developer productivity with AI

# How I Cut My Coding Time in Half With AI (And Where It Still Fails Me)

I used to spend three hours writing a GraphQL resolver with proper error handling, pagination, and tests. Last week I did it in 47 minutes. The difference wasn't skill—it was changing how I prompt.

## The Workflow That Actually Works

**Step 1: Spec first, code second.** I write a markdown file called `SPEC.md` before touching my editor. It contains the function signature, expected inputs, edge cases, and a few example calls. The AI generates better code when it understands the contract upfront.

**Step 2: One file at a time.** I never ask for "a REST API." I ask for "a FastAPI endpoint at `/api/v1/users/{id}/posts` that returns paginated results with cursor-based pagination, handles 404s, and uses the existing `PostService` class from `services/posts.py`." Specificity eliminates the back-and-forth.

**Step 3: Test-driven prompting.** After the first generation, I paste the code into my test file and ask: "Write pytest cases covering the happy path, empty results, invalid cursor, and database timeout." The AI writes tests I would have skipped.

**Step 4: Iterate in context.** I keep the conversation in one thread per feature. When I need changes, I say "In the previous endpoint, add request validation for the `limit` parameter—max 100, default 20." Context persistence beats re-explaining.

## Tools I Actually Pay For

| Tool | Monthly Cost | What I Use It For |
|------|-------------|-------------------|
| GitHub Copilot | $10 | Inline completions, boilerplate, test generation |
| Cursor | $20 | Multi-file refactors, codebase-aware chat |
| Claude 3.5 Sonnet (API) | ~$15-30 | Complex architecture decisions, debugging unfamiliar codebases |

I canceled ChatGPT Plus. The API gives me better control and I can script repetitive tasks.

## Concrete Time Savings

- **Database migrations:** 20 minutes → 3 minutes (I describe the schema change, AI writes the Alembic revision)
- **API client generation:** 45 minutes → 8 minutes (OpenAPI spec → typed TypeScript client with React Query hooks)
- **Regex/validation logic:** 15 minutes → 2 minutes (describe the format, get tested patterns)
- **Documentation:** 30 minutes → 5 minutes (paste function, get docstrings + README section)

## The Honest Limitation

AI writes code that *looks* correct but introduces subtle bugs in business logic. Last month it generated a payment reconciliation function that handled floating-point math correctly but forgot to check idempotency keys—duplicate webhooks would have double-charged customers. My test suite caught it because I wrote the idempotency test myself.

**Rule I follow:** AI writes the plumbing. I write the invariants. Never delegate the rules that lose money or data.

## My Prompt Template

```
Context: [2-3 lines on the codebase—framework, key modules, conventions]
Task: [One specific function/endpoint/class]
Constraints: [Performance, libraries to use/avoid, error handling style]
Examples: [Input/output pairs or existing similar code]
Tests needed: [Specific scenarios]
```

Copy-paste this into every new chat. It saves me 3-4 clarification rounds.

## What I Stopped Doing

- Asking for "best practices" (too vague)
- Pasting entire files for "review" (context window waste)
- Accepting first output (always iterate at least once)
- Using AI for code I don't understand (debugging generated code takes longer than writing it)

---

The productivity gain isn't magic. It's treating AI like a junior dev who types fast but needs precise specs and rigorous review. When I do that, I ship twice as fast. When I don't, I clean up messes.
