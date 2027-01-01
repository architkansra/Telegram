# AI workflows

# How I Built an AI Workflow That Handles My Client Intake

I used to spend the first hour of every workday copying form responses into a Notion database, Googling each new client’s company, and drafting a short summary for my notes. It was repetitive, and I kept forgetting one detail or another. I built an automated workflow to take over that intake work, and it now runs without me touching it.

Here is the exact setup I use.

## The trigger

A potential client fills out a short form on my website. I use Tally for the form because it sends data instantly to the next step. The form asks for name, email, company website, budget range, and one open-ended question: “What are you trying to fix?”

## The automation

I run the workflow through Make.com. When a new form submission arrives, Make triggers a scenario with four modules:

1. **Parse the response.** I send the open-ended answer to an AI model via API with a prompt that extracts three fields: the client’s primary goal, their urgency level, and whether they mentioned a competitor. I save those as separate variables.
2. **Research the domain.** I pass the company website to Perplexity with a prompt asking for a one-paragraph summary of what the business does and who their customers are.
3. **Write the summary.** I combine the parsed fields and the Perplexity research into a second AI prompt that drafts a 150-word client brief in my voice.
4. **Log and notify.** Make creates a new page in my Notion client database with the name, email, budget, extracted fields, AI summary, and a link to the original form. Then it sends me a Slack message: “New intake ready for review.”

The entire chain finishes in about 90 seconds. When I open Slack, the brief is already waiting.

## What I actually do

I do not send the AI draft straight to a client. I read it once, tweak two or three sentences, and move the Notion page from “Incoming” to “Reviewed.” That manual step takes me roughly two minutes per client.

## The trade-off

The honest limitation is accuracy. The AI extracts the structured facts correctly about four out of five times, but it sometimes misreads tone in the open-ended answer or hallucinates a detail from the company website. I treat every output as a first draft, not a final document. If I skipped my review pass, I would send the wrong context to a client once every few weeks.

## Why this shape works

The workflow only handles intake. It does not write proposals, schedule calls, or follow up. Keeping the scope small means the automation breaks rarely, and when it does break, I notice immediately because a Slack message never arrives. I add new clients to Notion, I just no longer type their details by hand.
