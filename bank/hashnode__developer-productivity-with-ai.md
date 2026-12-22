# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend four hours writing a feature that now takes me ninety minutes. The difference isn't typing speed—it's knowing exactly where AI helps and where it actively hurts.

## The Setup That Actually Works

I run two editor windows side by side. Left: my actual codebase. Right: a scratchpad where I talk through problems with Claude or GPT-4 before touching production files.

**My daily stack:**
- VS Code with Continue.dev (local models when offline, Claude 3.5 Sonnet via API when online)
- Aider for multi-file refactors
- `git worktree` for parallel AI experiments without polluting main

The key insight: I never paste AI output directly into my codebase. Ever. I read it, understand it, rewrite it in my style, then commit. This adds maybe 15% overhead but saves hours of debugging hallucinated imports and off-by-one errors.

## Where AI Earns Its Keep

**Boilerplate elimination.** Writing a new React component with TypeScript, tests, and Storybook stories used to take 45 minutes. Now I feed the AI my existing component patterns and get a 90% complete scaffold in 3 minutes. I fix the props interface, add the edge cases the AI missed, and move on.

**Regex and one-liners.** I needed a regex to parse nested markdown code blocks with language tags. Took me 20 minutes of trial and error historically. GPT-4 nailed it in one shot: `/```(\w+)?\n([\s\S]*?)```/g`. I verified it against 50 test cases. Done.

**Exploring unfamiliar libraries.** Last month I needed to integrate a Rust crate I'd never touched. Instead of reading docs for three hours, I pasted the crate's `lib.rs` and asked for "the three most common initialization patterns with error handling." Got working code in 10 minutes.

**Refactoring at scale.** Aider handles "rename this function across 47 files and update all call signatures" better than any IDE refactor tool. I review the diff, run tests, commit. What used to be a two-day task becomes two hours.

## Where I Still Do It Myself

**Business logic.** The AI doesn't know why `calculateShipping` rounds up on Tuesdays for legacy warehouse reasons. If I let it touch domain logic, it "fixes" the bug that's actually a feature.

**Architecture decisions.** AI optimizes for local coherence, not system-wide tradeoffs. It'll happily suggest a microservice for a feature that needs transactional consistency with the user table.

**Performance-critical paths.** My hot path processes 50k events/second. AI suggestions routinely allocate 3x more memory. I write that code by hand, benchmark, then ask AI to review for missed optimizations.

## The Honest Trade-off

**Context switching cost.** When AI gets something wrong—and it does, about 15% of the time on complex tasks—I lose 10-20 minutes detecting and fixing it. For simple tasks, that's fine. For deep work requiring flow state, I close the AI window entirely. The interruption penalty exceeds the time saved.

I learned this the hard way during a three-day refactor where I kept asking AI for "just one more thing." Day three I realized I'd spent more time reviewing its output than writing my own. Now I set a timer: 20 minutes of AI assistance, then 40 minutes solo. Repeat.

## My Actual Workflow

1. **Define the task** in a markdown file: inputs, outputs, constraints, error cases
2. **Ask AI for approach options** (not code)—"give me three architectural approaches with tradeoffs"
3. **Pick one**, then ask for implementation plan with specific files to touch
4. **Implement manually** using the plan as checklist
5. **Ask AI to review** my diff for missed edge cases, security issues, style violations
6. **Run tests, benchmark, commit**

Step 4 is where the time savings happen. The plan prevents me from going down wrong paths. The review catches what I missed. The middle is pure flow state.

## Measuring What Matters

I track two metrics weekly:
- **Cycle time**: ticket start to merge (median: 4.2 hours → 2.1 hours)
- **Rework rate**: PRs requiring >2 review cycles (18% → 7%)

The rework drop matters more. AI catches my blind spots before humans do.

---

**Bottom line:** AI is a force multiplier for known patterns, a liability for novel logic. Treat it like a senior dev who's brilliant at syntax but doesn't know your codebase—pair with it, don't delegate to it.
