# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (And Where It Still Falls Short)

I've been writing production code for twelve years. The last two have looked different—not because AI writes my code for me, but because it changed *which parts* of the job consume my time.

Here's the honest breakdown of what works, what doesn't, and the specific workflows I've settled into.

## The Mental Model Shift

Stop thinking of AI as a junior developer you're mentoring. Think of it as a **compiler for intent**—you describe *what*, it handles *how*, and you verify the result.

This mindset shift matters because the failure mode I see most often: developers paste a vague prompt, accept the first output, and wonder why the code is subtly broken. The compiler analogy works because you'd never blame `gcc` for compiling buggy logic—you'd blame the source.

## My Daily Workflow (Concrete Steps)

### 1. Scaffolding New Services: 45 Minutes → 8 Minutes

**Before:** Create directory structure, write `package.json`/`pyproject.toml`, configure TypeScript/ESLint/Prettier, add Dockerfile, write basic health check endpoint, set up CI pipeline.

**Now:** One prompt with my project's conventions documented:

```
Create a new Node.js service following our conventions:
- TypeScript strict mode, ESLint + Prettier config from .eslintrc.cjs
- Express with helmet, cors, morgan
- Health endpoint at /health returning { status: "ok", timestamp }
- Dockerfile multi-stage, non-root user, distroless base
- GitHub Actions: lint → test → build → push to ECR
- README with local dev commands
```

**Verification step I never skip:** Run `npm run lint && npm test` before committing. The AI misses our internal lint rules about 30% of the time.

### 2. Writing Tests for Legacy Code: The 80/20 Rule

I feed the AI a messy 200-line function and ask:

```
Generate unit tests for this function. Focus on:
- Happy path with realistic fixtures
- Edge cases: empty input, null, boundary values
- Error branches (lines 45, 67, 112)
- Mock external dependencies (db, http client)
Use Vitest + MSW. Follow existing test patterns in ./tests/
```

**Result:** ~80% coverage in 3 minutes. The remaining 20%—complex state interactions, race conditions, business logic only a domain expert understands—I write myself.

**Specific number:** On our payment processing module, AI-generated tests caught 3 regressions in the first month. But it also generated 12 false-positive tests that passed while the actual logic was wrong. I now treat AI tests as *scaffolding*, not *specification*.

### 3. Refactoring With Guardrails

```
Refactor this class to use the Strategy pattern.
Constraints:
- Keep public API identical (tests must pass)
- Extract each payment provider to its own file
- Add JSDoc for new public methods
- No external dependencies beyond what's already imported
```

**Critical step:** I run the full test suite *before* and *after*. If the diff shows test changes, I reject the refactor. This caught a case where AI silently changed a `throw` to a `return null`—tests passed because mocks didn't exercise that branch.

### 4. Debugging Unknown Codebases

New repo, 50k lines, I need to understand the auth flow:

```
Trace the request flow for POST /api/v1/auth/refresh.
List: middleware chain, controller, service calls, DB queries, response shape.
Flag any side effects (logs, metrics, cache writes).
```

This replaces 2-3 hours of grep/IDE jumping with a 30-second answer I can verify by checking 3-4 files.

## Tools I Actually Pay For

| Tool | Monthly Cost | Use Case |
|------|-------------|----------|
| GitHub Copilot (Business) | $19 | Inline completions, chat in IDE |
| Cursor Pro | $20 | Multi-file refactors, codebase Q&A |
| Claude API (pay-as-you-go) | ~$15 | Bulk test generation, documentation |

**Why not just one?** Copilot is fastest for line-by-line. Cursor wins at "change this pattern across 12 files." Claude handles context windows large enough for entire modules.

## The Honest Limitation

**AI cannot make architectural decisions that require business context.**

Last quarter, we needed to choose between event-driven and synchronous communication for a new inventory service. The AI gave me a beautiful comparison table with pros/cons. It couldn't know that:
- Our ops team has zero Kafka experience
- The compliance audit requires request-response audit trails
- The mobile team's offline-first architecture expects synchronous fallbacks

I made the wrong call once by over-delegating this. The migration cost us six weeks.

**Trade-off:** AI accelerates *implementation* decisions (which pattern, which library, how to structure). It cannot accelerate *strategic* decisions (what to build, where boundaries lie, what technical debt to accept).

## What I Stopped Doing

- **Asking AI to "fix this bug" without a failing test first.** It fixes symptoms, not root causes.
- **Generating database migrations.** One `DROP COLUMN` hallucination taught me this lesson.
- **Writing documentation from scratch.** AI docs read like API references—accurate but useless for onboarding. I write the narrative; AI fills in parameter tables.

## Measuring the Difference

Three metrics I track per sprint:

| Metric | Before AI | After AI | Notes |
|--------|-----------|----------|-------|
| Time to first deploy (new service) | 4.2 hrs | 1.1 hrs | Scaffolding + CI |
| Test coverage on new code | 68% | 91% | AI writes the boring tests |
| Code review cycle time | 4.3 hrs | 2.7 hrs | Smaller, focused PRs |

**Caveat:** Defect rate stayed flat. Speed didn't buy quality—it bought *more time for the hard parts*.

## The Prompt Pattern That Works

Every effective prompt I use follows this template:

```
Context: [2-3 sentences: language, framework, constraints, existing patterns]
Task: [Specific, verifiable outcome]
Constraints: [What NOT to do, files not to touch, patterns to follow]
Verification: [How I'll check correctness—tests, lint, typecheck, manual steps]
```

Example:
```
Context: TypeScript React codebase, TanStack Query v5, existing pattern in src/hooks/useUsers.ts
Task: Create useProducts hook for /api/products with infinite scroll
Constraints: No new dependencies. Follow exact error handling pattern from useUsers. Use our Product
