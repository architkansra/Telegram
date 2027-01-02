# Developer productivity with AI

# How I Cut My Boilerplate Coding Time by 60% Using AI Assistants

I used to spend the first hour of every new feature writing the same CRUD endpoints, validation schemas, and test scaffolding. Last quarter I tracked it: 47% of my coding time went to code I'd written before, just with different field names.

Here's what changed after six months of integrating AI into my daily workflow.

## The Setup That Actually Works

I don't use AI for architecture decisions or business logic. I use it for the mechanical parts: generating DTOs, writing repetitive test cases, converting between TypeScript interfaces and Zod schemas, scaffolding React components from Figma specs.

**My stack:** VS Code with GitHub Copilot (chat + inline), Cursor for larger refactors, and a local Ollama instance running CodeLlama-34B for sensitive codebases.

**The key insight:** AI works best when you treat it like a junior dev who types fast but needs constant course correction. I write the function signature and a comment describing the contract. It fills in the body. I review, fix the off-by-one error it inevitably makes on array indexing, and move on.

## Concrete Workflow: Adding a REST Endpoint

**Before AI (45 minutes):**
1. Create route file, import dependencies
2. Write Zod validation schema (15 fields = ~20 lines)
3. Write Prisma query with proper includes
4. Write response transformer
5. Write 5 test cases (happy path, 400s, 404, 500, auth)
6. Wire into router, run tests, fix typos

**After AI (18 minutes):**
1. Create route file, write function signature + JSDoc comment describing input/output
2. Copilot generates Zod schema — I fix the optional/required flags it gets wrong
3. Copilot generates Prisma query — I add the `select` clause for performance
4. Copilot generates transformer — I rename `userId` to `user_id` for API consistency
5. Copilot generates 5 test cases — I add one edge case it missed (empty array vs null)
6. Run tests, done

**Time saved: 27 minutes per endpoint.** Across 12 endpoints last sprint: 5.4 hours.

## Where It Fails (Honest Assessment)

AI hallucinates library APIs. Last week it invented a `prisma.user.findUniqueOrThrow` method that doesn't exist. It confidently writes `await` on non-promise values. It assumes Express 4 patterns when I'm on Express 5.

**The trade-off:** You must know the codebase and libraries well enough to catch these instantly. If you're learning a new framework, AI will teach you wrong patterns faster than you can unlearn them.

I've started keeping a `copilot-instructions.md` in each repo:

```markdown
- Use Zod v4 syntax (no .shape)
- Prisma: always explicit select, never include
- Tests: Vitest, test.each for parametrized cases
- API: snake_case response keys, camelCase internally
- Never generate try/catch — we use global error handler
```

This cuts hallucinations by ~80%.

## The Metrics I Track

| Metric | Before | After | Method |
|--------|--------|-------|--------|
| Boilerplate LOC/hour | 180 | 420 | Git stats on generated files |
| Test coverage (new code) | 78% | 94% | CI reports |
| PR review cycles | 2.3 | 1.4 | GitHub API |
| Time to first green CI | 22 min | 9 min | CI logs |

The coverage jump isn't magic — AI writes the boring test cases I used to skip. Parametrized tests for 12 validation rules? It writes them in seconds. I'd never do that manually.

## One Rule I Never Break

**Never commit code I haven't read and understood.**

Sounds obvious. But when Copilot generates a 60-line component, the temptation to `git add -A` is real. I've caught subtle bugs: a memoized callback missing a dependency, a SQL injection vector in a raw query, a race condition in a cache invalidation path.

The 30 seconds to read the diff saves hours of debugging later.

## What's Next for Me

Experimenting with AI-assisted code review — feeding PR diffs to a local model with our style guide and architecture rules. Early results: it catches 60% of the nits humans miss (naming, missing JSDoc, inconsistent error handling) but flags false positives on intentional deviations.

Still tuning the prompt. Will report back when the signal-to-noise ratio crosses my threshold.

---

**Bottom line:** AI doesn't make me a better architect. It makes me a faster typist for the parts that don't require architecture. That's worth 5-6 hours a week — if you stay in the driver's seat.
