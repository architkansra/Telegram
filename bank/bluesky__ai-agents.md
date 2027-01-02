# AI agents

# What I Actually Use AI Agents For (And What I Don't)

I've been running a small fleet of agents for six months. Here's the honest breakdown.

## What Works

**Code review agent** — Catches 40% of my bugs before PR. Uses a custom prompt with my team's style guide, runs on every push via GitHub Actions. Costs ~$12/month in API calls. The key: I fed it 50 real PRs with my comments so it learned *how* I review, not just what to flag.

**Research agent** — Drops a 2-page brief on any topic in 90 seconds. I give it: "Compare PostgreSQL vs. CockroachDB for multi-region writes, focus on latency consistency and operational burden." It hits 5-7 sources, cites each claim, flags where sources disagree. Saves me 3-4 hours per decision.

**Email triage** — Labels, drafts replies for 80% of inbound. I review the drafts, hit send. The 20% it gets wrong are usually tone issues — too formal for a quick "thanks," too casual for a vendor negotiation.

## What Doesn't

**Debugging production incidents** — Tried it. The agent hallucinates root causes 30% of the time because it lacks real-time observability context. I still need to open Datadog, trace the request, read the logs myself. The agent can *summarize* what I found after, but it can't find it.

**Creative work** — Asked it to write a landing page. Got competent, forgettable copy. The hook, the voice, the specific customer pain point — that's still me.

## The Trade-off

Agents multiply *execution*, not *judgment*. They're interns who never sleep but need constant supervision. The time I save on research and boilerplate gets spent reviewing their output and tightening prompts.

Worth it? For me, yes — about 10 hours/week back. But I'd never hand one a production database migration unsupervised.
