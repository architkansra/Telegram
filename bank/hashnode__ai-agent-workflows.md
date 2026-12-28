# AI agent workflows

# AI Agent Workflows for Automated Online Earnings

The first time I deployed an agent workflow to handle lead outreach, it sent a pitch to a competitor because the research agent confused two companies with similar names. That mistake cost me one conversation, but it taught me how to build guardrails. Since then, I have run agent workflows that handle hundreds of leads per month with minimal manual intervention.

An AI agent workflow is a sequence where large language models take actions, not just generate text. Unlike a static prompt, an agent can decide which tool to call, when to stop, and whether to retry. For online earning, I use this to move prospects from a web form to a qualified conversation without touching each record individually.

## The stack I use

I keep the stack small so it stays maintainable.

- **Orchestration:** n8n or Make for the visual workflow builder and webhook triggers
- **Agents:** CrewAI or LangGraph for multi-agent reasoning
- **LLM:** OpenAI GPT-4o or Claude 3 Sonnet, depending on whether I need stronger reasoning or lower cost
- **Search:** Serper API or Tavily for web research
- **Storage:** Google Sheets or Airtable as the source of truth for leads and outputs
- **Delivery:** SendGrid or Gmail API for sending messages

The total API cost per completed workflow run is usually between $0.06 and $0.12. At volume, that adds up, so I only route high-intent leads through the full agent chain.

## A concrete workflow: automated outreach

Here is the exact flow I run for service-based lead generation.

**Step 1: Trigger.** A visitor submits a contact form on my site. n8n captures the name, email, company, and message.

**Step 2: Research agent.** The workflow calls a research agent with the company domain. The agent uses Serper API to find the company’s recent blog posts, hiring page, and tech stack. It returns a three-bullet summary in under 30 seconds.

**Step 3: Writer agent.** A second agent receives the lead details and the research summary. It drafts a cold email under 120 words that references one specific detail from the research. It is instructed not to use spam-trigger phrases like “guaranteed results” or “act now.”

**Step 4: Review agent.** A third agent checks the draft against a ruleset: no hallucinated pricing, no false claims, maximum two sentences per paragraph. If it fails, the workflow loops back to the writer once. If it fails twice, the lead is flagged for manual review.

**Step 5: Log and send.** If approved, the email is logged to Airtable with the draft, the research summary, and a timestamp. I review the queue once per day and hit send, or I let SendGrid send automatically for low-risk segments.

## Numbers I track

Over a sample of 400 leads processed this way:

- **Reply rate:** 11 percent, compared to 4 percent when I sent generic templates manually
- **Time per lead:** About 45 seconds of agent processing; about 10 seconds of my time to approve
- **False positive rate:** Roughly 6 percent of drafts required manual editing before sending
- **Cost per qualified reply:** Approximately $0.90 in API and tool fees

These numbers are not guaranteed. They depend on your niche, offer quality, and how tightly you constrain the agents.

## One honest limitation

Agents are non-deterministic. Give the same input twice and you can get two different outputs. That means a workflow that works perfectly in testing can still hallucinate a phone number or invent a feature your product does not have in production. I never let an agent send to a cold list without
