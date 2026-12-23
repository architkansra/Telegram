# Freelancing with AI agents

# Freelancing with AI Agents: What Actually Pays and What Doesn't

I've been freelancing with AI agents for about two years now. Not as a side hustle experiment — as the core of how I deliver client work. In that time I've shipped roughly 40 paid projects, priced between $400 and $8,500, and I've watched a lot of people copy the aesthetic of "AI freelancer" without copying the economics. This is the version I wish someone had handed me on day one.

## What clients are actually buying

Nobody pays for "AI." Clients pay for outcomes that used to require a small team: a working data pipeline, a documented API integration, a support bot that doesn't hallucinate, a content workflow that ships on a schedule. The AI agent is the leverage, not the product.

My first mistake was pitching agents as the feature. I'd say "I'll build you a multi-agent research system" and watch eyes glaze. The pitch that started converting: "I'll deliver 50 qualified leads per week with a human-reviewed summary, and you'll own the whole pipeline." Same build. Different framing. Win rate jumped from roughly 1 in 6 conversations to about 1 in 3.

## The stack that survives client handoff

Clients don't want to maintain your clever architecture. Everything I ship has to be operable by someone who didn't build it. My default stack:

- **Orchestration:** LangGraph for anything with branching logic, plain Python scripts with a queue for everything else. I stopped using CrewAI for client work after two handoff disasters where nobody could debug the role assignments.
- **Models:** Claude 3.5 Sonnet for generation and tool use, GPT-4o as a fallback when a client's data residency rules require an OpenAI-compatible endpoint. I keep the model behind a single `llm.py` wrapper so swapping costs one file edit.
- **Retrieval:** Postgres with pgvector. Not Pinecone. Clients already run Postgres, and adding a vector extension is a 10-minute change versus a new vendor relationship and a new invoice.
- **Observability:** Langfuse self-hosted. Every agent run logged with inputs, outputs, token counts, cost. I give the client dashboard access on delivery. This single habit has saved me from three "your agent is broken" emails that turned out to be the client's input data being malformed.
- **Deployment:** Docker Compose on a $20/month VPS, or the client's existing cloud if they have one. No Kubernetes. I have lost exactly zero deals by refusing to build Kubernetes deployments, and I have declined three projects that required it.

## Pricing: three tiers that actually work

I charge by deliverable, never by token. Token pricing transfers all the risk to me and makes the client obsess over cost instead of value.

- **$400–$900: Single-purpose agent.** One task, one integration, documented prompt. Example: an agent that reads incoming support emails, classifies them into 6 categories, and drafts responses for human approval. Delivery in 3–5 days. Margin is high because the scope is tiny.
- **$1,500–$3,500: Workflow agent.** Multi-step, one external system, human-in-the-loop checkpoint. Example: an agent that pulls from a CRM, enriches leads via API, scores them, and posts a daily digest to Slack. Delivery in 2–3 weeks. This is my bread-and-butter tier; about 60% of my revenue.
- **$5,000–$8,500: System.** Multiple agents, shared state, evaluation harness, runbooks. Example: a content pipeline with research, drafting, fact-checking, and publishing agents, plus a weekly quality report. Delivery in 4–6 weeks. I cap at two of these running simultaneously because the communication load alone would eat the margin.

I add a monthly retainer of $150–$400 for monitoring and prompt tuning. About half my clients take it. The honest truth: retainer revenue is what makes this sustainable, because project work alone has dry spells that will make you panic.

## A real workflow, start to finish

Take the lead-enrichment example, since it's the one I've built most often.

1. **Discovery (2 hours):** I get read access to their CRM (usually HubSpot or Pipedrive) and their lead source. I ask one question: "What's a qualified lead worth to you in dollars?" If they can't answer, I price the discovery as a fixed $300 engagement and stop there.
2. **Prototype (1 day):** I build the enrichment call against a real API (Apollo or Clay, depending on their budget) and hand them 10 enriched records to grade. This catches the "we actually wanted job title, not company size" problem before I've built the whole thing.
3. **Build (4–6 days):** LangGraph graph with three nodes: fetch lead, enrich, score. Scoring is a prompt with a rubric I make the client sign off on. Every output includes a confidence score and a "needs human review" flag when confidence is below 0.7.
4. **Eval harness (1 day):** 30 labeled examples, run nightly. I fail the build if accuracy drops below 85% on the labeled set. This is the step most freelancers skip, and it's the step that determines whether the agent survives month two.
5. **Handoff (half day):** Docker Compose file, README with the three commands to start/stop/restart, Langfuse dashboard link, and a 20-minute Loom. I refuse to do live handoff calls longer than 30 minutes — if it needs more, the system isn't documented well enough.

## The limitation I have to be honest about

Agents degrade. Not gracefully — they degrade in ways that are invisible until a client notices. A model update shifts output formatting. An API changes a field name. A prompt that scored 92% on my eval set scores 71% on real traffic because real traffic is messier than my labeled examples.

The fix is not better prompts. The fix is accepting that every agent I ship is a living system that needs care, and pricing accordingly. I now include 30 days of free
