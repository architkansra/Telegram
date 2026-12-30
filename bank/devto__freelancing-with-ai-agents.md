# Freelancing with AI agents

# How I Freelance With AI Agents Without Losing the Craft

I started treating AI agents as junior teammates about two years into my freelance practice, and it changed which projects I can take on. The short version: I sell outcomes, not hours, and agents handle the boring middle of a build. The long version is below, with the parts I'd want someone to tell me before I started.

## What I Actually Sell

Most clients don't care whether I typed the code. They care that a support ticket gets categorized, a report lands in Slack every Monday, or a lead gets enriched before a sales call. Those are agent-shaped problems, so that's what I quote.

My typical engagement is a fixed-price build between $1,500 and $6,000, delivered in two to four weeks. I charge for the system, a short runbook, and one month of tuning. After that, the client owns it or I move them to a $300/month maintenance retainer. That retainer is where the recurring revenue lives, and it's the reason I stopped chasing hourly work.

## The Stack I Actually Use

I keep the stack boring on purpose. Clients need to maintain this after I leave.

- **Orchestration:** n8n for visual flows, LangGraph when I need stateful logic. I pick n8n when the client has a non-technical ops person who might touch it; LangGraph when it's a backend-only system.
- **Model routing:** A small router in front of two models. A fast, cheap model handles classification and extraction; a stronger model handles anything that reaches a customer-facing output. This alone cut my token spend by roughly 60 percent on a recent support-triage build.
- **Tools:** Browser automation via Playwright, structured extraction with Pydantic models, and a vector store only when retrieval is genuinely needed. Half the time a well-indexed Postgres table with full-text search beats a vector database.
- **Evals:** I write 20 to 40 golden test cases per agent before shipping. Not because the client asked, because one regression in production costs me the retainer.

## A Concrete Build, Start to Finish

A recent client wanted inbound leads enriched and routed. Here's the shape of it:

1. **Discovery (2 days).** I sat with their sales team and watched them process ten leads by hand. Wrote down every field they actually used. The answer was six fields, not the twenty they initially asked for.
2. **Prototype (3 days).** n8n flow: webhook receives lead, agent extracts company, size, industry, and intent, enriches via a public data API, scores against their ICP, routes to Slack with a draft outreach message.
3. **Evals (2 days).** Twenty golden leads with known correct outputs. I iterated prompts until I hit 90 percent accuracy on the golden set. Below that I don't ship.
4. **Hardening (4 days).** Added retries, a dead-letter queue, a human-in-the-loop approval step for low-confidence scores, and a daily digest of what the agent did.
5. **Handoff (1 day).** Loom walkthrough, runbook, a shared Slack channel for the first month.

Total: roughly twelve working days. Quoted at $4,200. Maintenance retainer after: $350/month.

## Pricing Lesson I Learned the Hard Way

I used to quote hourly. A client would ask "how long will this take?" and I'd guess eight hours. It took thirty. The agent was doing work I didn't fully understand yet, and the prompt engineering was half the job.

Fixed-price quoting fixed this. I now scope by outcome and number of failure modes, not hours. If I'm unsure, I sell a paid discovery sprint for $500 to $800 that produces a spec and a quote. That sprint is also where I find out whether the client actually has clean data, which is the single biggest predictor of whether an agent project succeeds.

## Where Agents Genuinely Fail

I won't sell an agent for anything requiring judgment I can't encode as a rule or a rubric. Examples I've turned down:

- Drafting legal contracts. Too much liability, too little ground truth.
- Anything where a wrong answer costs more than a human review would. I'll build the assistive version, not the autonomous one.
- Clients with no historical data. An agent needs examples to be evaluated against. If there are none, I'm building on vibes, and vibes don't invoice well.

## The Honest Trade-off

Agents make me faster, but they also make me slower in one specific way: debugging. When a traditional script breaks, I read the stack trace. When an agent breaks, I'm reading a prompt, a tool call log, a model output, and a downstream side effect, and the failure is usually nondeterministic. I spend more time on observability than I expected. LangSmith and n8n's execution logs are non-negotiable in my stack now.

The other trade-off: clients sometimes assume the agent will keep improving itself. It won't. Prompts rot, APIs change, data drifts. The retainer exists for a reason, and I'm explicit about that in the first call.

## If You're Starting Out

Don't build a framework. Pick one client with one painful, repetitive task, shadow them for a day, and automate the smallest version of it. Ship it. Charge for the outcome. Then do it again. The craft isn't the agent. The craft is knowing which tasks are agent-shaped in the first place.
