# Freelancing with AI agents

# How I Freelance With AI Agents (Without Losing the Craft)

The first time I let an agent write a database migration for a client, I almost shipped a `DROP COLUMN` that would have nuked six months of analytics data. The diff looked clean. The tests passed. The only thing that saved me was a habit I had built years earlier: reading every line of a migration by hand before running it. That fifteen-minute review is the reason I still have that client.

That incident shaped how I freelance with AI agents today. I use them heavily, I bill for the result, and I treat every generated artifact as a draft that has not earned trust yet.

## What I actually delegate

I work mostly on small-to-mid SaaS builds and integrations, typically in Node/TypeScript and Python. My agent setup is three tools: Cursor for inline edits, Claude Code for repo-wide changes, and a small set of shell scripts that wrap `ripgrep`, `jq`, and `git` for tasks the models are bad at, like finding every call site of a renamed function.

The work I hand off:

- Boilerplate: route handlers, form validation, CRUD endpoints, DTOs
- Test scaffolding: Jest/Vitest unit tests, pytest fixtures, factory functions
- Refactors with a clear mechanical spec: "rename `userId` to `accountId` across these 14 files"
- Documentation drafts: README sections, OpenAPI descriptions, changelog entries
- Glue code: mapping one JSON shape to another, writing small adapters

The work I keep:

- Anything touching auth, billing, or data deletion
- Schema design and migration review
- Performance work where the bottleneck is unknown
- Client-facing copy and UX decisions
- Final code review and merge

The split is not about prestige. It is about where a wrong answer is cheap to fix versus expensive. Generating a bad React component costs me ten minutes. Generating a bad Stripe webhook handler costs me a client and possibly a refund.

## A concrete workflow: Stripe webhook endpoint

A typical task lands like this: client wants a webhook that handles `invoice.paid`, `invoice.payment_failed`, and `customer.subscription.deleted`, updates a local `subscriptions` table, and emails the account owner on failure.

My sequence:

1. I write a one-page spec myself: events, idempotency key, retry behavior, failure alerting. About 25 minutes.
2. I ask the agent to scaffold the handler, Zod schema for the payload, and a test file with three happy paths and three failure cases. About 4 minutes of generation.
3. I read the diff top to bottom. On a recent run, the agent used `invoice.lines.data[0].period.end` without guarding for an empty array. Fixed in two lines.
4. I run the tests, then add two edge cases the agent missed: duplicate delivery and out-of-order events.
5. I deploy to a staging endpoint and replay real events from the Stripe CLI.
6. I write the client note and invoice.

Total elapsed: roughly 2.5 hours. Before agents, the same task was a 5-6 hour job. I do not bill by the hour for this kind of work, so the speed is mine to keep.

## Pricing and how I talk about it

I price fixed-fee per feature, not per hour. A webhook endpoint like the above is $450-$650 depending on whether the client already has an email provider wired up. I do not discount because an agent helped. The client is paying for a working, reviewed, deployed result, not for keystrokes.

What I do tell clients, plainly: "I use AI tooling to move faster on boilerplate, and I review everything by hand before it ships." That sentence has never cost me a deal. Hiding it has cost other freelancers deals, because clients notice when velocity is suspiciously high and quality is uneven.

Two rules I hold myself to:

- I never paste client code or data into a model I have not cleared with the client. For NDA-bound work I run a local model or redact aggressively.
- I never bill for agent exploration time. If I spend an hour prompting and get nothing usable, that hour is on me.

## Where agents still bite me

The honest limitation: agents are confident about things they do not know, and the confidence is contagious. I have caught an agent inventing a `stripe.subscriptions.schedule` method that does not exist, and a `prisma.$transaction` option that is not in the version the client uses. The code compiles in the agent's head. It does not compile in mine.

My defense is boring and effective: I run the code, I read the official docs for any API I have not touched recently, and I keep a "do not trust" list pinned in my notes. Right now that list has five entries: anything involving dates and timezones, anything involving money rounding, webhook signature verification, OAuth token refresh, and database transactions. Those five I write by hand every time.

The trade-off I accept: I ship more features per week, but my review load went up, not down. The bottleneck moved from typing to reading. If I am tired or rushed
