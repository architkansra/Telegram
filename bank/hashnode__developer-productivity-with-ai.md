# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Making It Worse)

I have used AI coding assistants on real projects for long enough to stop treating them like magic and start treating them like a very fast junior developer who never gets tired but occasionally lies with confidence. This is the workflow that stuck after several abandoned ones.

## The honest starting point

I did not become 10x faster. That number gets thrown around and it is not what happened to me. What happened is more specific and more useful: I cut the *mechanical* parts of my day by roughly 60-70%, and I reinvested that time into the parts that actually need a human brain—architecture, naming, edge cases, and reading other people's code.

Before AI, a typical feature day looked like: 20% thinking, 60% typing boilerplate and glue, 20% debugging. After, it is closer to 35% thinking, 25% typing, 40% reviewing and correcting AI output. The total hours did not collapse. The *quality* of the hours improved.

## What I delegate, specifically

**1. Boilerplate and scaffolding.** New Express route with validation, a Prisma schema migration, a React component with loading and error states. I write a one-paragraph spec in a comment above the function signature, generate the body, then read it line by line. This alone saved me about 45 minutes per feature on a recent SaaS backend.

**2. Test first drafts.** I ask for tests *before* implementation. "Write failing tests for a function `calculateProration(originalPrice, startDate, endDate)` that handles partial months and DST transitions." The tests are usually 70% right. I fix the wrong ones. Then I implement against them. This inverts my old habit of writing tests after, which meant I rarely wrote them at all.

**3. Refactors with a clear target.** "Convert this class component to a functional component with hooks, preserving prop types." Bounded, verifiable, low risk. I would never ask it to "make this codebase cleaner" without a definition of cleaner.

**4. Explaining unfamiliar code.** Pasting a 200-line module and asking "what are the invariants here, and where could state get out of sync?" is where I get the most value per token. It is faster than reading docs that do not exist.

## What I do not delegate

- **Anything with money, auth, or data deletion.** I write this by hand and review it twice. AI suggestions here get treated as hints, not code.
- **Performance-critical paths.** It will write a working sort and you will not notice it is O(n²) until production.
- **Decisions about dependencies.** It happily suggests packages that are unmaintained or have known CVEs. I check npm download counts and last commit dates myself.

## My review checklist for AI-generated code

I run through this every time, in order:

1. Does it compile and do the tests pass? (obvious, but skipping this wastes hours)
2. Are there hardcoded values that should be config?
3. Does it handle the empty/null/error case, or did it assume happy path?
4. Did it invent an API method? (Very common. It will call `Array.prototype.foo` with total confidence.)
5. Is the diff larger than it needs to be? AI loves rewriting working code for style. I reject those hunks.
6. Would I be comfortable explaining this in a PR review? If not, I rewrite it until I am.

Step 4 catches roughly one issue per session. That alone justifies the checklist.

## The trade-off nobody mentions

The honest limitation: **AI makes me faster at producing code I do not fully understand**, which is a dangerous kind of fast. Three months in, I noticed I could ship features but was slower to debug them, because I had not built the mental model that comes from typing the implementation myself.

My fix was deliberately unglamorous: for every AI-generated module I keep, I spend five minutes writing, in my own words, a short note in a `NOTES.md` at the repo root: what it does, the invariant, and the one thing most likely to break. That note has saved me more than once at 2am.

## A concrete before/after

On a recent invoice-generation feature: spec to PR took me 6 hours before AI. With this workflow, 2.5 hours. The difference was not faster typing—it was that I spent the saved time on two things I used to skip: a property-based test for rounding, and a migration plan for the existing data. Both caught real bugs.

## If you are starting tomorrow

Pick one task type—just one—and use AI only for that for two weeks. I suggest boilerplate. Measure the time honestly, including review time. If it does not save you time after two weeks, your prompting or your review bar is wrong, not the tool. Adjust one at a time.

The goal is not to use AI everywhere. The goal is to be a better engineer who happens to type less.
