# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Breaking Things)

I've been writing code professionally for about nine years, and for the last two I've wired AI into almost every part of my workflow. Some of it genuinely saved me hours per week. Some of it quietly wasted time dressed up as productivity. Here's the honest breakdown of what stuck, what didn't, and the single trade-off I still haven't resolved.

## The parts that actually saved time

**1. Boilerplate and scaffolding — the obvious win**

Generating CRUD endpoints, DTOs, migration files, and test stubs. I stopped writing these by hand roughly eighteen months ago. A typical slice:

- Define the entity and a one-line description of the endpoint.
- Prompt for the controller, service, repository, and DTO.
- Review diff, fix naming conventions, commit.

A task that used to take 45 minutes now takes about 8. The catch: I still read every line. Not because the model is wrong often — it's wrong maybe 1 in 10 times — but because that 1 in 10 is always the case that matters (wrong status code mapping, missing null check, swallowed exception).

**2. Reading unfamiliar code**

This is the underrated one. Pointing a model at a 600-line module I didn't write and asking "what are the three main responsibilities and where does state mutate" gets me oriented in 30 seconds instead of 20 minutes. I use this constantly when onboarding to a new service.

**3. Writing the boring tests**

Table-driven tests, edge cases for parsers, regex coverage. I give it the function and ask for "tests that would fail if someone changed this behavior subtly." The output isn't great, but it's a strong starting point and I edit from there. Net gain: maybe 2x on test authoring speed.

## What wasted time

**Architecture decisions.** I tried it for "should I use a queue here or synchronous calls?" The answers were always reasonable-sounding and always generic. It doesn't know my latency budget, my team's ops capacity, or how often this path fires. I wasted a week leaning on it for a decision I should have just made with a whiteboard.

**Debugging production issues.** Paste the stack trace, get a confident wrong answer 60% of the time. The model has no access to my deploy history, config flags, or which commit actually shipped. I now treat AI debug suggestions as one hypothesis among several, not as a diagnosis.

**Refactoring large files.** Anything over ~300 lines, the model loses coherence. It'll rename half the variables and silently drop a branch. I keep refactors manual for anything substantial.

## My actual setup

Nothing exotic. I use inline completion in my editor for small completions, and a chat interface for larger tasks. I keep a personal prompt file — a markdown doc with patterns I've found that work, like "explain this function as if I'm reviewing a PR from a junior dev" or "list the assumptions this code makes that aren't validated." The file is about 80 lines. It took two months to stabilize.

One habit that mattered more than any tool: I write the interface or test signature first, by hand, then let the model fill in the body. That keeps me in the driver's seat on design and keeps the model in the implementation lane where it's actually good.

## The trade-off I haven't resolved

Speed vs. memory. I'm noticeably faster at producing code I didn't deeply think through. Six months later, when that code breaks, I'm slower to fix it because I never built the mental model. I've started forcing myself to write a short note — three sentences in the commit message or a comment — explaining *why* the implementation is shaped the way it is, every time AI wrote the bulk of it. It helps. It doesn't fully fix it.

## If you're starting out

Pick one workflow — probably boilerplate generation — and get good at reviewing the output. Don't try to automate everything at once. The failure mode isn't that AI writes bad code; it's that you stop reading carefully enough to notice. The skill that matters most isn't prompting. It's review discipline.
