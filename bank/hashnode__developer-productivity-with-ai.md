# Developer productivity with AI

# How I Actually Use AI to Write Code Faster (Without Losing My Mind)

I've been writing code professionally for over a decade, and I resisted AI coding assistants for a long time. The demos always looked magic; the reality, when I finally tried them, was closer to a very fast junior developer who occasionally hallucinates APIs. After about a year of daily use, my stance has settled into something boring but useful: AI makes me measurably faster on roughly half my tasks, and measurably slower on the other half if I let it drive. This post is the playbook I wish I'd had when I started.

## Where it genuinely helps

Three categories, in order of payoff.

**1. Boilerplate and scaffolding.** New route handlers, CRUD endpoints, form validation schemas, migration files. I describe the shape once and let the model fill in the repetitive parts. On a typical Express + Zod + Prisma stack, a new feature that used to take me 45 minutes of typing now takes about 12 minutes of prompting and reviewing. The savings come from not typing, not from thinking — I still decide the data model and boundaries.

**2. Test generation from existing code.** I paste a function and ask for edge-case tests. The model is surprisingly good at the boring enumeration (empty arrays, null inputs, boundary values) and surprisingly bad at asserting meaningful behavior. I treat its output as a draft and rewrite the assertions. Still net positive: roughly 60% of the test code ships unchanged, 40% gets fixed.

**3. Explaining unfamiliar code.** When I inherit a module with no docs, I paste it and ask "what invariants does this function rely on?" The answers are often wrong in detail but right in direction, and they give me a map to verify against.

## Where it actively hurts

Two places I stopped using it.

**Architecture decisions.** Ask for a system design and you get a confident, plausible, slightly generic answer that papers over your actual constraints. I once asked for a caching strategy and got back a Redis recommendation that ignored my single-instance deployment and 50MB memory budget. The model optimizes for sounding right, not for being right about *your* system.

**Debugging concurrency bugs.** Race conditions, deadlocks, ordering issues. The model suggests fixes that make the code look cleaner while quietly removing the synchronization that was load-bearing. I've caused two regressions this way. Now I debug these by hand and use AI only to write the test that reproduces the bug.

## My actual workflow

1. **Write the spec in comments first.** Function signature, inputs, outputs, invariants. Then ask the model to implement. The spec is the prompt; without it, the output drifts.
2. **Generate in small chunks.** Never ask for a whole file. Ask for one function, review it, commit, repeat. Large generations are where hallucinations hide.
3. **Run the tests immediately.** Every generated snippet goes through the test suite before I read it deeply. Compilation and tests catch about 80% of the nonsense.
4. **Diff review, not vibe review.** I read the diff line by line. If I can't explain a line, I delete it and rewrite.
5. **Keep a "hallucination log."** A scratch file of APIs the model invented (e.g., `prisma.user.upsertMany` — doesn't exist). After a month you learn your model's favorite fabrications.

## A concrete example

Last week I needed a webhook endpoint that verifies HMAC signatures, deduplicates by event ID, and enqueues to a queue. My flow:

- Wrote the Zod schema and function signatures by hand (8 minutes).
- Prompted: "Implement `verifySignature` given this header and body. Use `crypto.timingSafeEqual`. Handle missing header by returning false." Got back correct code on first try (2 minutes).
- Prompted for the dedup logic with a Redis `SET NX` with TTL. Got back code using a nonexistent `redis.setNX` option name. Fixed manually (5 minutes).
- Wrote tests myself; used the model to expand edge cases. Added 4 cases I wouldn't have thought of (null body, malformed hex, replayed event ID).

Total: ~25 minutes. My estimate without AI: 50–60. The win wasn't speed of thinking; it was not typing the boring parts.

## Tools and settings

I've settled on a small stack:

- **Editor autocomplete** (Copilot-style): best for finishing lines and small completions. I keep it on but accept maybe 40% of suggestions.
- **Chat in a sidebar** (Claude or GPT-class): for multi-line generation and explanation. I paste code, never entire files.
- **Local model via Ollama** for sensitive code: slower, weaker, but nothing leaves the machine. Good for proprietary algorithms.
- **Context discipline**: I keep conversations under ~10 turns. After that, quality degrades and I start a new thread with a fresh summary.

One setting that mattered more than I expected: disabling "auto-accept" on inline suggestions. The friction of pressing Tab is what keeps me reading.

## The honest trade-off

AI shifts the bottleneck from *writing* code to *reviewing* code. That sounds like a pure win until you realize reviewing is cognitively harder than writing, because you're reconstructing someone else's (the model's) intent. On days when I'm tired, I accept suggestions I shouldn't, and I've merged subtle bugs because of it. My mitigation: no AI assistance on code that touches money, auth, or data deletion. Hand-written, reviewed by a human, full stop.

## A checklist I actually use

- [ ] Is this boilerplate, tests, or explanation? If no, write it by hand.
- [ ] Did I write the spec before prompting?
- [ ] Did I run tests before reading deeply?
- [ ] Can I explain every line in the diff?
- [ ] Does this touch auth, money, or deletion? If yes, no AI.

## Closing

AI is a power tool, not a replacement for judgment. The developers I know who get the most out of it aren't the ones who prompt the hardest — they're the ones who are most disciplined about what they refuse to delegate. The skill that matters now isn't typing speed; it's the ability to look at generated code and know, quickly, whether it's right.

If you've found a category where AI consistently helps or hurts that I missed, I'd genuinely like to hear it.
