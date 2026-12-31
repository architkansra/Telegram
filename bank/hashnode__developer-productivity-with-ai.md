# Developer productivity with AI

# How I Use AI to Ship Code 3x Faster Without Sacrificing Quality

I've been writing code professionally for over a decade. For the first eight years, my workflow looked the same: read the spec, think, type, debug, repeat. Then AI coding tools showed up, and like most developers, I was skeptical. I tried Copilot for a week, got annoyed by its wrong suggestions, and went back to manual typing.

That was a mistake. I came back to it six months later with a different approach—treating AI as a junior developer sitting next to me rather than an oracle that writes perfect code. That mental shift changed everything. Today, I ship roughly 3x more features per quarter than I did before, and my bug rate hasn't gone up. Here's exactly how I do it.

## The Stack I Actually Use

I don't use one tool for everything. Each tool has a lane.

- **Cursor** for inline completions and multi-file edits. Its Composer mode handles refactors across 5-10 files reliably, which used to take me an hour of manual find-and-replace.
- **Claude** (the web app) for architecture discussions, debugging gnarly errors, and writing documentation. I paste stack traces, explain what I've already tried, and get targeted hypotheses instead of generic advice.
- **GitHub Copilot** in my IDE for boilerplate—CRUD endpoints, test scaffolding, type definitions. It's faster than Cursor for single-line completions in my experience.
- **ChatGPT** for quick regex, SQL queries, and bash one-liners. I keep a dedicated conversation thread for these throwaway questions.

Total cost: about $40/month. I bill 20+ hours per week of saved time, so the ROI is absurd.

## My Daily Workflow

### Morning: Planning (15 minutes)

I start by writing a task description in plain English. Not pseudocode—just "I need to add rate limiting to the /api/users endpoint, returning 429 with a Retry-After header, storing counts in Redis with a 60-second sliding window."

Then I paste that into Claude and ask: "What files do I need to touch? What's the simplest implementation? What edge cases should I consider?" I get back a file list and a rough plan. I adjust it, then start coding.

This step alone saves me 30-45 minutes of "staring at the codebase figuring out where things go" time.

### Mid-Morning: Implementation (90 minutes)

Here's where Cursor earns its keep. I open the relevant files, write a function signature with a clear docstring, and let Copilot fill in the body. For straightforward logic, it's right about 70% of the time. I read every suggestion before accepting—always. The 30% where it's wrong usually involves edge cases, off-by-one errors, or wrong assumptions about my data model.

For the complex parts—auth logic, payment flows, anything touching money—I write the code myself and use AI only for test generation.

### Afternoon: Tests and Refactoring (60 minutes)

I write one test manually to establish the pattern, then ask Copilot to generate the rest. It's genuinely good at this. I've had it generate 40 test cases in 3 minutes, and about 35 of them are usable with minor edits.

Then I run the suite, fix failures, and ask Cursor's Composer to refactor any repetitive code. A recent example: I had six similar API handler functions. Composer extracted the shared logic into a middleware in about 2 minutes. Manual refactor would've taken 30.

### End of Day: Documentation (15 minutes)

I paste my diff into Claude and ask for a PR description and any README updates. It writes better summaries than I do because it doesn't have my context fatigue. I edit for accuracy and tone.

## The Numbers

Over a three-month period tracking my time:

- **Feature velocity**: 2.8x more PRs merged per week (from 4 to 11)
- **Bug reports**: Flat—no increase, slight decrease actually (12% fewer)
- **Code review time**: Down 40% because my PRs are smaller and better documented
- **Time spent on boilerplate**: Down from ~35% of my day to ~8%
- **Context switching**: Fewer, because I'm not stuck on repetitive tasks long enough to lose focus

The bug rate staying flat is the number I care about most. It tells me AI isn't making me sloppy—it's removing friction from the parts of my job that were never the hard parts anyway.

## What I Don't Use AI For

This list matters more than the "what I do use" list.

- **Security-sensitive code.** Auth, crypto, input validation. I write these by hand and have them reviewed by a second human. AI suggestions here have subtle vulnerabilities—improper JWT validation, SQL injection via string interpolation—that look correct at first glance.
- **Complex business logic.** Anything with more than three conditionals interacting. AI can write it, but it can't hold the business rules in context the way I can after months of working in the domain.
- **Architecture decisions.** AI will give you a "clean" architecture that's technically correct but wrong for your constraints. It doesn't know your team size, your deployment pipeline, or your on-call rotation.

## The Honest Limitation

Here's the trade-off nobody talks about enough: **AI makes you faster at producing code, but it doesn't make you faster at understanding code.**

I've noticed that when I accept AI-generated code without fully reading it, I create a debt I pay later—in debugging sessions where I don't understand my own codebase. The code works, the tests pass, but I've lost the mental model of *why* it works.

My fix: I force myself to read every line I accept, and I write a one-sentence comment explaining the non-obvious parts. If I can't write that sentence, I don't merge the code. This adds about 10 minutes per PR. It's the single most important habit I've built around AI tooling.

The second limitation is subtler: **AI homogenizes your style.** After six months of heavy AI use, I noticed my code looked like everyone else's AI-generated code—same patterns, same abstractions, same variable names. I had to deliberately reintroduce my own conventions (specific naming patterns, preferred library choices) to keep my codebase feeling like mine.

## Getting Started If You're Skeptical

If you're where I was two years ago—doubtful that AI adds value—try this for one week:

1. Pick
