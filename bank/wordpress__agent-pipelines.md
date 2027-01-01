# Agent pipelines

# My Agent Pipeline for Automated Lead Generation

I run a pipeline that finds prospects, scores them, and drafts outreach messages while I sleep. It is not a single chatbot. It is a chain of small agents, each with one job, passing data to the next. I have used variations of this setup to send thousands of cold emails and book calls without writing each message by hand.

## What I mean by agent pipeline

An agent pipeline is a sequence where an automation tool or language model handles a step, then hands off to another. Unlike one big prompt that tries to do everything, each agent has a narrow role: researcher, qualifier, writer, logger. The output of one becomes the input of the next.

## The stack I use

- **n8n** (or Make.com) for orchestration
- **OpenAI API** for reasoning and drafting
- **Google Sheets** as the database and queue
- **Serper.dev** for web research
- **Instantly.ai** for email sending and warm-up

At my volume, the combined API and tool fees run roughly $15 to $40 per month. That number scales with lead volume, but it stays far below hiring a virtual assistant for the same hours.

## How the pipeline is built, step by step

**Step 1: Trigger.** A new row appears in a Google Sheet. The row contains only a website domain, such as `example.com`.

**Step 2: Research agent.** The pipeline sends the domain to a research agent. I prompt it to find the company name, the founder or marketing lead, and a public email or contact form URL. It returns structured text, not a long essay.

**Step 3: Qualification agent.** A second agent checks the research output against my criteria: at least ten employees, a visible blog or newsletter, and no existing partnership with my competitors. If the lead fails, the pipeline stops and logs the reason.

**Step 4: Writer agent.** For qualified leads, a third agent drafts a three-line email. I give it strict constraints: no fluff, one specific observation about their site, and one clear call to action. It outputs a subject line and body.

**Step 5: Review and send.** The draft lands in a second Google Sheet tab labeled `Pending`. I glance at it once a day and move approved rows to `Send`. From there, the sending tool dispatches the email and logs the response.

## Numbers I track

I measure three things:

- **Cost per lead:** roughly $0.03 to $0.08 in API and search fees.
- **Time per lead:** under two minutes of my attention, mostly the daily review.
- **Reply rate:** between 3 and 8 percent, depending on how tight my qualification criteria are.

When I tighten the qualification rules, reply rate goes up but total volume drops. When I loosen them, volume rises but I spend more time deleting bad drafts.

## One honest limitation

Agents hallucinate contact details sometimes. A research agent may invent an email address or misidentify the decision-maker. I treat every agent output as a draft that needs a human pass before it reaches a prospect's inbox. If you remove that review step, you will send emails to the wrong people and damage your domain reputation.

## Why I keep it running

The pipeline does not replace judgment. It replaces repetition. I still choose the offer, write the system prompts, and decide which leads are worth pursuing. What the pipeline handles is the grinding work: searching, scoring, and drafting at a volume I could never manage manually.
