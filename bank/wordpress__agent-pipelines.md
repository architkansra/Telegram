# Agent pipelines

# Agent Pipelines: My Automated Online Earning Setup

I stopped refreshing my earnings dashboard every hour after I wired up my first agent pipeline. An agent pipeline is a chain of specialized AI agents that hand work off to each other without me touching it. Each agent does one job—research, writing, formatting, publishing—and passes the result to the next one. I use this system to run parts of my online earning operation on autopilot.

## How my pipeline is built

My setup runs on a visual workflow builder (n8n), an LLM API for the reasoning layer, a vector database for memory, and Stripe for payments. I keep a Google Sheet as the logbook so I can see what each agent produced and where a handoff failed.

The pipeline has six stages:

**Stage 1: Trigger**
A webhook fires when someone submits a lead form on my site. The payload includes their email, website URL, and budget range.

**Stage 2: Research agent**
The first agent takes the website URL, pulls the homepage text, and summarizes the business model in three sentences. It saves that summary to short-term memory so later agents don’t have to re-scrape.

**Stage 3: Offer agent**
Using the research summary and the lead’s budget, a second agent drafts a service offer. I gave it a strict template: problem statement, proposed fix, timeline, and price. It outputs plain text, not HTML.

**Stage 4: Review agent**
A third agent checks the draft against my brand rules. If the price is below my floor rate or the tone is too aggressive, it flags the draft for manual review. Otherwise, it passes it forward.

**Stage 5: Publisher agent**
The approved offer gets formatted into an email and sent through my transactional email provider. The same agent logs the contact and offer amount to my Google Sheet.

**Stage 6: Payment agent**
If the lead replies with a keyword like “yes” or “let’s go,” a separate workflow generates a Stripe payment link and sends it automatically.

## Numbers I track

- Three agents handle the core loop.
- End-to-end execution takes under 90 seconds from form submission to email delivery.
- I review about one in ten drafts manually because the review agent flags them.
- My cost per pipeline run is roughly two to four cents in API fees, depending on text length.

## The honest limitation

Pipelines break when the external inputs change. If a lead’s website updates its structure and the research agent can’t find the business description, the whole chain stalls. I spend about two hours a month fixing selectors and updating prompts. Automation reduces daily work, but it does not eliminate maintenance.

## What I’d tell someone starting out

Build one linear pipeline before you try to add branching logic. Get a single lead from form to email without touching it. Add the second agent only after the first handoff is stable. Agent pipelines earn money while you sleep, but only after you’ve spent the waking hours debugging the handshake between agents.
