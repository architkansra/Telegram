# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing My Mind)

I've been writing code professionally for about a decade, and for most of that time my productivity gains came from boring sources: better test coverage, faster CI, a good keyboard shortcut memory. AI tooling changed that. Not dramatically overnight — more like a slow accumulation of saved keystrokes that compounds into real hours.

Here's what actually works in my day-to-day, what I tried that didn't, and the one trade-off I keep wrestling with.

## The Setup I Settled On

I tried three configurations before landing somewhere stable:

- **Cursor** as my primary editor, with **Claude Sonnet** as the default chat model and **GPT-4o** swapped in for quick completions.
- **GitHub Copilot** running inside VS Code for the rare moments I'm not in Cursor (mostly reviewing PRs in the GitHub web UI, where inline suggestions still help).
- A local **Ollama** instance running `qwen2.5-coder:7b` for anything involving private client code that can't leave my machine.

That split took me about two weeks of fiddling to settle. The temptation is to chase every new tool; I forced myself to pick one primary editor and one chat model and stick with them for a month before evaluating.

## Where It Genuinely Saves Time

**1. Reading unfamiliar codebases.** This is the biggest win, and it's underrated. When I join a new repo, I point the AI at the entry point and ask: "Trace the request lifecycle for a POST to `/api/orders`. List every file touched and what each one does." I used to spend half a day grepping. Now it takes twenty minutes, and I verify the answer by clicking through the files it names. The verification step matters — it's wrong about 15% of the time on indirect imports — but even with correction, it's 3x faster.

**2. Tests I would never have written.** I have a rule: every function I touch gets at least one happy-path and one edge-case test. Before AI, that rule cost me real time and I quietly broke it on Fridays. Now I paste the function, ask for tests in the repo's existing style, and spend my time reviewing rather than typing. My coverage went from ~62% to ~78% on the service I own. The tests aren't always good — they sometimes assert implementation details — but I catch that in review.

**3. Mechanical refactors.** Renaming a field across a monorepo, converting callbacks to async/await, migrating from `moment` to `date-fns`. These are exactly the tasks where a human makes typos and an AI doesn't, but where you still need a human to confirm nothing semantic changed. I do these in batches: generate the diff, run the test suite, spot-check three call sites.

**4. Drafting PR descriptions and commit messages.** Low value individually, but I write 8–12 commits a day. AI-generated summaries from the diff save me roughly 20 minutes daily, and they're better than what I'd write tired.

## What I Stopped Using It For

**Architecture decisions.** I tried asking "should I split this service into two?" and got confident, plausible, wrong answers. The model doesn't know my team's on-call rotation, deploy cadence, or the fact that we tried splitting it two years ago and reverted. I now use AI to *explore* options — "list three ways to structure this, with trade-offs" — but the decision is mine.

**Debugging concurrency issues.** Race conditions, deadlocks, the classic "works on my machine" timing bugs. The model will confidently suggest adding a lock where the real problem is a missing await. I lost half a day to this once. Now I reach for logging and `git bisect` first.

**Writing the first line of a new feature.** If I let AI scaffold the whole thing, I end up with code that *looks* right but that I don't own mentally. I write the core logic by hand, then use AI to fill in validation, error handling, and tests around it.

## My Actual Workflow (A Concrete Example)

Take a typical ticket: "Add rate limiting to the `/export` endpoint."

1. I read the existing middleware stack myself — five minutes, no AI.
2. I open chat and paste the relevant route file + the auth middleware. Prompt: "I need to add per-user rate limiting. Show me the smallest change that reuses existing patterns. Don't add new dependencies."
3. I get back a diff. I read every line. Usually I accept ~70% and modify the rest.
4. I ask for tests: "Write integration tests for: under limit, at limit, over limit, different users don't share buckets."
5. I run them. They fail on the "at limit" boundary because the model used `>` where it should have used `>=`. I fix it.
6. Total time: ~45 minutes. Previously: ~2 hours.

That's the honest shape of it. Not magic — just faster typing with a junior reviewer attached.

## The Limitation I Keep Coming Back To

The failure mode isn't that AI writes bad code. It's that it writes *plausible* code. The bugs I've introduced with AI assistance are almost never syntax errors — they're logic errors that pass review because they read correctly. My worst one: an AI-generated retry loop that retried on `4xx` errors, turning a validation failure into a 90-second hang. It shipped because the test the AI wrote also had the bug.

My countermeasure is procedural, not clever: every AI-touched function gets a test I wrote myself, not one the AI wrote. It costs me five minutes per function. It has caught three real bugs in the last quarter. I'd rather lose the five minutes than explain a production incident.

## If You're Starting Today

Don't adopt everything at once. Pick one high-friction task — for me it was reading unfamiliar code — and use
