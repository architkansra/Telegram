# Freelancing with AI agents

# How I Freelance With AI Agents Without Losing Clients

I run a one-person freelance shop building web apps, automation pipelines, and technical docs. About eighteen months ago I started wiring AI agents into my delivery workflow, and I've since shipped roughly forty paid projects with them in the loop. This is what actually works, what quietly breaks, and how I price it.

## The setup I actually use

I don't run one "super agent." I run a small set of specialized ones, each with a narrow job.

- **Spec agent.** Takes a client's rough brief and produces a structured scope document: pages, endpoints, data models, edge cases. I read every line and edit before it goes back to the client.
- **Code agent.** Generates scaffolding, boilerplate, and tests against an approved spec. I never let it merge without review.
- **QA agent.** Runs the app, clicks through flows, and writes bug reports. It catches about sixty percent of the obvious regressions I'd otherwise find manually.
- **Docs agent.** Drafts READMEs and API references from the final codebase.

Tooling matters less than boundaries. I've used Claude, GPT-4-class models, and local models via Ollama for sensitive client data. The principle is the same: each agent gets one job, a defined input, and a defined output format.

## Pricing: I charge for judgment, not generation

Early on I tried billing by the hour and lost money, because agents made me fast and fast meant cheap. I switched to fixed-scope pricing. A typical small SaaS build runs $4,000–$9,000 depending on integrations. The agent cuts my build hours from maybe sixty to twenty, but I still price on value and outcome, not effort.

Clients don't pay for code. They pay for a working thing shipped on a date with someone they can yell at when it breaks. That someone is me, not the agent. I make that explicit in the contract: I am responsible for delivery, and all agent output is treated as my own work.

## Where agents genuinely help

- **First drafts of anything.** A spec, a schema, a component, a test suite. Getting from blank page to something reviewable is where most freelancer time dies.
- **Repetitive glue code.** CRUD endpoints, form validation, auth boilerplate. Boring and error-prone for humans, trivial for agents.
- **Reading unfamiliar codebases.** Pointed at a client's legacy repo, an agent summarizes structure and finds the relevant files in minutes. This alone saves me two to three hours per project.
- **Test scaffolding.** I describe behavior in plain language; the agent writes the test cases. I still write the assertions that matter.

## Where they quietly hurt

Three failures I've hit repeatedly:

1. **Confident wrongness.** An agent will write code that looks correct, passes linting, and fails in production because it misunderstood a business rule. I've shipped two bugs this way. Both were in edge-case validation. Now I review every branch that touches money, auth, or user data by hand, no exceptions.

2. **Context drift over long sessions.** Past roughly ten thousand tokens of conversation, agents start forgetting constraints stated earlier. I break work into small, self-contained tasks with explicit acceptance criteria rather than one long chat.

3. **Over-engineering.** Ask an agent to "add caching" and you'll get Redis, a cache invalidation layer, and a monitoring dashboard. I now write tight prompts specifying the simplest acceptable implementation.

## The workflow in practice

For a recent client project — a booking system with Stripe payments and SMS reminders — here's the actual flow:

1. Spec agent drafts scope from the client's Notion doc. I rewrite two sections and send to client for approval. (2 hours)
2. Code agent scaffolds the Next.js app, Prisma schema, and Stripe webhook handler. I review the diff. (3 hours)
3. I manually write the scheduling logic, because time-zone edge cases are where agents fail hardest. (4 hours)
4. QA agent runs through booking, cancellation, refund, and reminder flows. It flags three bugs; two are real. (1.5 hours)
5. Docs agent drafts the handoff document. I edit it for tone. (1 hour)

Total: about twelve hours of my time. The client paid $6,500. Before agents, that project was roughly thirty-five hours.

## The honest limitation

Here's the trade-off nobody mentions: agents make you faster, but they make your work feel less like craft and more like review. I used to enjoy writing a clean component. Now I enjoy verifying one. If you freelance partly because you love building, agent-heavy workflows will quietly erode that. I've started carving out one "no agent" project per quarter — something small, where I write every line — just to keep the muscle from atrophying.

## Advice if you're starting

Start with one agent on one task type. Docs or test scaffolding are the safest entry points, because the blast radius of a mistake is low. Add a second agent only after you've hit a failure mode and written a rule for it. Keep a running "agent rules" file — mine has forty-three entries — and prepend it to every prompt. And never, ever ship agent output to a client without reading it. Not once. Not "just this once."

The clients who stay are the ones who trust the result, not the process. Protect the result.
