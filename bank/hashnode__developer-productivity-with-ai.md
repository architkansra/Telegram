# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (And Where It Slows Me Down)

I have shipped code professionally for over a decade, and AI tooling changed my daily rhythm more than any framework or language switch ever did. But not in the way the hype suggests. The gains are real, narrow, and uneven. Here is the exact breakdown of what I use, what I stopped using, and the one trade-off I keep coming back to.

## My Daily Stack

I run three tools, each for a distinct job:

- **Inline completion** (Copilot-style, in my editor): boilerplate, test scaffolding, repetitive transformations like "add logging to every method in this class."
- **Chat assistant** (Claude or similar, in a side panel): explaining unfamiliar code, drafting a function signature, generating a regex or SQL query I would otherwise Google.
- **Agent/terminal tool** (Claude Code or Cursor's agent mode): multi-file refactors, dependency upgrades, and "find every place that handles X and make them consistent."

I do not use one tool for everything. Switching contexts between inline autocomplete and a chat panel is friction, but the alternative — forcing one tool into every task — costs more in wrong answers than it saves in setup.

## Where the Time Actually Comes From

The biggest wins are boring and specific:

1. **Writing tests I would have skipped.** I used to ship features with maybe 40% test coverage because writing the other 60% felt like tax. Now I paste the implementation into chat, ask for edge cases, and get a draft test file in seconds. I still rewrite most assertions, but the scaffolding removes the activation energy. My coverage on new features sits around 85% now.
2. **Reading unfamiliar code.** When I inherit a service, I point the chat tool at a directory and ask "what does this do on a POST to /orders?" It traces the path, names the functions, and flags the side effects. I verify each claim, but it beats grep-and-read by a wide margin.
3. **Mechanical refactors.** Renaming a concept across a codebase, splitting a 400-line file, migrating from one HTTP client to another. The agent handles the tedious edits; I review the diff.
4. **Drafting docs and commit messages.** Small but cumulative. Maybe 20 minutes a day.

Net effect on a typical feature: roughly 30% faster from branch to PR, measured over the last several months of work. That is not 10x. It is 30%, and it compounds.

## Where It Slows Me Down

This part matters more.

**Design decisions.** AI is confident and wrong about architecture. It will happily propose a microservices split, a new queue, a caching layer — all plausible, all unexamined. I have learned to never ask it "how should I design this?" Only "given this design, write the code."

**Debugging.** For a bug I do not understand, AI generates plausible fixes that mask the symptom. I have wasted hours applying three "fixes" in a row before realizing the real cause was a race condition the model never considered. My rule now: if I cannot state the root cause in one sentence, I do not accept an AI-generated fix. I use it only after I have a hypothesis.

**Anything requiring taste or judgment.** Naming, API shape, error messages for users, performance trade-offs. These are where I earn my salary, and AI outputs here are generic. I write these by hand.

## The Limitation I Keep Hitting

Here is the honest trade-off: **speed of generation vs. speed of verification.**

The bottleneck in my workflow is no longer writing code. It is reviewing code. When AI produces 200 lines in 10 seconds, I still have to read, understand, and trust those 200 lines. On complex logic, that review takes almost as long as writing it would have. On simple logic, it is a clear win. The ratio determines whether the tool helps or hurts on a given task, and I have gotten better at predicting it.

A second, quieter cost: my understanding of the codebase erodes. When I write code, I learn the system. When I review AI-written code, I learn less. Over months, I have noticed I am slower to answer "why does X behave this way?" questions about code I accepted from AI. I counter this by writing at least one piece of non-trivial logic by hand per day, even when AI could do it. It is a small tax on speed that I think pays back in maintainability.

## A Workflow That Works for Me

1. **Read the ticket, design on paper.** No AI yet. Five minutes of thinking saves an hour of rework.
2. **Scaffold with AI.** Types, interfaces, test stubs, boilerplate.
3. **Write the core logic by hand.** The part that encodes the business rule.
4. **Let AI fill the edges.** Validation, error handling, logging, docs.
5. **Review the diff line by line.** Treat AI output like a junior PR. Run it, test it, do not trust it.
6. **Commit with a hand-written message.** Forces me to articulate what changed.

## What I Would Tell a Skeptic

If you have tried AI coding tools and found them annoying, you probably used them for the wrong tasks — architecture, debugging, or anything you could not verify quickly. The unlock is not "AI writes my code." It is "AI writes the code I was going to write anyway, badly, and I fix it." That reframe made the difference for me.

If you have never tried them, start with one narrow use case: test generation or regex. Do not install an agent. Build trust in a small sandbox where a wrong answer costs nothing, then expand.

The tools will keep improving. But the skill that compounds is not prompt engineering. It is judgment about when to delegate and when to think. That part is still entirely human, and I do not expect that to change soon.
