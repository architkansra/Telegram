# Freelancing with AI agents

# How I Use AI Agents to Handle the Parts of Freelancing I Hate

I've been freelancing for seven years. The first five were me doing everything: prospecting, proposals, project management, invoicing, chasing payments, writing code, writing docs, writing emails. The last two have been different.

I didn't hire a virtual assistant. I built a small fleet of AI agents that handle the administrative drag. Here's what that actually looks like, what it costs, and where it still falls short.

## The Stack I Actually Use

**Prospecting agent** — A Python script that scrapes Upwork, Toptal, and a few niche job boards every morning at 6 AM. It filters for: budget > $3k, timeline > 4 weeks, tech stack matching my profile (React, Node, Postgres, AWS). It scores each lead 1–10 based on description clarity, client history, and keyword matches. Anything above 7 gets dropped into a Notion database with a draft cover letter. I review 15–20 leads in ten minutes over coffee instead of spending an hour scrolling.

Cost: ~$12/month in API calls (GPT-4o-mini for scoring, GPT-4o for cover letters). Runs on a $5 DigitalOcean droplet.

**Proposal generator** — Not a template. A multi-step agent: it reads the job post, pulls my relevant case studies from a local JSON file, checks the client's public repo or website if linked, then writes a proposal that references their specific constraints. I still edit every one — usually changing 20–30% — but the blank-page problem is gone.

Time saved: ~45 minutes per proposal. Win rate went from 18% to 31% over six months. Could be correlation, but the proposals are objectively more specific.

**Project manager** — This one surprised me. I fed it my Notion project template (milestones, deliverables, check-in cadence). When a contract starts, it creates the workspace, sets up recurring tasks, drafts the kickoff agenda, and schedules the first three check-ins on my Calendly. It also watches the repo: if a PR sits unmerged for 48 hours, it pings me in Slack with context (author, files changed, linked issue).

Limitation: it can't negotiate scope creep. I tried. It hallucinates compromise language that sounds reasonable but commits me to work I didn't quote. I have to handle those conversations myself.

**Invoice chaser** — Simple but effective. Connects to Stripe and my bank via Plaid (read-only). If an invoice hits net-15 unpaid, it sends a polite nudge from my email alias. Net-30: firmer tone, CCs the contract PDF. Net-45: drafts a formal demand letter I review before sending. Has collected ~$47k I would've forgotten to follow up on.

Cost: ~$8/month in API + $0.50 per Plaid verification.

**Documentation writer** — After I merge a feature branch, this agent reads the diff, the linked Linear ticket, and the existing docs in `/docs`. It drafts a changelog entry and updates the relevant API reference pages. I accept ~60% of its edits outright. The other 40% need me to add "why" context it can't infer from code alone.

## The Honest Trade-off

**Context switching is the real cost.**

Each agent needs maintenance. The prospecting agent broke when Upwork changed their HTML structure. The proposal generator started hallucinating tech stacks I don't use after a model update. The invoice chaser double-sent nudges because of a webhook retry bug. I spend 3–4 hours a month debugging and prompt-tuning.

If you bill $150/hr, that's $450–600/month in unbillable time. The agents save me ~25 hours/month. Net positive, but not "set and forget."

Also: clients notice when proposals feel *too* polished. One prospect replied, "This reads like AI wrote it — are you actually going to do the work?" I now intentionally leave one rough sentence or a minor typo in the first paragraph. Feels dishonest, but it works.

## What I Won't Automate

- Initial discovery calls. The nuance of "what they asked for" vs "what they need" pays my rate.
- Architecture decisions. Agents suggest patterns; I own the consequences.
- Firing clients. Tried once. The agent's termination email was legally sound but relationally tone-deaf. Burned a referral source.

## Starting Point If You Want This

Don't build all five. Pick **one** pain point that:
- Happens weekly or more
- Follows a pattern you can describe in steps
- Has clear success/failure criteria

For me it was proposals. I built that agent first, used it for three months, then added the next.

The prospecting agent is just a cron job + CSS selectors + a scoring prompt. The proposal generator is a 200-line LangChain chain with a few-shot prompt. Nothing here requires LangGraph or AutoGen or any "agent framework" — those add abstraction layers that make debugging harder.

Plain Python, structured prompts, and a place to store state (I use SQLite, then Notion for human review). That's the whole stack.

---

**One number to anchor expectations:** My effective hourly rate (billable revenue / total hours including agent maintenance) went from $142 to $187 in the first year. Not life-changing. But I took three weeks off last summer and the agents kept the pipeline full. That part matters.
