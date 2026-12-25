# Freelancing with AI agents

# How I Use AI Agents to Run a Solo Freelance Practice

I run a one-person freelance development practice, and I use AI agents as a very small, very obedient operations team. Not as a developer replacement. They handle the boring, repeatable parts of client work so I can spend my hours on architecture, edge cases, and the conversations that actually win trust.

My typical project range is $1,200 to $4,000. Before I added agents, I was spending 10 to 14 hours per week on intake, scoping, status updates, and invoice chasing. That number is now closer to 4 hours. The agents did not make me faster at writing code. They made the business around the code cheaper to run.

## What I delegate

I only delegate tasks with a clear input, a clear output, and an obvious failure mode.

- **Lead triage.** Inbound messages get scored from 1 to 5 based on budget, timeline, and whether the requested stack matches what I actually do. A score of 3 or lower gets a polite decline drafted for my approval. A score of 4 or 5 gets a reply with two or three clarifying questions.
- **Proposal drafting.** After a call, I paste my notes into a prompt with a fixed template: scope, milestones, exclusions, assumptions, price. The agent produces a first draft. I still rewrite the pricing logic and the exclusions section every time.
- **Status summaries.** At the end of a work session, I feed the agent a git log and task list. It produces a client-friendly update with completed items, blockers, and next steps.
- **Invoice follow-up.** Unpaid invoices older than 14 days trigger a reminder draft. Nothing is sent without my click.
- **Test scaffolding.** I ask for unit tests around existing functions, then review them line by line. This is the only code-generation task I let an agent touch, and only because tests are easy to verify.

## What I do not delegate

I do not let an agent write production business logic, touch deployment pipelines, or make architectural decisions. I also do not let it reply to clients without approval. The agent is an assistant with a keyboard, not a partner with authority.

## My setup

The stack is intentionally boring:

- A self-hosted n8n instance for workflow orchestration
- Python 3.11 for small glue scripts
- PostgreSQL for storing leads, proposals, and invoice state
- The OpenAI API for language tasks
- GitHub Actions for running tests and linting
- Stripe for billing

Monthly cost for the agent layer is roughly $40 in API usage plus a few hours of maintenance. The return is about 6 to 10 hours of administrative time per week, which at my rates is worth far more than the cost.

## A concrete example

A client wants a small internal dashboard. My old process looked like this:

1. Read the email.
2. Reply with questions.
3. Wait.
4. Write a proposal from scratch.
5. Build the app.
6. Manually write status emails.
7. Chase the invoice.

My current process:

1. The lead triage agent scores the email and drafts my reply.
2. I answer the client's follow-up questions.
3. The proposal agent turns my call notes into a structured scope document.
4. I adjust milestones and price, then send.
5. I build the app, with the agent generating tests around utility functions.
6. The status agent turns my end-of-day notes into a client update.
7. The billing agent drafts reminders if payment is late.

The code work is the same. The difference is that I am not also acting as my own receptionist, copywriter, and bookkeeper.

## Guardrails that keep this safe

Agents are confident in
