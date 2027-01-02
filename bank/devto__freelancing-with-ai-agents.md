# Freelancing with AI agents

# How I Freelance with AI Agents (and What I Actually Charge)

I started offering AI-agent work to clients about eighteen months after I began building them for my own side projects. The shift was simple: clients didn't want "AI." They wanted outcomes — faster research, fewer manual clicks, cheaper support queues. Once I stopped selling technology and started selling outcomes, the work got easier to price and easier to deliver.

This is the setup I use today, with the numbers attached.

## What I mean by "agent"

I define an agent as software that takes a goal, breaks it into steps, uses tools, and loops until the goal is done or it gets stuck. That last part matters. A chatbot that answers one question is not an agent. A script that pulls data on a schedule is not an agent. An agent plans, acts, observes, and replans.

In practice, my builds are Python services wrapped in small web apps. I use LangGraph for stateful flows, plain OpenAI or Anthropic models behind a router, and Postgres for memory and logs. For browser tasks I use Playwright. For internal tools I ship inside a client's existing stack — usually Docker on their cloud, sometimes a managed platform.

## The three services I actually sell

I narrowed my offerings to three packages. Narrowing helped because scope creep killed my margins on custom work.

**1. Research and monitoring agent — $1,500 to $4,000 fixed fee.**
This agent watches a set of sources (competitor pricing pages, job boards, review sites, RSS), extracts structured data, and writes a weekly digest to Slack or email. I build it in two to five days. The client owns the code. I charge a separate $150 to $400 per month for hosting and prompt maintenance if they don't want to run it themselves.

**2. Internal ops agent — $3,000 to $9,000 fixed fee.**
This one sits inside a company's workflow: reads incoming tickets or forms, classifies them, drafts a response or routes them, and asks a human to approve anything risky. The approval step is non-negotiable in my contracts. I learned that after a client's agent auto-replied to a customer with a refund it wasn't authorized to give.

**3. Data-enrichment pipeline — $0.05 to $0.40 per record, or a flat monthly retainer.**
Bulk work: given a list of companies or people, find and verify attributes (tech stack, funding, contact info) using tools and APIs. I price per record because volume varies wildly. A 5,000-record job at $0.12 each is $600 and takes about a day of my time plus compute costs under $20.

## My workflow from first call to delivery

1. **Discovery (45 minutes).** I ask for three things: the current manual process, the error rate they tolerate, and who approves agent actions. If they can't answer the third, we pause.
2. **Scope document (one page).** Inputs, outputs, tools the agent may use, what it must never do, and the human-in-the-loop checkpoints. Both sides sign before I write code.
3. **Prototype in a notebook.** I build the core loop with five to ten real examples from the client. No UI yet. I show them traces, not screenshots.
4. **Hardening.** Add retries, timeouts, cost caps, and a kill switch. Every agent gets a daily spend limit enforced in code, not in a dashboard. I've seen a runaway loop burn $400 in tokens overnight; the cap is why I sleep.
5. **Shadow run.** The agent runs for one to two weeks producing outputs that a human reviews but doesn't act on. We measure agreement rate. Below 85% agreement, I iterate; above 90%, we go live.
6. **Handover.** Repo, runbook, env vars, and a 30-minute walkthrough recording. I do not provide unlimited support; I sell a separate maintenance retainer.

## The stack, concretely

- Orchestration: LangGraph with checkpointing to Postgres.
- Models: a router that picks a cheap model for classification and extraction, and a stronger model only for planning and final synthesis. This single decision cut my clients' token bills by roughly 60%.
- Observability: LangSmith or a self-hosted alternative, plus custom logging of every tool call with inputs, outputs, and cost.
- Evaluation: a small golden dataset of 30 to 80 examples I run after every change. I use Ragas-style metrics for retrieval-heavy flows and simple exact-match or LLM-as-judge for the rest.
- Deployment: Docker, env-based config, health endpoint, and an alert on error rate.

## Pricing rules I actually follow

- **Fixed price for anything with a clear input and output.** Research digests, enrichment, classification pipelines.
- **Time and materials only for exploration**, billed weekly, with a hard cap agreed in writing.
- **Never price on "AI savings."** Clients will negotiate against their own imagined savings. Price on my hours, my risk, and the value of a working system, stated plainly.
- **Charge for maintenance separately.** Prompts drift as models update. I tell clients up front that expectable spend is 5 to 15 percent of build cost per quarter for upkeep.

## One honest limitation

Agents are brittle at the edges. The happy path works; the weird inputs break them. I have never shipped an agent that didn't need a revision within its first month in production. If a client wants "set it and forget it," I am the wrong hire, and I say so on the first call. The agents that succeed long-term are the ones where someone on the client side owns the output and reviews a sample every week.

## How I find clients

Two channels, both slow but durable. First, former employers and colleagues who already trust me. Second, writing short case studies with real numbers — redacted where needed — on my own site and in community forums. I stopped chasing inbound from AI hype cycles; those leads rarely convert and the scope is always vague.

## If you're starting out

Pick one vertical. Build one agent for your own use. Document the failures honestly. Then offer it to three people you know. The first paid project will be underpriced and over-scoped; that's fine, but cap the scope in writing and ship something small that actually runs. The compounding part isn't the technology — it
