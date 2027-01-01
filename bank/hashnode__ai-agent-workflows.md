# AI agent workflows

# Building AI Agent Workflows for Automated Online Income

I built my first AI agent workflow to handle lead qualification for a niche affiliate site. It took three evenings and cost me $14 in API credits. The workflow now runs without me touching it, filtering incoming inquiries and routing high-intent prospects to a booking calendar.

Here is exactly how I structured it, the tools I use, and the trade-off you should know before starting.

## What an AI agent workflow means here

An AI agent workflow is a chain of automated steps where a large language model makes decisions instead of following rigid if-then rules. In my setup, the agent reads a raw lead message, decides if the person fits my target audience, checks their budget against my minimum project size, and either books a call or sends a polite decline.

The difference from a standard automation is that the agent handles ambiguity. A form field either has a number or it does not. An agent can read a sentence like "I am looking to spend a few thousand, maybe five" and extract the intent.

## My current stack

- **n8n** for workflow orchestration and visual logic
- **OpenAI API** (GPT-4o) as the reasoning engine
- **Google Sheets** as the lead database and state log
- **Gmail** via OAuth for outbound messages
- **Calendly** for booking handoffs
- **JSON** for passing structured data between steps

Total monthly cost stays under $30 for my volume. I process roughly 150 leads per month through this system.

## The workflow, step by step

**Step 1: Trigger**
A new row appears in a Google Sheet when someone submits my intake form. n8n watches that sheet and pulls the name, email, website URL, and message text.

**Step 2: Enrichment**
Before the agent decides, I append public data. I send the website URL to a scraping tool that returns the site title, meta description, and estimated traffic tier. I pass this context into the agent prompt so it is not deciding based only on what the lead wrote.

**Step 3: Agent reasoning**
I use a system prompt that looks like this:

```
You are a lead qualification agent. 
Input: lead message, website context, budget signal.
Task: Decide if this lead is qualified.
Rules:
- Qualified if they mention a budget over $2,000.
- Qualified if their website is in the B2B SaaS niche.
- Not qualified if they ask for free work or have no website.
Output JSON: { "qualified": true/false, "reason": "short string", "next_action": "book_call" or "decline" }
```

The model returns JSON, which n8n parses into separate branches.

**Step 4: Routing**
If qualified, the workflow creates a Calendly event link and sends a Gmail draft for my review. I click send. If not qualified, it sends an automated decline email with a link to my free resources.

**Step 5: Logging**
Every decision writes back to Google Sheets: timestamp, lead email, agent decision, reason, and whether I followed up. I review this log once a month to tune the prompt.

## Numbers that matter

- Cost per qualified lead: about $0.18 in API credits
- Time spent managing the workflow per month: under 90 minutes
- False positive rate: roughly 12 percent (leads marked qualified that I still reject after a call)
- False negative rate: roughly 6 percent (leads marked unqualified that I would have taken)

I track these in the same Google Sheet. If the false positive rate climbs above 20 percent, I rewrite the system prompt.

## The honest limitation

The biggest trade-off is maintenance
