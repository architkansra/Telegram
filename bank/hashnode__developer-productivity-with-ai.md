# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

Six months ago I was skeptical. Every AI coding demo looked like magic until you actually tried to merge the output. The code was syntactically fine and architecturally useless. It would compile, pass a casual read, and then quietly break your assumptions at runtime.

I kept the skepticism but changed my workflow anyway. Today I ship roughly 30% more features per week than I did before, and my review time hasn't ballooned. The trick was stopping treating AI as a developer and starting treating it as a very fast, very confident junior who needs strict boundaries.

## Where AI Actually Saves Me Time

Not in writing code from scratch. In the boring parts.

**Writing tests.** This is the single biggest win. Given a function and its expected behavior, AI generates test cases I would have skipped. Edge cases, empty inputs, boundary values. I still review them, but generating 40 tests takes 2 minutes instead of an hour. My test coverage went from 64% to 87% on my main service.

**Boilerplate.** DTOs, migration files, config mappings, REST endpoint scaffolding. Anything where the pattern is known and the creativity is zero. I paste the shape, it fills the fields. Savings: maybe 2-3 hours a week.

**Refactoring under a clear spec.** "Convert this callback chain to async/await" or "replace moment.js with dayjs calls" — mechanical transformations where I define the before and after. AI does the tedious find-and-replace across files faster than I can.

**Explaining unfamiliar code.** Dropping a 200-line function I didn't write and asking "what does this do, and where could it fail?" gets me a structured breakdown in seconds. I still verify, but the starting point is better than reading from zero.

## Where It Wastes Time

Honestly, more places than the marketing suggests.

**Architecture decisions.** AI will confidently propose a microservices split for a project that needs a single module. It optimizes for plausible-looking code, not for the constraints you actually have (team size, deploy pipeline, on-call rotation). I stopped asking it about structure.

**Debugging subtle bugs.** It pattern-matches on symptoms. If the bug is "race condition under load," it will suggest adding a lock, which might be right or might deadlock something else. I use it to generate hypotheses, never to apply fixes.

**Anything touching security or money.** Auth flows, payment processing, token handling. I write these by hand and review them twice. The cost of one AI-introduced vulnerability dwarfs a lifetime of productivity gains.

## My Actual Workflow

1. **Write the spec myself.** Three to five sentences describing what the function or endpoint should do, including failure modes. This is the most important step and I don't delegate it.
2. **Prompt with context.** Paste the spec plus relevant existing code (types, interfaces, nearby functions). Vague prompts produce vague code.
3. **Generate, then read every line.** Not skim. Read. I'm looking for assumptions: wrong types, missing null checks, invented imports, hallucinated methods.
4. **Run the tests immediately.** Before I trust my reading. AI code often fails on edge cases that aren't in my head.
5. **Commit the generated code with a prefix** so I can track how much shipped AI-assisted. Right now it's about 35% of my commits. Knowing the number keeps me honest.

## Tools I Actually Use

- **Cursor** for inline completion and multi-file edits. The composer feature is genuinely useful for "change this pattern everywhere."
- **Claude** (via API and chat) for spec writing and code review. Better at following constraints like "don't introduce new dependencies."
- **Copilot** for repetitive patterns inside a file. Good for test fixtures and mock data.
- **Aider** occasionally for terminal-based refactors on large codebases.

I don't use "AI agents" that open PRs autonomously. The review burden exceeded the savings in every experiment I ran.

## The Honest Trade-Off

Here's the part nobody puts in the launch tweet: my codebase is now slightly less familiar to me.

When I wrote every line by hand, I knew the shape of the code intimately. Now, a significant chunk was generated, reviewed, and committed — but not typed. I can read it and understand it, but I don't have the muscle memory of having written it. When something breaks at 2am, that matters. I've started compensating by spending 10 minutes after each AI-heavy session mentally walking through the diff, narrating what each change does and why. It's not a fix, but it closes some of the gap.

The other cost: review discipline. It's tempting to rubber-stamp AI output because it looks clean. I've caught myself doing it. The fix is treating AI-generated code as if a junior developer submitted it — because that's exactly what it is.

## If You're Starting Out

Don't try to 10x. Start with tests. Generate test suites for code you already understand. Review them against your own expectations. That single habit will pay off in a week and teach you how to prompt better than any course will.

Then add boilerplate. Then refactors. Save architecture and debugging for never, or at least for a long time.

The developers who get the most out of AI aren't the ones who let it write everything. They're the ones who know exactly which 30% of their job is mechanical and have offloaded just that.
