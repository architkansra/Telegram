# AI agent workflows

# Building Autonomous AI Agent Workflows for Passive Online Income

I stopped manually checking my affiliate dashboards and writing outreach emails. Instead, I built a system of AI agents that qualify leads, draft follow-ups, and reconcile payouts while I focus on product decisions. An AI agent workflow is not just a chatbot. It is an LLM connected to tools—search, email, spreadsheets, payment APIs—running inside a loop where the model decides which tool to call next based on the result of the previous call.

Here is the exact architecture I use, the tools I pay for, and the numbers I track.

## The Core Stack

I run everything through n8n for workflow orchestration. It lets me visually connect API nodes and write custom JavaScript when a built-in integration does not exist. For the language model, I use OpenAI's API with a temperature setting of 0.7 for creative tasks and 0.2 for data extraction. I store short-term memory in Airtable and long-term context in a Pinecone vector index so the agent remembers past interactions with a specific lead.

For outbound communication, I use SendGrid for email and Twilio for SMS. For money movement, Stripe handles webhooks when a commissionable sale occurs. The total monthly cost for this stack runs between $80 and $140 depending on lead volume, which is roughly 15 percent of the gross revenue the workflow touches.

## A Concrete Workflow: Lead to Payout

This is the six-step workflow I run for affiliate partner recruitment.

**Step 1: Trigger.** A new row appears in Airtable when someone submits a partnership inquiry form on my website. The n8n workflow triggers instantly.

**Step 2: Research agent.** The LLM receives the lead's website URL and searches for their niche, traffic estimates, and recent content using a search API. It outputs three bullet points: audience fit, potential promotion angle, and a risk flag if the site looks inactive.

**Step 3: Copy agent.** A second LLM prompt writes a cold outreach email. Constraints: subject line under 50 characters, body under 120 words, one clear call to action. It references the research bullets from Step 2 so the message does not look templated.

**Step 4: Human gate.** The draft lands in my inbox for approval. I edit or reject about 20 percent of drafts. If I take no action within four hours, the system sends it automatically. This gate prevents hallucinated claims from reaching a partner.

**Step 5: Response monitor.** The workflow watches the same email thread for replies. If a reply contains keywords like "interested," "rates," or "media kit," it routes to the next agent.

**Step 6: Closing agent.** The LLM drafts a follow-up with a Calendly link and a one-page rate card PDF stored in Google Drive. Once the lead books a call, Airtable updates the status to "qualified."

When a partner generates a sale, Stripe sends a webhook to n8n. The workflow calculates my commission split, logs the transaction in Airtable, and emails the partner their payout summary. I manually approve the payout once per week.

## Numbers That Matter

Across 500 leads processed this way, my reply rate is 18 percent, compared to 6 percent when I sent generic broadcasts manually. The average time from lead submission to first contact is 12 minutes. I spend about five hours per week reviewing agent drafts and adjusting prompts, down from 20 hours when I wrote every email by hand.

Cost per lead processed through the full workflow is approximately $0.40 in API and tool fees. If a lead converts to an active affiliate partner, the lifetime value to my system is usually between $30
