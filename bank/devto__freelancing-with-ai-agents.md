# Freelancing with AI agents

# Freelancing With AI Agents: What Actually Pays (and What Doesn't)

I've shipped roughly three dozen agent projects for paying clients, and the pattern is clearer than the hype suggests. Clients do not buy "AI." They buy a process that used to eat four hours of a human's week and now eats four minutes. That single framing change is worth more than any model upgrade.

## What clients actually pay for

Every profitable engagement I've run has fit one of four shapes:

1. **Triage and routing.** A support inbox, a lead form, or an internal ticket queue gets classified and routed before a human touches it. Typical price: $2,000–$4,500 fixed, plus a $400–$900 monthly retainer.
2. **Document extraction.** Invoices, contracts, medical intake forms, RFPs. Structured JSON out of messy PDFs, validated against a schema, with a confidence score that flags low-certainty rows for review. Typical price: $3,000–$8,000.
3. **Research and drafting.** A first-pass brief, proposal, or report assembled from internal docs and the web, always with citations and a human edit pass before it ships. Typical price: $1,500–$3,500 per workflow.
4. **Data reconciliation.** Matching records across two systems that don't agree on identifiers. Boring, unglamorous, and the highest retention of anything I sell.

Notice what's missing: chatbots. I've built exactly two chatbot projects that turned into retainers. Open-ended conversation is hard to scope, hard to evaluate, and hard for a client to point to as saved money. Workflow-shaped work closes faster and renews longer.

## The stack I standardize on

I stopped being clever about tooling around project ten. A boring, repeatable stack beats a novel one every time, because the client will eventually need someone else to touch it.

- **Orchestration:** LangGraph for anything with branching or human-in-the-loop checkpoints. CrewAI only when a client's engineer specifically asks for it. AutoGen when the deliverable is a research agent with multiple roles.
- **Glue and scheduling:** n8n for trigger-based workflows, cron for batch jobs. I avoid custom schedulers entirely.
- **Storage:** Postgres with pgvector for retrieval. Nothing exotic. Every client already has Postgres or can rent it for $15 a month.
- **Models:** A frontier model for the steps where judgment matters, a small cheap model for classification and extraction. I price assuming a 70/30 split between the two.
- **Evaluation:** A harness of 40–60 golden examples per workflow, run on every prompt change. This is the single artifact clients thank me for most.

## The process that keeps scope from exploding

I run every engagement the same way:

1. **Discovery call (45 minutes).** I ask for the actual artifact they want produced, the last ten real examples, and the person who currently does the work. If they can't show me ten real examples, I decline.
2. **Paid pilot ($500–$1,000, one week).** I build the narrowest version that handles five of the ten examples correctly. No UI, no auth, no polish. Just the pipeline and an eval score.
3. **Go/no-go gate.** I show the eval results against their own examples. If accuracy is below the threshold we agreed on (usually 85–92% depending on the cost of an error), we stop. The pilot fee covers my time and they keep the code.
4. **Production build (two to four weeks).** Auth, logging, retries, a review queue for low-confidence outputs, and documentation a mid-level developer can follow.
5. **Retainer.** Monthly eval runs, prompt updates when their data drifts, and a Slack channel. This is where the margin lives.

The pilot gate is the discipline. It converts "AI is magic" into "here is a number, do you want to proceed," and it has saved me from three projects that would have eaten a month each.

## Pricing honesty

I quote fixed prices, not hourly, because clients compare AI work to software quotes and hourly billing makes them nervous. My real cost driver is not build time; it's evaluation and maintenance. A workflow that takes me nine days to build takes me roughly the same number of hours per month to keep honest, because inputs drift: new vendors, new form layouts, new phrasing in emails.

I tell clients
