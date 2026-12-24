# Freelancing with AI agents

# Freelancing With AI Agents: My Setup and Pricing

The first client I billed for an AI agent paid me $1,200 for a system that reads incoming support emails, categorizes them by urgency, and drafts replies for my review. It took me two weekends to build. I now run a freelance practice where I sell agent-based automation to small businesses, and most of my projects follow the same pattern: I identify a repetitive knowledge task, build an agent that handles the first draft, and charge for the outcome rather than the hours.

## What I Sell

I do not market myself as an "AI freelancer." Clients do not want to buy agents; they want fewer manual hours and fewer missed follow-ups. I package my work as three specific services:

1. **Lead qualification agent** – scrapes a form submission, researches the company domain, scores the lead, and adds it to a CRM with a recommended outreach message.
2. **Content repurposing agent** – takes a long-form article or transcript, generates a newsletter summary, three LinkedIn posts, and a Twitter thread, then saves them to a folder for approval.
3. **Invoice and receipt parser** – extracts vendor, amount, date, and line items from uploaded PDFs, flags anomalies, and exports a CSV to accounting software.

Each service has a fixed build fee and a monthly maintenance retainer. My typical build fee ranges from $1,500 to $3,500 depending on the number of integrations. Retainers are usually $250 to $600 per month, covering monitoring, prompt tuning, and API error handling.

## My Stack

I keep the stack boring and replaceable. If a client wants to take the system in-house, they should be able to hire a developer and understand it within a day.

- **Language:** Python
- **Agent framework:** LangGraph or CrewAI, depending on whether I need strict sequential steps or collaborative role-playing
- **LLM provider:** Anthropic API for writing-heavy tasks, OpenAI API for structured JSON extraction
- **Storage:** PostgreSQL for state and memory, Airtable when the client needs a visual admin panel
- **Integrations:** Slack API, Gmail API, SendGrid, and webhooks via n8n or Make
- **Hosting:** Railway or Render, with Docker containers costing roughly $20 to $40 per month

A single agent run usually costs me between $0.04 and $0.18 in API tokens, depending on document length. I bake that cost into the retainer so the client never sees a per-token invoice.

## The Build Process

Step 1: Record the manual process. I sit with the client while they do the task once and I write down every decision point. If they cannot explain why they chose one option over another, the agent cannot replicate it yet.

Step 2: Map inputs and outputs. For a lead qualification agent, the input is a webhook payload from a form. The output is a CRM record, a Slack notification, and a draft email. I draw this on paper before opening a code editor.

Step 3: Write the system prompt. I treat the prompt like a job description. It includes the role, the constraints, the tone, and examples of good and bad outputs. I test it with ten historical records before connecting any live data.

Step 4: Add a human-in-the-loop gate. The agent drafts; a human approves. I never let an agent send email or publish content automatically in the first version. This protects the client relationship and catches hallucinations early.

Step 5: Deploy and document. I write a one-page runbook that explains where the API keys live, what to do if the agent stops responding, and how to retrain it on new examples.
