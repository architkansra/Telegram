# Freelancing with AI agents

# How I Run a Solo Freelance Business with AI Agents (and Where It Breaks)

Six clients, one laptop, and a stack of AI agents doing the work I used to dread. That is my entire operation. I bill roughly 35 hours a week of development time, but the agents absorb another 15 to 20 hours of scaffolding, research, and follow-up that used to eat my evenings. Here is the exact setup, the numbers, and the one place it still falls apart.

## What I actually delegate

I do not let agents touch money or client relationships. Everything else is fair game.

- **Proposal drafting.** I paste the client brief into a project agent that has my past proposals, pricing tiers, and a sample SOW as context. It returns a first draft in about 90 seconds. I edit for 10 minutes instead of writing from scratch for 45.
- **Boilerplate and tests.** For a new Next.js feature, I describe the route, schema, and acceptance criteria. The agent writes the component, the Zod schema, and three unit tests. I review and usually rewrite 20 to 30 percent of it.
- **Client status notes.** After a commit, an agent summarizes the diff in plain language and drops it into a shared doc. Clients get a readable update without me stopping to write one.
- **Invoice chasing.** A small agent checks a spreadsheet of outstanding invoices and drafts polite follow-ups. I approve each one before sending. This alone recovered roughly $4,800 in a single quarter.

## The weekly rhythm

Monday is scoping. I meet two clients, then spend an hour turning notes into tasks inside the agent's project context.

Tuesday through Thursday are build days. I work in 90-minute blocks. Each block starts with me writing a tight prompt: the goal, the constraints, the files that matter, and what "done" looks like. The agent produces a patch. I read every line, run the tests, and either merge or push back with a correction prompt. A feature that used to take a full day often lands by lunch.

Friday is review and admin. I read agent-generated summaries, approve invoices, and do the one thing no agent can do: call a client who is nervous about a deadline.

## Tools and costs

My stack is deliberately boring.

- **Coding agent:** a terminal-based agent with file access, running against a mid-tier model. Cost averages $35 to $50 a month in API usage.
- **Project memory:** a single markdown file per client, version-controlled, that the agent reads before every task. This is the single highest-leverage habit I have.
- **Automation glue:** a self-hosted workflow tool that triggers the invoice agent and the status-note agent on a schedule. Runs on a $6 VPS.
- **Total overhead:** about $60 a month, plus roughly 3 hours a week of prompt and review time.

## Where it breaks

Here is the honest part. Agents are excellent at shape and terrible at judgment.

Last month an agent produced a perfectly clean migration script that dropped a column I had not told it was load-bearing. The tests passed because the tests were also agent-written and shared the same blind spot. I caught it in review, but only because I happened to remember a side project that read that column. If I had trusted the green checkmark, I would have shipped a data loss bug.

That is the trade-off. Speed goes up. Confidence goes down. The agent will never warn you that it does not understand your business. It will produce confident, well-formatted work that is subtly wrong in the one place that matters.

My rule now: anything that touches data persistence, auth, or money gets written by me first, with the agent limited to tests and docs. The agent is a fast junior developer who never sleeps and never asks a clarifying question. Treat it that way and it pays for itself. Treat it as a senior engineer and it will cost you a client.
