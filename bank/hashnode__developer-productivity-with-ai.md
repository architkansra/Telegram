# Developer productivity with AI

# How I Actually Ship Faster With AI: A Pragmatic Workflow

I have been writing production code for over a decade, and I was skeptical of AI assistants until I stopped treating them as autocomplete and started treating them as a junior pair programmer with a very fast typing speed. The shift that mattered was not the tool. It was the workflow around the tool.

Here is the exact process I use on most feature branches, with the numbers I track.

## The 4-step loop I run on every task

I time-boxed this after noticing I was spending more time reviewing AI output than I saved. The loop takes me about 25 minutes for a medium-sized change (roughly 200-400 lines touched).

**1. Write the spec in plain English first (3-5 minutes).**  
Before touching the editor, I write a short note: inputs, outputs, edge cases, and what "done" looks like. If I cannot describe the change in five sentences, I do not yet understand it well enough to delegate.

**2. Let the assistant draft, but constrain the surface area (5-8 minutes).**  
I open the relevant files, select the function or module I want changed, and ask for a diff-scoped edit rather than a full-file rewrite. I explicitly say "only modify this function, keep the signature, do not add new dependencies." This single constraint cut my review time roughly in half. Full-file rewrites look impressive and create regressions you will not catch.

**3. Run the tests immediately, before reading the diff (2-3 minutes).**  
I run the existing suite first. If it was green before and is red now, the assistant broke something obvious and I can ask it to fix the specific failure. If tests are green, I then read the diff line by line. Green tests are necessary, not sufficient.

**4. One refactor pass by hand (5-10 minutes).**  
I rename variables, flatten nested conditionals, and delete anything I do not understand. If I cannot explain a line to a colleague, it does not ship. This pass is where most of the real quality lives.

## Where AI genuinely saves me time

The honest wins are boring:

- **Boilerplate and glue code.** Migration scripts, DTO mapping, route registration. I used to spend 20 minutes on these; now it is 3.
- **Test scaffolding.** I ask for the first draft of unit tests covering happy path and two edge cases, then I edit them. I never ship AI-generated tests without reading them, because they tend to assert implementation details rather than behavior.
- **Debugging a stack trace.** Pasting an error with the relevant file and asking "what are the three most likely causes" is faster than grep-and-pray. I treat the answer as a hypothesis list, not a diagnosis.

On a typical week this is roughly 6-8 hours back, mostly from the first two categories.

## Where it slows me down

This is the part most posts skip. AI makes me slower on three kinds of work:

**Novel architecture.** When I am designing a new module boundary or choosing a concurrency model, the assistant confidently suggests patterns that compile but do not fit. I have spent 45 minutes undoing an AI-proposed abstraction that looked clean and was wrong. For design work I close the chat panel entirely.

**Anything touching money, auth, or data deletion.** The cost of a subtle bug is too high. I write these by hand and use AI only for review, never for generation.

**Large refactors across many files.** The context window fills up, the assistant forgets constraints from file one by file eight, and the diff becomes unreviewable. I split these into single-file changes and review each.

## The review checklist I actually use

Before committing AI-touched code I check five things:

1. Did it introduce a new dependency? If yes, justify it.
2. Does every function still have a clear single responsibility?
3. Are there hardcoded values that should be config?
4. Did it remove or weaken an existing test?
5. Can I explain the diff to someone in two minutes?

If any answer is no, I rewrite that section myself.

## The one trade-off I have accepted

The trade-off is review overhead versus generation speed. AI makes writing code cheap and reviewing code expensive. My overall throughput improved because I am strict about the review step. When I get lazy and accept diffs I do not fully understand, my bug rate climbs within a week and I lose the gains. The tool rewards discipline and punishes it when discipline slips.

## Closing thought

The developers I see getting the most from AI are not the ones with the fanciest prompts. They are the ones who already had a tight feedback loop: small commits, fast tests, clear specs. AI amplifies whatever process you feed it. If your process is loose, it amplifies the mess. Fix the process first, then add the tool.
