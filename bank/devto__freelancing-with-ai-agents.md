# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I resisted this for a long time. The pitch always sounded like "let AI do your job while you sip margaritas." Reality is messier. But after six months of trial and error, a small fleet of agents now handles roughly 40% of my billable hours—mostly the parts clients don't want to pay premium rates for anyway.

Here's the actual setup, what broke, and where I still draw the line.

## The Stack That Actually Works

**Primary agent: Cursor** (not Copilot). The difference matters. Cursor's composer mode lets me hand off entire features—"build a Stripe webhook handler with idempotency keys and retry logic"—and it produces working code about 80% of the time. The other 20% requires me to step in and fix type errors or logic gaps.

**Secondary: Claude Code** for the messy stuff. Refactoring a 2,000-line legacy Express route into modular controllers? Claude handles the structural surgery while I review diffs. It's slower than Cursor for greenfield work but better at understanding existing context.

**Tertiary: A custom n8n workflow** that watches my GitHub repos. When I push to `main`, it:
1. Runs the test suite
2. Generates a changelog from commit messages
3. Updates the client-facing Notion dashboard
4. Sends a Slack summary to the project channel

This alone saves me 3–4 hours per week per active client.

## The Workflow That Stuck

**Monday planning (30 minutes, me):** I break the sprint into "agent-ready" and "human-required" tickets. Rule of thumb: if I can write a clear acceptance criteria in 2–3 sentences, an agent can attempt it. If it requires product judgment, API design decisions, or client communication, I keep it.

**Tuesday–Thursday (agent execution):** I spin up 2–3 Cursor composer sessions in parallel. Each gets a ticket, the relevant file context, and a 15-minute timeout. I review PRs as they land. Most need 1–2 rounds of "fix the TypeScript errors" or "the test expects X but you returned Y."

**Friday (integration & cleanup):** I merge, run the full suite manually, handle the inevitable merge conflicts from parallel agent work, and prep next week's tickets.

## Concrete Numbers From My Last Three Projects

| Project Type | Agent Hours | Human Hours | Billable Rate | Effective Rate* |
|--------------|-------------|-------------|---------------|-----------------|
| React dashboard (3 weeks) | 42 | 28 | $150/hr | $214/hr |
| Node API + PostgreSQL (4 weeks) | 56 | 34 | $175/hr | $241/hr |
| Shopify app migration (2 weeks) | 31 | 19 | $200/hr | $263/hr |

*Effective rate = (total billable) / (human hours only). Clients pay the same; I keep the delta.

The Shopify migration is the outlier—agents struggle with Shopify's opaque Liquid templating and undocumented Admin API quirks. I ended up writing 60% of that myself.

## Where Agents Still Fail Me

**1. Architecture decisions.** Ask an agent "should this be a monolith or microservices?" and you'll get a blog post, not a decision. I still own the system design.

**2. Client-facing communication.** I tried having Claude draft status updates. It sounded like a LinkedIn thought-leadership post. Clients pay for my judgment, not polished corporate speak.

**3. Debugging production incidents.** When the payment webhook fails at 2 AM, the agent doesn't have the logs, the context, or the authority to escalate. That's on me.

**4. The "last 20%" problem.** Agents get you to a working prototype fast. Making it production-ready—error boundaries, observability, edge cases, documentation—still takes human time. I budget 1.5x the agent estimate for hardening.

## The Trade-Off No One Mentions

**Context switching tax.** Running 3 parallel agent sessions means I'm reviewing 3 different codebases simultaneously. My mental model fractures. I've started blocking 90-minute "review windows" instead of checking PRs continuously. The throughput drops slightly, but my code quality reviews improve measurably.

## What I'd Tell My Past Self

Start with one repetitive task. For me it was: "generate TypeScript interfaces from JSON API responses." Built a small Cursor snippet, saved 20 minutes per endpoint. Then "write unit tests for this service." Then "refactor this component to use React Query."

Compound the wins. Don't try to replace yourself—replace the parts that don't compound.

---

*Currently taking 2–3 month engagements. Stack: React/Next.js, Node/TypeScript, PostgreSQL, AWS. [Email me](mailto:you@example.com) if you have a project where the boring parts are eating your margin.*
