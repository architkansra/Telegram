# Agent pipelines

# Building Agent Pipelines for Automated Online Earnings

The first agent pipeline I built was a mess. I connected three language model steps with a spreadsheet and hoped the output would turn into paying clients. It didn’t. What worked was treating the pipeline like an assembly line: each agent has one job, a strict input, and a strict output. If a step fails, the whole thing stops instead of spitting out garbage.

## What I mean by agent pipeline

An agent pipeline is a sequence of autonomous steps where a language model agent handles a task, passes its result to the next agent, and repeats until a business outcome is reached. It is not a single chatbot. It is a workflow. In my setup, one agent researches a prospect, another writes the outreach message, a third checks it against my pricing rules, and a fourth logs everything into my invoicing system.

## The stack I actually use

I run this on a combination of no-code and code tools so I do not have to manage servers.

- **Framework:** CrewAI or LangGraph, depending on whether I need strict sequential control or conditional branching.
- **Model:** A large language model API accessed through a provider I already use for other projects.
- **Database:** Airtable for storing leads, pipeline status, and payout records.
- **Automation glue:** Make.com to move data between Airtable, my email sender, and Stripe.
- **Payments:** Stripe for invoicing once a lead converts.

Monthly tool costs stay under $200, not including the LLM API usage, which varies by volume.

## A pipeline I run for lead generation

Here is the exact flow I use for a service-based offer:

1. **Intake:** A form submission lands in Airtable with a website URL and budget range.
2. **Research agent:** Visits the URL, extracts the business niche, team size, and whether they already use a competitor. Output: a structured JSON object.
3. **Qualify agent:** Compares the research against my ideal client profile. If budget is under $1,000 or the niche is excluded, the pipeline stops and sends a polite decline email.
4. **Outreach agent:** Drafts a cold email using the research details and my offer template. It references one specific thing from the website so it does not look like spam.
5. **Review agent:** Checks the draft for banned phrases, length, and placeholder errors. If it fails, it rewrites once. If it fails again, it flags the record for me.
6. **Send and log:** Make.com sends the email through SendGrid and marks the Airtable record as "Contacted."

I track conversion at each step. On average, 60 percent of form submissions pass qualification, 40 percent of qualified leads get an email sent, and about 12 percent of those emails turn into a booked call.

## Where the money actually comes from

The pipeline itself does not earn money. It earns time. By automating research and first contact, I can handle four times the lead volume without hiring an assistant. The revenue comes when a lead books a call and signs a service agreement. I invoice through Stripe, and the pipeline records the payment so I know which lead source produced which client.

## The honest limitation

LLM agents hallucinate details. About one in ten outreach emails includes a slightly wrong claim about the prospect’s business, even after the review agent checks it. I have to spot-check a sample of outputs every week, and if I scale volume without increasing review, the error rate climbs fast. The trade-off is speed versus accuracy: the faster the pipeline runs, the more manual oversight it needs to avoid sending incorrect information to prospects.

## How to start without breaking anything

Pick one repetitive task in your earning process that has clear inputs and outputs. Build a two-agent pipeline
