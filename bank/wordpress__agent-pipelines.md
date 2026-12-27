# Agent pipelines

# Building Agent Pipelines That Earn While You Sleep

I run three agent pipelines that handle lead qualification, content distribution, and payout reconciliation without me touching them after setup. An agent pipeline is not just a sequence of automations. It is a chain where each step can reason, decide, and hand off context to the next step. If one agent rejects a lead, the pipeline stops. If another agent approves it, the pipeline moves to outreach and invoicing automatically.

Here is the architecture I use, the exact numbers I track, and the one trade-off I accept.

## The Stack I Use

- **n8n** for orchestration and webhook triggers
- **OpenAI API** for reasoning and drafting
- **Pinecone** for vector memory on past customer interactions
- **Serper** for web search inside research agents
- **SendGrid** for outbound email
- **Stripe** for invoicing and payouts
- **Google Sheets** as a run log and audit trail

I chose this combination because every piece exposes an API, and none of them lock me into a proprietary workflow builder that raises prices overnight.

## A Pipeline Example: Lead-to-Invoice

This is the pipeline I run for a high-ticket service offer.

**Step 1: Trigger.** A webhook fires when a prospect submits a qualifying form. The payload includes name, email, budget range, and problem description.

**Step 2: Research agent.** The pipeline sends the problem description to Serper, pulls the top three search results, and feeds them plus the form data into an OpenAI prompt. The agent writes a one-paragraph summary of the prospect’s likely pain points.

**Step 3: Qualification agent.** A second OpenAI call scores the lead from 1 to 10 based on budget, urgency, and fit. I hard-code a gate: anything below 7 gets a polite decline email and the pipeline ends. Anything 7 or above moves forward.

**Step 4: Outreach agent.** The pipeline drafts a personalized email using the research summary and the qualification reasoning. It sends through SendGrid and logs the message ID in Google Sheets.

**Step 5: Payment agent.** If the prospect replies with a keyword like “yes” or “send invoice,” a second webhook triggers Stripe to generate an invoice for the agreed amount and email it automatically.

**Step 6: Logging agent.** Every run appends a row to Google Sheets with timestamp, lead score, email status, and invoice ID.

## The Numbers I Watch

I track three metrics per pipeline:

- **Cost per run:** roughly $0.14 in API tokens and search calls
- **Daily volume:** 40 to 60 runs per active offer
- **Close rate:** about 12 percent of qualified leads turn into paid invoices

At that volume, the pipeline costs under $10 per day to operate and generates invoices that cover the stack ten times over. I do not optimize for maximum automation. I optimize for the lowest cost per qualified lead that still requires zero manual intervention until the invoice stage.

## How I Build One

1. Map the decision points on paper before touching any tool. If a step does not require a decision, it is a regular automation, not an agent step.
2. Pick a single trigger, such as a form submission, an inbound email, or a scheduled RSS check.
3. Build the research loop first. Give the agent access to search and memory so it does not hallucinate context.
4. Add a scoring gate with a hard number. Do not let the agent “use its best judgment” on whether to spend money.
5. Connect the money step only after the gate passes. Stripe or PayPal should never receive a request from an unqualified lead.
6. Add a human-in-the-middle review for
