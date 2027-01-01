# Agent pipelines

# How I Built an Agent Pipeline for Automated Lead Handling

I built my first agent pipeline because I was tired of manually copying form submissions into a spreadsheet, then emailing each person individually. The pipeline I run now has four agents chained together. When a visitor submits a request on my site, the first agent reads the message, the second agent scores the lead, the third agent drafts a reply, and the fourth agent logs everything to a database. I only step in if the score falls below a certain threshold.

Here is how it works, the tools I use, and where it breaks.

## What an agent pipeline actually is

An agent pipeline is a sequence of autonomous steps. Each step is assigned a specific job and a strict output format. The output of one agent becomes the input for the next. Unlike a simple automation that moves data from point A to point B, an agent can make a judgment call—deciding whether a lead is serious, rewriting a message to match a specific tone, or flagging a request for manual review.

## The stack I use

- **Trigger:** Webform submission captured by Make.com
- **Agent 1 (Intake):** OpenAI GPT-4o-mini via API, parsing name, email, budget, and timeline
- **Agent 2 (Qualification):** Same model, scoring the lead from 1 to 10 based on budget and urgency
- **Agent 3 (Drafting):** Same model, writing a short reply in my voice
- **Storage:** Google Sheets, one row per lead
- **Delivery:** Gmail draft created automatically, not sent without my click

Total monthly cost for API credits and automation runs: roughly $18 to $30, depending on volume.

## The pipeline, step by step

**Step 1: Intake.**  
When the webform fires, Make.com sends the raw text to Agent 1. The prompt instructs it to extract four fields and return clean JSON. If a field is missing, Agent 1 marks it as "not provided" rather than failing.

**Step 2: Qualification.**  
Agent 2 receives the extracted JSON and applies my scoring rules: budget over $1,000 adds three points, timeline under two weeks adds two points, company email adds one point. Anything below five is tagged "low priority."

**Step 3: Drafting.**  
Agent 3 writes a 75-word reply. It references the lead's specific details so the message does not look like a template. The draft lands in my Gmail as a draft message, not a sent email.

**Step 4: Logging.**  
Agent 4 writes a row to Google Sheets with the lead's name, score, status, and a link to the Gmail draft.

**Step 5: My review.**  
I open the sheet once a day. High-scoring leads get a quick edit and a send. Low-scoring leads get archived. The whole review takes about eight minutes.

## Honest limitation

The pipeline struggles with nuance. If a lead writes something sarcastic or uses industry slang the model has not seen in training, Agent 2 can misjudge the score. I have sent polite replies to people who were actually complaining, and I have ignored messages that turned out to be high-value opportunities. The trade-off is speed versus judgment: I save hours of manual work, but I accept a small error rate that requires a daily spot-check.

## Why I keep it running

Before the pipeline, I answered every inquiry myself and often replied hours later. Now, the first response is drafted within seconds of submission. I still write the final sentence and hit send, but the pipeline handles the sorting, scoring, and first draft. That separation is the point: the machine does the repetitive work, and I do the deciding.
