# Agent pipelines

# Building Agent Pipelines for Automated Online Earnings

The first time I let an agent pipeline handle my lead qualification, I lost three customers because it hallucinated pricing. That mistake taught me how to build pipelines that actually make money instead of just looking impressive.

An agent pipeline is a chain of specialized AI agents, each responsible for one narrow job, passing work to the next agent in sequence. I use them to handle the repetitive parts of my online-earning workflow—lead intake, research, outreach, and follow-up—so I only intervene when a deal is ready to close.

Here is the exact setup I run, with the tools, steps, and numbers behind it.

## The stack I use

I keep the toolbox small so I am not debugging ten different platforms when something breaks.

- **Orchestration:** n8n (self-hosted on a $6/month VPS). It connects triggers, logic, and API calls without writing a custom backend.
- **Language models:** OpenAI GPT-4o for complex reasoning and writing; GPT-3.5 Turbo for simple classification tasks. Using the cheaper model for triage cuts my API spend by roughly 70 percent.
- **Memory and state:** Google Sheets. Each row is a lead, each column is a pipeline stage. It is not a fancy database, but it is easy to audit when an agent makes a mistake.
- **Scraping:** Apify for pulling public data from target websites.
- **Email:** SendGrid for transactional outreach, connected through n8n HTTP requests.

## The pipeline, step by step

I run this pipeline for service-based lead generation. It processes about 40 inbound leads per week.

**Step 1: Intake**
A website form submission triggers a webhook in n8n. The lead’s name, email, website, and budget get written to a new row in Google Sheets with the status “New.”

**Step 2: Qualification agent**
A classification agent reads the form data and assigns a score from 1 to 10. It checks for three things: whether the website exists, whether the stated budget is above $1,000, and whether the timeline is under 60 days. Anything below a 6 gets auto-rejected with a polite template email. This step costs about $0.004 per lead.

**Step 3: Research agent**
For qualified leads, a second agent scrapes the lead’s website and pulls the homepage text, pricing page, and any visible contact info. It summarizes the business model and identifies one specific pain point (for example, “no clear call-to-action above the fold” or “slow mobile load time”). This takes roughly 45 seconds per lead.

**Step 4: Outreach agent**
A writing agent drafts a cold email. It is instructed to reference the specific pain point found in Step 3, keep the message under 90 words, and end with one low-friction question. It does not mention pricing. It outputs a subject line and body.

**Step 5: Human-in-the-loop review**
Before anything is sent, the draft email and lead details are dropped into a private Slack channel. I have 10 minutes to approve, edit, or reject. If I do nothing, the pipeline sends it automatically. This is the step that stopped me from sending hallucinated pricing to customers.

**Step 6: Send and log**
If approved, SendGrid sends the email. The Google Sheet row updates to “Contacted,” and a follow-up task is scheduled for four days later. If the lead replies, the pipeline pauses and notifies me directly.

## What the numbers look like

Doing this manually, I spent about 12 minutes per lead. With the pipeline, the hands-off portion takes under two minutes, mostly just the Sl
