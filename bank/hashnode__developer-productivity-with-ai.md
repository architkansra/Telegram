# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend six hours on a feature that now takes me two and a half. The difference isn't typing speed—it's knowing exactly where AI helps and where it actively hurts.

## The Setup That Actually Works

I use Cursor as my daily driver with Claude 3.5 Sonnet as the default model. For architectural decisions, I switch to GPT-4o in a separate chat window. My rule: never more than two models active at once. Context switching between three or more LLMs destroys more time than it saves.

My `.cursorrules` file is 147 lines. The most important section:

```
- Never generate tests without me asking
- Always show the diff before applying
- Prefer explicit types over inference
- Flag any new dependency with "DEPENDENCY:" prefix
```

This prevents the "AI adds three npm packages you didn't need" problem that cost me a debugging afternoon last month.

## Where AI Saves Me Hours

**Boilerplate elimination.** I type `// TODO: create user service with CRUD, validation, and error handling` and get 80 lines of structured code. I still review every line, but the skeleton is done in seconds instead of twenty minutes.

**Regex and parsing logic.** Give me a sample input and expected output, and I'll write the parser in thirty seconds. Doing it manually takes me ten minutes with edge case testing.

**Refactoring across files.** "Extract the authentication logic from these three controllers into a middleware" — Cursor handles the multi-file edit correctly about 85% of the time. The 15% failure rate is why I always review diffs.

**Documentation generation.** I feed it a complex function and get decent JSDoc with examples. Not perfect, but 70% there. I fix the rest.

## Where AI Costs Me Time

**Complex business logic.** I spent forty minutes watching Cursor hallucinate a pricing calculation with tiered discounts, volume breaks, and regional adjustments. Deleted it all. Wrote it myself in twelve minutes. The model doesn't understand your domain. It predicts tokens.

**Debugging unfamiliar codebases.** AI suggests fixes for code it didn't write and doesn't fully comprehend. I've learned to use it only for "explain this stack trace" or "what does this function do?" — never "fix this bug."

**Test generation for edge cases.** It writes happy-path tests beautifully. The boundary conditions, race conditions, and failure modes? Those require human thinking. I write those myself.

## My Actual Workflow

1. **Plan in markdown first.** I write a `PLAN.md` with acceptance criteria, data models, and API contracts. Five to fifteen minutes. This forces clarity before any code exists.

2. **Feed the plan to AI.** "Implement this plan. Follow the cursorrules. Stop and ask before adding dependencies."

3. **Review every diff.** Cursor shows changes in a side-by-side view. I accept, modify, or reject each hunk. This takes 3-8 minutes per feature.

4. **Run tests manually.** AI doesn't run my test suite. I do. If tests fail, I paste the error back with context.

5. **Refactor in a second pass.** First pass makes it work. Second pass makes it clean. AI helps with the second pass—renaming, extracting, simplifying—because the logic is already verified.

## The Numbers

| Task | Before AI | After AI | Time Saved |
|------|-----------|----------|------------|
| CRUD service + tests | 45 min | 12 min | 73% |
| Regex/parsing | 10 min | 0.5 min | 95% |
| Multi-file refactor | 30 min | 8 min | 73% |
| Complex business logic | 60 min | 55 min* | -8% |
| Debugging unknown code | 40 min | 45 min* | -12% |

*Negative savings = AI slowed me down. I don't use it for these anymore.

## The Honest Trade-off

**You lose deep code familiarity.** When AI writes the first draft, you don't build the same mental model as writing it yourself. Six months later, debugging that module takes longer because you didn't wrestle with every decision.

I mitigate this by rewriting critical paths myself—authentication, payment processing, data integrity logic. The rest? I'll take the speed and accept the shallower ownership.

## What I'd Tell My Past Self

Start with a strict `.cursorrules` file. Treat AI like a junior developer who types fast but needs constant supervision. Never let it make architectural decisions. And for the love of maintainability, **read the diff before you accept it.**

The productivity gain is real. But it comes from discipline, not magic.
