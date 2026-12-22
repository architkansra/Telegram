# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Last year I made $67,000 freelancing as a backend developer. About $27,000 of that came from work where AI agents handled the first draft—sometimes the second and third drafts too. Here's the system that actually works, the tools I pay for, and where it still falls short.

## The Setup That Costs Me $89/Month

I run three agents in parallel, each with a specific role:

**Agent 1: Spec Writer (Claude Opus via API)**
- Input: Raw client messages, Loom transcripts, messy Notion pages
- Output: Structured technical specs with acceptance criteria, edge cases, and test scenarios
- Cost: ~$35/month in API calls

**Agent 2: Code Generator (GPT-4o + Cursor)**
- Input: Specs from Agent 1, existing codebase context (I feed it the relevant 5-8 files via Cursor's @mention)
- Output: Working PRs with passing tests
- Cost: $20/month Cursor Pro + ~$25/month API

**Agent 3: Reviewer (Claude Sonnet 3.5)**
- Input: The PR diff, the original spec, our team's style guide (a 200-line markdown file)
- Output: Line-by-line review comments—security issues, performance concerns, style violations
- Cost: ~$9/month API

Total: $89/month. I recover that on the first billable hour.

## The Workflow That Keeps Clients Happy

**Monday morning, 9:15 AM.** New project lands: "We need a webhook handler for Stripe subscriptions with idempotency, retry logic, and a dashboard to view failed events."

Old me: 3 hours reading Stripe docs, 2 hours scaffolding, 4 hours implementing, 2 hours testing, 1 hour writing deployment notes. ~12 hours.

New me:

1. **Dump context into Agent 1** (2 minutes). I paste the client's Slack messages, the Notion page with half-written requirements, and a Loom transcript. Agent 1 spits back a 180-line spec document with 12 acceptance criteria, 4 edge cases I hadn't considered (webhook signature verification timing attacks, duplicate event handling during Stripe retries, dashboard pagination for 10k+ failed events), and a test plan.

2. **Review the spec** (15 minutes). I catch two wrong assumptions: the client uses Stripe Connect, not standard Stripe, and they need the dashboard in their existing React admin panel, not a standalone app. I update the spec and re-run Agent 1. Fixed.

3. **Feed spec + codebase to Agent 2** (3 minutes). I @mention the existing webhook router, the Stripe client wrapper, the auth middleware, and the admin panel's component library. Agent 2 generates a PR with 4 files: the handler, the idempotency key store (Redis), the retry queue (BullMQ), and the dashboard components.

4. **Run Agent 3 review** (automatic, 45 seconds). It catches a SQL injection risk in the dashboard's filter parameter, a missing index on the idempotency key column, and that I'm using `any` types in three places. I fix all three in 10 minutes.

5. **Manual integration testing** (45 minutes). This is the part I still do. Spin up Stripe CLI, trigger real webhook events, verify the dashboard shows them, test the retry button, confirm idempotency works when I spam the same event 50 times.

**Total: ~2.5 hours.** Client gets the PR by 11:30 AM with a note: "Ready for your review—tests pass, deployed to staging at [link]."

## What I Actually Pay For (And What I Don't)

| Tool | Monthly Cost | What It Replaces |
|------|-------------|------------------|
| Cursor Pro | $20 | 6-8 hours of boilerplate/scaffolding |
| Claude API (Opus + Sonnet) | ~$44 | 15-20 hours of spec writing + code review |
| GPT-4o API | ~$25 | 10-12 hours of first-draft implementation |
| **Total** | **$89** | **~35 hours/month** |

At my $125/hour rate, that's $4,375 of billable time recovered for $89. The math is obscene.

But I don't pay for:
- **Copilot** ($10/month) — Cursor's inline edit (Cmd+K) is better for my workflow
- **Devin/Cursor Agent/other "autonomous" tools** — They get stuck on environment setup, dependency conflicts, and the weird legacy code patterns every client codebase has
- **Local models** — Tried Llama 3.1 70B on a 4090. Great for chat, fails at multi-file refactors across 200+ file codebases

## The One Trade-Off I Won't Sugarcoat

**I've lost the ability to estimate accurately.**

When I wrote every line myself, I knew: "This webhook handler is 8 hours." Now? The agents might nail it in 90 minutes, or they might hallucinate a Redis connection pool that doesn't exist in the client's infrastructure, sending me down a 3-hour debugging rabbit hole. The variance is massive.

Last month I quoted a project at 20 hours based on "agents will handle the CRUD." The agents generated beautiful CRUD. But the client's PostgreSQL had a 12-year-old trigger system that cascaded deletes in ways the agents couldn't see from the schema alone. I spent 14 hours untangling that. Project took 34 hours. I ate the 14-hour overage.

**My rule now:** I quote based on *my* manual time, not agent time. If agents save me hours, that's margin—not a lower quote. Clients don't pay for my tools; they pay for outcomes. But I have to be honest with myself: the estimation muscle has atrophied.

## What Still Requires Me

- **Architecture decisions** — "Should this be a separate service or a module?" Agents argue both sides convincingly. I decide.
- **Client communication** — Explaining *why* we chose BullMQ over pg-boss, translating technical risk into business language, saying "no" to scope creep
- **Debugging production incidents** — At 2 AM when the webhook handler deadlocks, no agent has the full context of the last 6 deploys
- **Legacy code archaeology** — The
