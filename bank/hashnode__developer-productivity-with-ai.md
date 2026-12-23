# Developer productivity with AI

# How I Cut My Coding Time in Half Without Shipping Worse Code

I've been writing production code for over a decade, and for the last two years AI has become a permanent part of my daily workflow. Not as a replacement for thinking — as a multiplier for the boring parts. Here's exactly how I use it, what I measure, and where it bites back.

## The 80/20 Split I Actually Use

Roughly 80% of my AI usage falls into three buckets: boilerplate generation, test scaffolding, and reading code I didn't write. The remaining 20% is ad-hoc exploration — "what's the cleanest way to express this regex?" or "explain why this query plan chose a nested loop."

I do not use AI to architect systems. I do not let it make decisions about data models, caching strategy, or API contracts. Those are mine. The moment I tried delegating architecture, I spent longer reviewing and reverting than I would have spent writing it myself.

## My Daily Setup

I keep two tools open at all times:

- **GitHub Copilot** inside my editor for inline completions
- **A chat interface** (Claude or ChatGPT) in a side panel for longer conversations

Copilot handles the micro-work: completing a function signature I've already named, filling in a switch statement's missing cases, writing a repetitive mapping between two objects. The chat handles the macro-work: "here's a 200-line file, find the three places where I'm leaking resources."

I tried using only one tool for a month. It didn't work. Inline completion is terrible at multi-file reasoning, and chat is terrible at knowing which line I'm currently typing. They serve different loops.

## The Workflow That Actually Saves Time

Here's a concrete example from last week — a task that used to take me three hours now takes ninety minutes.

I needed to add a CSV export endpoint to an existing reporting API. Old flow: read the codebase for an hour to understand the data flow, write the endpoint, write tests, fix the three edge cases I missed, review.

New flow:

1. **Read first, ask second.** I spent 20 minutes reading the relevant modules myself. Then I pasted the key files into chat and asked: "What's the cleanest integration point for a new export endpoint, and what assumptions would I be making?" The AI's answer was mostly right but missed a caching layer I'd forgotten existed. I corrected it. Good — that correction is the part where my judgment matters.
2. **Scaffold, don't generate.** I wrote the endpoint signature and the first 10 lines by hand. Then I let Copilot complete the rest. Because I'd established the pattern, the completions were accurate 8 out of 10 times.
3. **Tests before trust.** I asked chat to generate edge-case tests: empty dataset, single row, Unicode in filenames, malformed date ranges. It produced 14 tests. Six were genuinely useful and uncovered two real bugs. The other eight were duplicates of existing coverage. I kept the six.
4. **Review the diff like a stranger's PR.** I read every line Copilot wrote as if a junior dev submitted it. Found one place where it had invented a method name that didn't exist. Caught it before CI did.

Total: 90 minutes. The 3 hours I saved went to reviewing a teammate's architecture PR — the kind of work AI can't do.

## Numbers I Track

I keep a simple log: task type, estimated time without AI, actual time with AI, and whether I introduced a bug that escaped to review.

Over roughly 200 logged tasks:

- Boilerplate and CRUD endpoints: **~55% faster**, near-zero bug rate
- Test writing: **~40% faster**, but I catch ~15% of generated tests being redundant or wrong
- Debugging unfamiliar code: **~30% faster**, mostly because AI explains stack traces I'd otherwise Google
- Refactoring: **~10% faster**, and this is where I'm most cautious

The refactoring number is low because I only accept AI-suggested refactors when I can explain why the new version is better. "It looks cleaner" is not a reason.

## The Honest Limitation

Here's the trade-off I've accepted: **AI makes me faster at producing code and slower at understanding it.**

When I write a function by hand, I understand its failure modes. When I accept a completion, I understand the happy path. Three weeks ago I shipped a bug where Copilot had silently changed a `>=` to `>` in a pagination check. It passed my mental review because the code looked familiar. It failed in production for users on the last page.

My fix: I now require myself to explain, in one sentence, why each accepted completion is correct. If I can't, I rewrite it by hand. This costs maybe 2 minutes per function. It has prevented two similar bugs since.

## Rules I've Set for Myself

1. No AI on code I don't understand. If I can't read it, I can't review it, and if I can't review it, it doesn't ship.
2. AI suggestions get treated as PRs from a stranger. Same bar, same scrutiny.
3. Architecture decisions stay human. Always.
4. Every accepted completion gets a one-sentence justification, even if only in my head.
5. I block AI when I'm tired. My worst bugs have all come after 9pm with AI assistance.

## What I'd Tell a Skeptical Colleague

The skeptics on my team said AI would make us lazy. They were half right. It *can* make you lazy — if you let it. The developers I see struggling with AI are the ones who treat it as an answer engine instead of a drafting tool.

The ones who benefit treat it like a very fast junior developer: eager, prolific, occasionally wrong, and in need of constant supervision. You wouldn't ship a junior's code unreviewed. Don't ship the AI's either.

The productivity gain isn't in the code you write. It's in the code you *don't* have to think about, which frees your attention for the parts that actually matter — design, edge cases, and the three bugs hiding in the logic your AI confidently generated.
