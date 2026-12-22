# Developer productivity with AI

# How I Cut My Coding Time in Half with AI (And Where It Still Fails Me)

I used to spend 40 hours a week writing code. Now I spend about 22. The other 18 go to architecture decisions, code review, and fixing the subtle bugs AI introduces when I'm not paying attention.

Here's the actual workflow that got me there.

## The Setup That Matters

I use **Cursor** as my daily driver with **Claude 3.5 Sonnet** as the default model. I tried Copilot, Codeium, and Continue.dev — Cursor's composer mode (Cmd+I) lets me edit multiple files in one context window, which changed everything for refactoring.

My `.cursorrules` file is 84 lines. The three rules that actually matter:

```
- Never generate code without existing tests passing first
- Prefer explicit types over inference in public APIs
- Ask before adding new dependencies
```

Without these, the AI drifts into "helpful" patterns that don't match my codebase conventions.

## My Actual Loop

**1. Spec first, generate second**

I write a `SPEC.md` for any feature over ~50 lines. Example from last month — a webhook retry system with exponential backoff:

```markdown
## Webhook Retry Spec
- Max 3 retries, base delay 2s, max delay 60s
- Jitter: ±25% of calculated delay
- Idempotency key required on initial request
- Dead letter queue after final failure
- Metrics: retry_count, final_status, latency_ms
```

I paste this into Composer with: "Implement this in `services/webhook-retry.ts` following existing patterns in `services/`." The first pass is usually 80% correct.

**2. Test-driven correction**

I don't trust the first pass. I write the failing tests *before* looking at the implementation:

```typescript
// webhook-retry.test.ts
it('respects max delay cap with jitter', async () => {
  const delays = [];
  for (let i = 0; i < 100; i++) {
    delays.push(calculateDelay(3, 2000, 60000)); // attempt 3
  }
  expect(Math.max(...delays)).toBeLessThanOrEqual(60000 * 1.25);
});
```

Running tests (`npm test -- --watch`) catches the hallucinated math functions, wrong import paths, and the time it invented a `RetryConfig` interface that doesn't exist.

**3. Surgical fixes via chat**

Instead of regenerating, I highlight the broken function and ask: "The jitter calculation exceeds maxDelay at attempt 3. Fix it in place." This preserves the 80% that works.

**4. Manual review for the last 20%**

I read every generated line. The AI consistently misses:
- Race conditions in distributed systems
- Memory leaks in long-running processes
- Error messages that leak internal state to clients

## Concrete Time Savings

| Task | Before AI | With AI | Notes |
|------|-----------|---------|-------|
| Boilerplate CRUD endpoint | 45 min | 8 min | Including tests |
| Database migration + types | 30 min | 6 min | Prisma + Zod schemas |
| Refactor 5-file module | 2.5 hrs | 45 min | Composer multi-edit |
| Debug mystery TypeScript error | 20 min | 5 min | "Explain this error" in chat |
| Write comprehensive README | 60 min | 12 min | Still needs my voice |

The 18 hours saved don't disappear — they shift to higher-leverage work: talking to product, designing the next module, mentoring.

## The Trade-off I Didn't Expect

**My debugging muscle atrophied.**

Six months ago, I'd trace a race condition through logs, add strategic `console.log` statements, reproduce locally, fix. Now I paste the error into chat, get a plausible fix, apply it, move on. When the AI *can't* solve it (about 1 in 15 hard bugs), I'm slower than I used to be because I've lost the habit of systematic investigation.

I now schedule one "no-AI Friday" per month — pick a gnarly bug, solve it with only `git bisect`, logs, and the debugger. Keeps the skill sharp.

## What I Won't Delegate

- **Database schema changes** — AI doesn't understand my migration history or rollback strategy
- **Auth/authorization logic** — One subtle bug = security incident
- **Public API contracts** — Breaking changes cost downstream teams days
- **Performance-critical hot paths** — AI optimizes for readability, not cache locality

## Tools Worth the Money

- **Cursor Pro** ($20/mo) — Composer alone justifies it
- **Raycast AI** ($8/mo) — Quick questions without leaving keyboard
- **GitHub Copilot Chat** (included) — Decent fallback when Cursor hits rate limits

Skip: Local LLMs (too slow for flow), expensive API keys (diminishing returns past Sonnet), "AI code review" bots (noisy, low signal).

## The Metric I Track

`git log --oneline --since="4 weeks ago" --author="me" | wc -l`

My commit count dropped from ~180/month to ~95. But lines changed per commit went from ~40 to ~180. Fewer, larger, more coherent changes. That's the real productivity signal.

---

*If you try this: start with one repo, one feature branch, one SPEC.md. Don't migrate your whole workflow at once. The friction of learning the tooling exceeds the savings for the first two weeks.*
