# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend six hours on a feature that now takes me three. The difference isn't typing speed—it's knowing exactly where AI helps and where it creates more work than it saves.

## The Setup That Actually Works

I use Cursor as my daily driver with Claude 3.5 Sonnet for the heavy lifting. For quick questions, I keep a terminal open with `aider` running against my local Ollama instance (Codellama 34B). This costs me zero API calls for the 80% of questions that don't need frontier models.

My `.cursorrules` file is the single highest-leverage file in my projects. Here's what's in it:

```
- Prefer explicit types over inference
- No any, no @ts-ignore without a comment explaining why
- Write tests before implementation (TDD)
- Use the existing patterns in this codebase—grep first
- Run lint and typecheck after every change
- Commit messages: conventional commits, present tense
```

The "grep first" rule alone saves me hours of AI hallucinating patterns that don't exist in my codebase.

## Where AI Earns Its Keep

**Boilerplate elimination.** I describe a React component with props, state, and one effect. Cursor writes the skeleton, I fix the types, add the business logic. What took 20 minutes now takes 3.

**Test generation.** I paste a function, ask for "comprehensive vitest tests covering edge cases." I get 80% coverage in seconds. I still write the happy-path tests myself—they're documentation.

**Refactoring across files.** "Extract this logic into a custom hook used by these three components." Cursor finds the usages, creates the hook, updates imports. I review the diff, run tests, commit.

**Explaining legacy code.** I inherit a 2,000-line service with zero docs. I feed it to Claude in chunks: "Explain the data flow here." I get a mental model in 15 minutes instead of 3 hours of reading.

## Where I Still Do It Myself

**Architecture decisions.** AI optimizes locally. It doesn't know your scaling constraints, team skill distribution, or that the CTO hates GraphQL. I make the calls; AI implements them.

**Domain logic.** The business rules that make your product unique? AI doesn't know them. It will confidently write wrong code. I write these tests-first, then implement.

**Code review.** I read every diff. AI misses subtle bugs—off-by-one errors, race conditions, the migration that locks the table for 40 minutes. My rule: if I can't explain why a change works, I don't merge it.

## The Workflow That Stuck

1. **Write a failing test** (2 min)
2. **Ask AI to make it pass** with constraints from `.cursorrules` (30 sec)
3. **Run lint + typecheck + tests** (15 sec)
4. **Read the diff** — if I'd write it differently, I rewrite (1-5 min)
5. **Commit with conventional message** (30 sec)

Repeat. On a good day, 15-20 cycles per feature.

## The Honest Trade-off

My code reviews take longer now. Not because AI writes bad code—it writes *plausible* code that passes tests but introduces subtle coupling. I catch things like: "This new helper imports the entire utils barrel file, adding 40KB to the bundle." AI doesn't care about bundle size unless I tell it to.

I spend 30% less time writing, 50% more time reviewing. Net win, but only because I treat review as a first-class activity, not a checkbox.

## What Didn't Work

- **Letting AI write commit messages.** They're generic. "Refactor auth service" tells future-me nothing. I write them.
- **Auto-accepting multi-file edits.** I've had AI rename a function across 12 files and miss the one dynamic import. Now I review every file in the diff.
- **Using AI for debugging production incidents.** Under pressure, I need certainty. I read logs, add traces, reproduce locally. AI is for after the fire is out.

## The Metric I Track

**Time from "I understand the requirement" to "tests pass and lint is clean."**

Before this workflow: 4-6 hours for a medium feature.
After: 1.5-3 hours.

The variance comes from domain complexity, not tooling. Features I understand deeply go fast. Features requiring research go the same speed—AI can't research for me.

---

*If you try this: start with a `.cursorrules` file. Commit it. Treat it like code—review changes to it, evolve it. The rules teach the AI your codebase, and that's the only thing that makes it feel like a teammate instead of a magic 8-ball.*
