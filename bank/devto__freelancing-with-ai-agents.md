# Freelancing with AI agents

# Freelancing with AI Agents: What I Actually Charge and How It Works

I sell fixed-scope packages, not hours. That single decision is the reason the work pays. When an agent can compress a three-week deliverable into four days, billing by the hour turns my own tooling into a pay cut.

## What I Sell

Three packages, priced before any tool is opened:

- **Research sprint — $800.** A structured brief, 15–25 sources, a comparison table, and a one-page recommendation. Agent handles retrieval and first-pass synthesis; I verify claims and write the recommendation.
- **Data pipeline build — $1,500.** Ingest, clean, validate, and load a client's messy CSV/JSON exports into a queryable store, with a short runbook. Agent writes the scaffolding and tests; I own schema decisions and edge cases.
- **Automated QA review — $600.** A checklist-driven pass over a staging site or API: broken links, form validation, auth flows, responsive regressions. Agent executes; I triage and write the report.

Every package has a written scope, a fixed revision count (two), and a kill clause if inputs aren't delivered by the agreed date. No open-ended retainers.

## The Stack

Nothing exotic. Boring tools that fail predictably:

- **Claude Code** for scaffolding, refactors, and long-context review of client repos.
- **Cursor** for interactive edits where I want to see diffs line by line.
- **n8n** for the glue: webhooks, scheduled pulls, Slack/Notion routing.
- **Playwright** for the QA package and any browser automation.
- **LangGraph** only when a workflow needs explicit branching and retry logic; otherwise a plain script.

I keep one model pinned per task type for a full quarter before swapping. Chasing the newest model every week is how you lose a weekend to a regression you can't reproduce.

## The Workflow

1. **Intake form, not a call.** Ten questions: goal, inputs, success metric, deadline, constraints, who approves. If a client won't fill it out, I decline. Vague intake is where fixed-price work dies.
2. **Scope lock in writing.** One page. What's in, what's out, what counts as a revision versus a new request.
3. **Agent first pass.** I give the agent the intake, the inputs, and a checklist. It produces a draft I never ship unedited.
4. **My pass.** I check every number, every citation, every selector. This is the billable judgment the client is actually buying.
5. **Client review.** Two rounds included. Comments come back as a single consolidated list, not a drip of emails.
6. **Handoff.** Files, runbook, a 15-minute recorded walkthrough. Then I'm done unless they buy another package.

## How I Talk About the AI Part

I tell clients upfront that agents do the heavy lifting. Hiding it is a liability: the first time a draft contains a hallucinated citation, the trust is gone and I look dishonest instead of careless. What I sell is judgment, taste, and accountability. The agent is a junior I supervise, not a replacement for me.

Pricing is fixed for exactly this reason. If I billed hourly, faster agents would directly reduce my income, which would create an incentive to slow down or skip review. Fixed price aligns my incentive with quality: I profit from being fast *and* correct.

## The Honest Limitation

Agents are unreliable on domain-specific constraints that live in a client's head, not in their docs. A pipeline that passes every test can still violate an unwritten rule like "never combine rows from the EU export with the US export." I now collect those rules explicitly in the intake as a "landmines" list, and anything on that list is reviewed by me twice. Even so, I've had one deliverable where a subtle constraint surfaced only after handoff and cost me a free revision. The technology is fast; the client's actual requirements are still the bottleneck. If I can't get them written down, I charge hourly instead, because the scope isn't real yet.
