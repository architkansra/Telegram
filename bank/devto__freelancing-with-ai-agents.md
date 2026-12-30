# Freelancing with AI agents

# Freelancing with AI Agents: What Actually Pays and What Doesn't

I've been freelancing for six years. Two of those years involved AI agents in my daily workflow, and the last six months I stopped pretending agents make every task faster. Some tasks they compress from days to hours. Others they quietly triple in review time. This is the honest version.

## What I actually sell

I'm a backend/infra freelancer. My Upwork profile lists three services: API integrations, data pipeline builds, and codebase modernization. None of them say "AI." Clients don't buy AI. They buy a working Stripe-to-QuickBooks sync, a nightly ETL that doesn't break, or a Django 2.x app dragged into the current decade.

The agents are invisible infrastructure. Claude Code handles the boring scaffolding. Cursor handles the in-editor refactors. Aider handles the cases where I want a diff reviewed before it lands. I rotate between them depending on the repo.

## The workflow that actually saves money

For a typical integration job (say, syncing Shopify orders into a Postgres table on a nightly cron), my old process was roughly 16 hours billed across two days. With agents it's closer to 6 hours, and the difference isn't typing speed. It's that I stopped hand-writing boilerplate: OAuth token refresh logic, retry with exponential backoff, idempotency keys, the pydantic models for the Shopify webhook payload.

My current sequence:

1. Write a one-page spec in markdown. Inputs, outputs, failure modes, the one thing that must never happen (duplicate charge, missed order, etc.).
2. Hand the spec to Claude Code with the repo already cloned. Ask for the scaffold only — models, client class, retry wrapper. Not the business logic.
3. Read every line of what it generated. I've caught it inventing a `ShopifyClient.get_orders` method that doesn't exist in the real SDK more than once.
4. Write the business logic myself, using Cursor's inline edit for the fiddly parts.
5. Ask Aider to write the test suite against my spec, then I delete half of them because they assert implementation details instead of behavior.
6. Deploy to a staging box, run for 48 hours with real traffic, then ship.

Step 6 is the one I refused to skip even when the agent made me feel invincible. It has saved me three times.

## Pricing and margins

I charge $95/hour for integration work. Before agents, a $1,500 job took me 16 hours, so my effective rate was about $94/hour once I ate the overage. Now the same job takes 6 hours and I bill 10 because I'm not going to charge a client for my tooling advantage in a way that invites renegotiation. Net: I make $950 on 6 hours of work instead of $1,520 on 16. The hourly is worse on paper. The hourly is vastly better on my sleep schedule, and I can run two of these in parallel because the agent is doing the waiting.

I stopped tracking "hours saved" as a metric. The useful metric is how many jobs I can deliver per week without a regression. That went from two to four.

## Where agents cost me money

Three honest cases.

**Legacy codebases with no tests.** Agents generate plausible code against a codebase they can't run. I've had Claude Code confidently refactor a 4,000-line module into something that passed linting and failed in production because an import side effect it didn't see got removed. On untested legacy work I now bill the old way and use agents only for explanation, not generation.

**Anything with security implications.** I once let an agent write a JWT validation path. It used `jwt.decode` without verifying the signature in one branch. The code looked right. I caught it in review, but only because I was looking. Now auth code is hand-written, agent-reviewed, never agent-generated.

**Client communication.** Agents write terrible status emails. They over-explain, they hedge, they sound like a vendor. I write my own.

## The trade-off I live with

The honest limitation: my skills are atrophying in specific spots. I used to be fast at writing pydantic models from scratch. I'm not anymore — I read them faster than I write them, and that's a different skill. If the tools disappeared tomorrow I'd be slower for a month. I've decided that's acceptable because the leverage is real, but I keep one project a quarter where I write everything by hand to stay sharp. Last quarter it was a small CLI tool. It took twice as long as it should have. That's the point.

## If you're starting out

Don't sell "AI freelancing." Sell outcomes. Pick one boring niche — Shopify integrations, WordPress migrations, data cleanup — and become the person who delivers it reliably. Add agents to your workflow privately. Raise your rates when your turnaround time drops, not when your tooling gets fancier.

The clients who pay well don't care what generated the code. They care that it works on Monday morning.
