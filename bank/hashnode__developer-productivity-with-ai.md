# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing Quality)

I have been writing production code for over a decade, and for the last two years AI has been part of my daily loop. Not as a magic autopilot. As a very fast, very confident junior developer that needs supervision. Here is the workflow that stuck, with real numbers from my own projects.

## The 80/20 split that matters

Roughly 80% of my AI usage is boring: generating boilerplate, writing test skeletons, and explaining unfamiliar APIs. The remaining 20% is where the real leverage hides, and it is also where the risk lives. The mistake I made early on was treating both buckets the same. I now run them through different review intensities.

A concrete example: I maintain a small SaaS billing service in Node/TypeScript. Before AI, adding a new payment provider integration took about three days: read docs, write adapter, write tests, debug edge cases. With AI assistance, the same task takes about one day. The savings are almost entirely in the first two hours of exploration and the last four hours of test writing. The middle part, the actual adapter logic, still needs my full attention.

## My actual stack

I use three tools, and each has a distinct job.

1. **Cursor** (or your editor of choice with inline completion) for flow state. Tab completions, single-line fixes, generating a function body from a signature. Latency matters here: anything over 300ms breaks the typing rhythm, so I keep it on a fast local model for completions and save the heavy model for chat.
2. **Claude or ChatGPT in a separate window** for architecture questions. "Here is my current schema, I want to add multi-tenancy, what are the three realistic options and their trade-offs?" I paste 200 to 400 lines of context, not the whole repo.
3. **A test runner with coverage** as the source of truth. AI suggestions are hypotheses. Coverage is the verdict.

I do not use AI for git commit messages longer than one line, and I never let it write production migrations unsupervised.

## The prompt pattern that actually works

Vague prompts produce vague code. The pattern I settled on has four parts, in this order:

1. **Role and constraint**: "You are reviewing a TypeScript Express handler. Do not use any external libraries beyond what is already imported."
2. **Input**: paste the relevant file, not the whole repository. 300 to 600 lines maximum.
3. **Task**: one sentence. "Add idempotency-key handling to this endpoint."
4. **Output contract**: "Return only the diff, no explanation, and flag any assumption you make."

The output contract is the part most people skip, and it is the part that saves me the most time. When the model has to declare its assumptions, I catch the silent ones: wrong date format, wrong currency rounding, wrong error code. I have measured this roughly: before adding the contract, about 1 in 4 suggestions had a hidden assumption I would have shipped. After, it dropped to about 1 in 10.

## Where the time actually goes (and where it doesn't)

A common claim is that AI makes you 2x faster. That is not what I see. My honest breakdown over a six-month sample of ~40 merged PRs:

- Boilerplate and scaffolding: ~4x faster
- Test writing: ~2.5x faster
- Debugging unfamiliar code: ~2x faster
- Core business logic: ~1.2x faster, sometimes slower
- Code review of my own work: unchanged, maybe slightly slower because there is more code to read

The net is maybe 30 to 40% more output per week. Not 2x. Anyone promising 2x is either measuring lines of code or has a different definition of done than I do.

## The one limitation I have not solved

AI is bad at the thing I most need help with: knowing what to delete. It will happily add a feature. It will not tell me that the feature I am adding makes an existing abstraction redundant, or that three files are now doing the same job. I still do a manual "what can I remove" pass at the end of every feature branch, and I budget about 20 minutes for it. That pass has prevented more technical debt than any AI suggestion has created.

The second unsolved problem: context. Models forget. A function I rename on Tuesday, the model still calls by the old name on Thursday. I keep a small `CONTEXT.md` in each repo with the current architecture decisions and paste the relevant section. It is manual and slightly annoying, but it beats re-explaining the same thing every session.

## A short checklist before you merge AI-assisted code

- Run the full test suite locally, not just the new tests.
- Read every line of the diff out loud. If you cannot explain a line, rewrite it.
- Check for the three silent bugs: off-by-one in loops, swallowed errors in catch blocks, and hardcoded values that should be config.
- Verify no new dependencies were added. AI loves to import packages.
- Ask: "What did this change make obsolete?" and delete it if the answer is something.

## Closing thought

AI did not change what good engineering looks like. It changed the price of bad engineering. The developers who benefit are the ones who already had taste: they know what correct looks like, so they can accept, edit, or reject a suggestion in seconds. If you do not yet have that taste, AI will not give it to you. It will just help you produce more wrong code, faster. Start with the fundamentals, add AI on top, and keep a human in the loop for anything that touches money, auth, or data loss.

That is the whole system. It is not glamorous. It ships.
