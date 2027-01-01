# Agent pipelines

# Building Agent Pipelines That Run Online Income on Autopilot

I run several small automated income streams, and the difference between the ones that scale and the ones that drain my time is whether I built an agent pipeline or just a script. A script does one thing. An agent pipeline chains multiple autonomous steps together so a lead, a piece of content, or a product listing moves from raw input to published output without me touching it.

Here is the exact architecture I use, the tools I rely on, and the one trade-off you have to accept.

## What an Agent Pipeline Looks Like

I define an agent pipeline as a sequence where each step is handled by an agent—either a language model with a specific role or a deterministic automation step—that receives input, does work, and passes structured output to the next agent.

My standard pipeline has four stages:

1. **Intake.** A trigger captures raw data. For me, this is usually a webhook from a form, a new row in Google Sheets, or an RSS feed item.
2. **Research agent.** An LLM agent reads the input, searches for context, and outputs structured JSON (name, company, pain point, suggested angle).
3. **Writer agent.** A second LLM agent takes that JSON and drafts the deliverable—an email, a blog outline, or a social post—using a voice template I saved.
4. **Dispatch agent.** A workflow tool sends the draft to its destination: an email draft folder, a CMS, or a Slack channel for my review.

## The Stack I Actually Use

I keep the stack boring so I do not spend my weekends fixing broken integrations.

- **Workflow orchestration:** n8n self-hosted on a small VPS. It handles the branching logic, API retries, and scheduling.
- **LLM agents:** I call the OpenAI API and Anthropic API directly from n8n HTTP nodes. I assign one model to research (cheaper, faster) and a different model to writing (better tone).
- **State and memory:** Google Sheets acts as the database. Each row is one pipeline run with columns for input, research output, draft output, and status.
- **Delivery:** Gmail API for outreach drafts, WordPress REST API for content publishing.

I do not use a dedicated "agent framework" like LangChain or CrewAI for production income pipelines. I found those add abstraction layers that break when an API changes. I prefer plain HTTP requests and explicit JSON schemas between steps.

## A Concrete Pipeline I Run Weekly

One pipeline I use for affiliate outreach works like this:

**Step 1:** A Google Sheet contains a list of target websites. A column marked "Status" sits empty.

**Step 2:** n8n watches that sheet. When a row is added, it sends the URL to the research agent with this prompt: "Analyze this website. Return JSON with fields: site_name, niche, contact_email, content_gap, outreach_angle. If no contact email is found, set contact_email to null."

**Step 3:** The research agent returns JSON. n8n parses it. If contact_email is null, the row is marked "Skipped" and the pipeline stops. If an email exists, the data passes to the writer agent.

**Step 4:** The writer agent receives the JSON and my saved outreach template. It drafts a 150-word email and returns the subject line and body.

**Step 5:** n8n creates a draft in Gmail (not sent automatically) and updates the Google Sheet row to "Ready."

I review the drafts once a week and hit send. What used to take me four hours of manual research and writing now takes about twenty minutes of review. The cost is roughly $0.40 to $0.80 in API calls per ten leads, depending on
