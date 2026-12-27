# Freelancing with AI agents

# How I Sold My First AI Agent Freelance Project for $2,400 (And What I'd Do Differently)

I started selling AI agent work the same way I started selling regular automation work: by fixing one annoying problem for one boring business.

The client was a regional property management company with about 140 units. Their leasing team was drowning in email. Inquiries about availability, pet policies, application status, parking — the same twenty questions, hundreds of times a week. They had a shared inbox and three people triaging it manually.

I offered to build an agent that triaged incoming emails, drafted replies, and routed edge cases to a human. Fixed price: $2,400. Delivery: two weeks. That project became the template for everything I sell now.

Here's the playbook, the tools, and the one trade-off I underestimated.

## What "AI Agent" Means to a Client (Not to You)

When you say "agent" to a developer, they picture tool-calling, memory, planning loops. When a client says "agent," they picture a worker that does a job without being watched. The gap between those two expectations is where most freelancer projects die.

So I stopped selling agents. I sell outcomes: "Your inbox triage time drops from 15 hours a week to 2." The word "agent" appears in the proposal as an implementation detail, not the headline.

This framing matters because it sets the acceptance criteria. The client doesn't care whether I used LangChain or a bash script. They care that the leasing team spends less time on email and doesn't miss inquiries.

## The Stack I Actually Use

I've tried a lot of frameworks. Here's what survived contact with paying clients.

**Orchestration:** n8n for the plumbing, plus a small Python service for anything n8n can't handle cleanly. n8n's visual workflow makes it easy to hand off to the client later — and handoff is a selling point. Clients love the idea that they can see the workflow.

**Model:** Claude Sonnet for anything requiring judgment (classification, drafting). GPT-4o-mini for high-volume, low-stakes tasks like extracting structured fields from emails. I route between them based on cost. A triage agent doing 500 emails a day on Sonnet alone costs roughly $18/day. Routing the simple stuff to mini cuts that to about $4/day.

**Vector store:** Qdrant, self-hosted on a $6/month VPS. I only use it when the agent needs to answer questions grounded in the client's documents — lease agreements, FAQs, pricing sheets. For pure triage work, no retrieval needed.

**Observability:** Langfuse for trace logging. Non-negotiable. Clients will ask "why did the agent say X to this person?" and you need an answer that isn't "I don't know."

**Deployment:** Docker Compose on a single VPS. No Kubernetes, no serverless cold starts. Most clients need one agent running 24/7, not a distributed system.

Total infrastructure cost for a typical client: $15–$40/month. I bill a flat $50/month maintenance retainer on top of the build fee. That's the recurring revenue.

## The Project Structure That Works

I scope every project the same way now. Deviation from this structure is where scope creep lives.

**Week 1: Discovery and a "shadow mode" build.**
I spend two days collecting real examples — actual emails, actual documents, actual edge cases. Not sanitized samples. Real ones, with names redacted. Then I build the agent to run in shadow mode: it reads the inbox, drafts replies, but sends them to a review queue instead of to customers. The client reviews 200 drafts and flags errors.

**Week 2: Tightening and cutover.**
I fix the failure modes from shadow mode. Usually 80% of errors come from 3-4 edge cases I didn't anticipate — a tenant asking about a specific unit number format, a vendor invoice disguised as a maintenance request. Then cutover: agent sends, human spot-checks 10% of outbound for two weeks.

The acceptance test is simple: the client measures triage time before and after. If it didn't drop by at least 60%, I keep working at no extra charge until it does. I've only had to invoke that clause once.

## Pricing

I charge fixed price, not hourly. Hourly incentivizes me to be slow and the client to micromanage. Fixed price makes me efficient and gives the client predictability.

- Simple triage agent (classification + draft + route): $1,800–$2,400
- Agent with retrieval over client documents: $3,000–$4,500
- Multi-step agent (e.g., qualifies lead → checks calendar → books meeting): $4,500–$7,000

I scope a project by counting the number of distinct decision branches the agent has to handle. Under 10 branches: simple tier. 10–25: mid. Over 25, I push back and ask the client to narrow the scope, because that's a product, not a freelance project.

## Finding Clients

I don't do cold outreach about "AI." I do cold outreach about the specific pain: "I noticed your contact form still says 'we'll respond within 2 business days.' Most property managers I talk to are drowning in email." That converts at maybe 4%. Generic "I build AI agents" emails convert at near zero.

The best source of clients has been my own existing network of small business owners. Not tech people. Plumbers, landlords, clinic administrators, agency owners. They have repetitive communication work and no engineering team. They also have budgets — $2,000 for something that saves 15 hours a week is an easy yes.

## The Honest Trade-Off

Here's what I underestimated: **agent reliability degrades quietly.**

A traditional script breaks loudly — exception, crash, alert. An agent can drift. The model updates, the client's email patterns shift, a new edge case appears, and accuracy slides from 94% to 87% over six weeks without anyone noticing until a tenant gets a wrong answer and complains.

My fix is unglamorous: weekly eval runs. Every Monday, I run 50 real recent emails through the agent and compare against human labels. If accuracy drops below 90%, I investigate. This takes me about 45 minutes per client per week. For a client paying $50/month maintenance, that's not profitable labor.

So the real trade-off:
