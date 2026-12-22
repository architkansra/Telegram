# Developer productivity with AI

# How I Cut My Coding Time in Half Without Losing Code Quality

I used to spend 40 hours a week writing code. Now I spend about 22. The other 18 hours go to architecture decisions, code reviews, and the kind of deep thinking that AI still can't do for me.

Here's the exact workflow that got me there.

## The Setup That Actually Works

**Primary tools I use daily:**
- **Cursor** (not VS Code + Copilot) — the inline editing and multi-file context make refactoring 3x faster
- **Claude 3.5 Sonnet** via API for complex reasoning tasks — $20/month, worth every penny
- **GitHub Copilot Chat** for quick boilerplate and test generation — included with my org seat

**What I turned off:** Copilot autocomplete. It creates more noise than signal when I'm in flow state. I invoke AI explicitly with `Cmd+K` (Cursor) or `Cmd+I` (Copilot Chat).

## My Actual Daily Workflow

### Morning: Spec → Scaffold (15 minutes max)

I write a one-paragraph spec in a markdown file:

```markdown
## Feature: User Export API
- Endpoint: GET /api/v1/users/export
- Query params: format (csv|json), date_from, date_to, status
- Returns: streaming response, max 100k records
- Auth: requires admin role
- Rate limit: 5 req/min per IP
```

Then I hit `Cmd+K` in Cursor: "Generate the Express route, service layer, and validator for this spec. Use our existing patterns in src/routes/users.ts and src/services/userService.ts."

Cursor reads my codebase context and produces 80% working code. I fix the remaining 20% — usually edge cases around date parsing and streaming response headers.

**Time saved:** ~45 minutes of boilerplate per feature.

### Midday: Refactor With Confidence (30-60 minutes)

This is where the real leverage lives. I highlight a 200-line service file and prompt:

> "This file has grown organically. Extract pure functions into a utils module. Add JSDoc types. Keep the public API identical. Run the existing tests after."

Cursor makes the edits across 3-4 files. I run `npm test` — if green, I commit. If red, I paste the error back: "Test failing at line 47: expected X got Y. Fix without changing test expectations."

**Critical rule:** I never accept a refactor without running tests. AI hallucinates type signatures about 15% of the time in my codebase.

### Afternoon: Debugging Partner (variable)

When I hit a weird bug — race condition in WebSocket reconnection, memory leak in PDF generation — I paste the relevant files + logs into Claude:

> "Here's the WebSocket manager (120 lines), the reconnection logic, and the error stack trace. The issue: clients reconnect but miss messages sent during the 2-3 second gap. Current code uses a simple array buffer. Propose a fix that guarantees delivery without unbounded memory growth."

Claude gives me 3 approaches with trade-offs. I pick one, implement it, add a stress test.

**Time saved:** 2-4 hours of head-scratching per nasty bug.

## The Numbers After 6 Months

| Metric | Before | After |
|--------|--------|-------|
| Feature cycle (spec → PR) | 4-6 hours | 1.5-2.5 hours |
| Bug fix time (medium complexity) | 2-4 hours | 45-90 minutes |
| Test coverage | 68% | 87% |
| Code review iterations | 3-4 | 1-2 |
| Mental fatigue (subjective) | High | Low |

Test coverage went up because AI writes tests *first* when I ask: "Write failing tests for the export feature, then make them pass." I review every test — AI writes brittle assertions about implementation details instead of behavior about 30% of the time.

## The Honest Trade-off

**I've lost some muscle memory for framework APIs.**

Six months ago, I could write an Express middleware chain from memory. Now I tab-complete through Cursor's suggestions. When the AI is wrong (wrong middleware signature, deprecated method), I catch it — but I'm slower *without* the tool than I used to be.

This matters when:
- Working offline (flights, secure environments)
- Interviewing (no AI allowed)
- Debugging minified production bundles where AI context fails

**Mitigation:** Once a month, I spend a Saturday building a small tool *without* AI. Just me, MDN, and the terminal. Keeps the fundamentals sharp.

## What I Don't Use AI For

- **Architecture decisions** — choosing between event-driven vs. synchronous, database schema design, service boundaries
- **Security reviews** — I audit auth flows, encryption, and PII handling myself
- **Performance profiling** — AI can't see your production flame graphs
- **Team dynamics** — code review tone, mentoring, prioritization conversations

## If You're Starting Today

1. **Pick one tool** and learn its keyboard shortcuts cold. Switching contexts kills flow.
2. **Build a prompt library** — save your best prompts as snippets. Mine includes: "Add structured logging with correlation IDs," "Generate OpenAPI spec from this route," "Write property-based tests for this parser."
3. **Set a budget** — $50/month max on AI tools. Diminishing returns kick in hard after that.
4. **Measure something** — track cycle time, not "lines of code generated." Lines of code is a cost metric, not a value metric.

## The Bottom Line

AI didn't make me a better engineer. It removed the drudgery that prevented me from doing my best engineering work.

The 18 hours I reclaimed? They go to the hard problems: reducing coupling between services, designing APIs that won't need v2 in six months, mentoring the junior dev who's struggling with async control flow.

That's the work that ships product. The rest is just typing.
