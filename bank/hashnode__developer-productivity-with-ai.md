# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing Understanding)

I've been writing production software for about eight years, and for the last two I've used AI tools daily. My commit frequency hasn't changed. What changed is where my time goes — less boilerplate, more design decisions. That's the real productivity gain, and it took me a while to see it.

Here's what my actual workflow looks like, the tools I use, what I stopped doing, and the one trade-off I've accepted.

## The 40-Minute Rule I Set for Myself

Before any AI tool touches a task, I estimate it. If I think it'll take under forty minutes, I write it by hand. Above that, I reach for AI first.

The reason: small tasks are where you build context. Hand-writing a 30-line utility function keeps my mental model of the codebase current. Handing that to an AI saves five minutes but costs me familiarity that I'll need later when debugging something bigger.

Above forty minutes, the calculus flips. A database migration script, a test suite for a new endpoint, refactoring a module from callbacks to async/await — these are high-volume, low-creativity tasks where AI excels and my brain adds less value.

## My Actual Tool Stack

I use three tools, each for a different job:

**GitHub Copilot in VS Code** — inline completions. I keep it on for TypeScript and Python, off for Rust (the completions are unreliable enough to be distracting). My acceptance rate is around 35%. The key metric isn't acceptance rate though — it's how often I accept *and then modify*. That number is about 60%. The AI gives me a scaffold; I reshape it.

**Cursor for multi-file edits** — when I need to rename a concept across twelve files or extract a shared module, I use Cursor's composer. I write a precise prompt: "Extract the validation logic in `services/users.ts` and `services/orders.ts` into a new module `lib/validation.ts`, preserving all existing tests." Vague prompts produce vague diffs. Specific prompts produce reviewable diffs.

**Claude for architecture and debugging** — I paste the failing test, the relevant source, and my hypothesis. I ask it to find the flaw in my reasoning, not to fix the bug. This distinction matters. If I ask "fix this," I get a patch I don't understand. If I ask "where is my assumption wrong," I get a pointer I can verify.

## The Workflow That Actually Saves Time

For a typical feature — say, adding a new API endpoint with validation, persistence, and tests — here's my sequence:

1. **Write the interface first, by hand.** Function signatures, types, the shape of the response. This is design work. AI is bad at design because it doesn't know my system's constraints.

2. **Ask AI to implement the happy path.** I give it the interface and say "implement this. No error handling yet." I get back 80% of the code in seconds.

3. **Hand-write the error handling.** This is where bugs live. AI generates plausible-looking error handling that misses edge cases I know about because I've been burned by them before.

4. **Ask AI to write tests.** I review them ruthlessly. AI tests tend to test implementation, not behavior. I rewrite about half.

5. **Run everything.** Fix what breaks. This step hasn't changed.

Total time for a medium feature: roughly 90 minutes. Previously: about 3 hours. The 90 minutes I spend now is higher-quality time — more of it is decision-making, less is typing.

## What I Stopped Doing

I stopped asking AI to write commit messages. They're always too verbose and miss the "why." I stopped asking it to review my PRs — it catches style issues but misses logic bugs. I stopped using it for anything involving security-sensitive code (auth, token handling, crypto). The risk/reward isn't worth it, and I don't trust my own review of AI-generated security code enough.

## The Honest Trade-Off

Here's the limitation I live with: **I'm slower at code I haven't written.**

When I hand-write a module, I build a mental model. I know where the sharp edges are. When AI writes it, I review it, I test it, it passes — but six weeks later when a bug surfaces, I'm starting from scratch. I don't have the implicit knowledge of *why* that code is shaped that way.

My mitigation: I require myself to explain any AI-generated module in a comment block at the top before I merge it. If I can't explain it in three sentences, I rewrite it. This costs time. It's the trade-off I've accepted.

The productivity gain is real. The understanding cost is real. Pretending otherwise is how you end up with a codebase nobody — including you — can debug.

## The One Metric I Track

I measure one thing: time from "start feature branch" to "PR ready for review." Before AI: average 4.2 hours. After: 1.8 hours. That's the number I believe in. Everything else — lines of code, acceptance rates, prompt counts — is vanity.

If your number isn't moving, your AI usage is probably cargo-culting. You're accepting suggestions you don't understand to feel fast. Slow down, write more by hand, and the real gains show up.
