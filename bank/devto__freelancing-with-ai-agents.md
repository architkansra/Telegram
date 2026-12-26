# Freelancing with AI agents

# How I Freelance Using AI Agents

I started outsourcing repetitive parts of my freelance work to AI agents. The shift changed how I price projects, how I scope client work, and where my actual profit comes from.

Here is how I do it, what I charge, and where it breaks down.

## What I mean by an agent

I do not mean a chatbot that answers questions. I mean a system that takes a goal, plans steps, uses tools, and delivers output without me clicking through every prompt. In my stack, that looks like:

- **LangChain** or **CrewAI** for planning and tool use
- **OpenAI API** or **Anthropic API** for reasoning
- **n8n** or **Make** for orchestrating triggers between apps
- **Supabase** or **PostgreSQL** for short-term memory and state

An agent, in my practice, is a script that receives a client brief, researches or drafts, calls an external tool (a CMS API, a spreadsheet, a scraper), and returns a finished artifact for my review.

## How I price agent-based work

I stopped billing purely by the hour for deliverables that an agent produces. Instead, I use a flat project fee plus a monthly maintenance retainer.

Typical numbers from my own invoices:

- **Discovery and agent build:** $800–$1,500 flat
- **Monthly agent upkeep and monitoring:** $150–$300 per month
- **Hourly strategy and review:** $120 per hour

If a client needs 20 product descriptions per week, I do not charge 20 hours of writing. I charge for building the agent once, then a monthly fee to keep it running. My effective hourly rate rises because the marginal cost of each additional output is mostly API tokens—usually under $5 per client per month at my volume.

## A concrete workflow I repeat

This is the exact flow I use for a content-research freelance gig:

1. **Intake:** Client fills a Typeform with topic, target audience, and word count.
2. **Trigger:** n8n catches the submission and passes the payload to a Python script.
3. **Research agent:** The agent queries a search API, summarizes the top five sources, and saves citations to Supabase.
4. **Drafting agent:** A second agent writes a first draft based on the research summary and client tone guidelines.
5. **Review agent:** A third agent checks the draft against a style checklist (no passive voice, max two sentences per paragraph, claims backed by citations).
6. **Human gate:** I open the draft in Google Docs, make edits, and click approve.
7. **Delivery:** n8n pushes the approved text to the client’s CMS or emails it as a Google Doc.

Total hands-on time for me: about 20 minutes per article after the initial setup. Without the agent, the same article takes me roughly 90 minutes.

## The honest limitation

Agents are brittle when the environment changes. If a client’s website updates its form fields, or an API changes its response schema, the agent breaks and produces empty or malformed output. I have to monitor logs and fix prompts or tool mappings. That means I cannot set an agent loose and forget it. The trade-off is upfront engineering time for ongoing efficiency; it only pays off on repeatable, high-volume tasks. For one-off projects, building an agent usually costs more than doing the work manually.

## Getting started

If you want to try this, pick one freelance task you do at least four times a month. Map every step you take, including the decisions. Replace the steps that are deterministic—formatting, data entry, API calls—with tool calls in an agent framework. Keep the steps that
