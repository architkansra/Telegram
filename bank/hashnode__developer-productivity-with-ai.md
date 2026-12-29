# Developer productivity with AI

# How I Actually Use AI to Ship More Code (Without Losing My Edge)

I wired an AI assistant into my editor expecting a 10x speedup. What I got instead was a confusing two weeks where I shipped less code than before, because I kept accepting suggestions I didn't fully understand. The turning point was not a better model or a new feature. It was deciding, very deliberately, which parts of my work the AI was allowed to touch.

This is that workflow, written down so I stop re-deriving it from memory every few months.

## Where the Gains Actually Come From

Most of the speedup is boring. It is not "AI writes the whole feature." It is small, repeated frictions disappearing.

- **Boilerplate and scaffolding.** New route handler, new test file, new DTO, new migration. I describe the shape in one sentence and get a complete starting skeleton. A task that used to eat 20 minutes now eats 3.
- **Mechanical refactors.** Renaming a concept across a codebase, converting callback-style code to async/await, swapping one ORM's query style for another. The model is patient about repetition in a way I am not.
- **Explaining unfamiliar code.** Pasting a 200-line module I didn't write and asking "what are the invariants here?" gets me oriented faster than reading alone. I treat the answer as a hypothesis, then verify against the code.
- **Tests I was going to write anyway.** Given a function and its contract, generating the obvious edge cases takes seconds. I still add the non-obvious ones myself.

Roughly, this shaves 30 to 40 percent off the time I spend on implementation. It does almost nothing for design, debugging novel failures, or understanding product requirements.

## Where It Consistently Wastes My Time

I keep a running list because it is humbling.

- **Anything involving state across multiple files.** The model writes plausible-looking code that compiles and fails at runtime because it assumed a shape that only exists three layers down. Multi-file refactors are where I spend the most time cleaning up.
- **Performance-sensitive code.** Suggestions look idiomatic but allocate in hot loops or pick the wrong data structure. I never accept these without profiling.
- **Security boundaries.** Auth checks, input validation, SQL construction. I write these by hand, every time, no exceptions. The cost of one mistake here dwarfs a week of saved keystrokes.
- **Novel bugs.** "Why does this race condition only appear under load?" The model gives confident, wrong explanations that send me down rabbit holes. For genuine debugging I fall back to logs, bisect, and reading.

My rough acceptance rate for inline suggestions is about 45 percent. The other 55 percent I reject or rewrite. Anyone claiming near-100 percent acceptance is either working on toy code or not reading the diff.

## My Actual Workflow

I use three tools, each for a distinct job, and I try not to blur them.

1. **Inline completion in the editor** (Copilot-style) for single-file, single-function work. Tab to accept, but only when I can explain every line in the suggestion to myself. If I hesitate, I reject it.
2. **A chat-based assistant in a separate pane** for questions: "Here is this error and this stack trace, what are the plausible causes?" I paste the real error, never a paraphrase. Paraphrasing hides the useful detail.
3. **A terminal agent** (Claude Code, Aider, or similar) for repo-wide changes with a clear, testable spec. I give it a task like "rename `userId` to `accountId` across the API layer and update tests," then run the full suite before trusting it.

The discipline that makes this work: I write the commit message and the test expectations before I ask the AI to implement. That forces me to know what done looks like, which is the single biggest predictor of whether the output is usable.

## Measuring It Honestly

I track two numbers per week, no more.

- **PRs merged per developer-day**, averaged over a month. It rose about 20 percent after I settled into this workflow. That is real but not magical.
- **Revert or hotfix rate.** This is the number that kept me honest. It ticked up slightly in my first month of heavy AI use, which told me I was over-accepting. I tightened my review standard and it came back down.

I do not track "lines of code" or "AI acceptance rate" as goals. Optimizing for either produces worse software.

## The Trade-off I Live With

Here is the honest limitation. AI assistance has made me faster at producing code and slower at building deep familiarity with it. When I write every line by hand, I carry a mental model of the edge cases. When I accept generated code, that model is thinner, and I feel it three months later when a bug surfaces in a module I "wrote."

My mitigation is unglamorous
