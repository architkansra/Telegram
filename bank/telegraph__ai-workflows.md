# AI workflows

# Building AI Workflows That Run Without Me

I started automating because I was tired of copying lead details from a form into a spreadsheet, then pasting them into a chat window to draft a reply. My first workflow cost almost nothing to build: a free n8n instance, an OpenAI API key, and a Google Sheet. It took one afternoon to wire together, and it now qualifies inbound messages while I am away from the desk.

Here is how I structure the workflows that actually earn money.

## 1. Capture with a webhook

Every workflow begins with an entry point. I use Tally forms connected to Make via webhook. When someone submits their website and budget, the payload hits Make instantly. I map three fields: name, website URL, and monthly budget. If any field is blank, the scenario stops and logs an error instead of pushing garbage downstream.

## 2. Enrich with AI

The next module sends the website URL to Perplexity with a strict prompt: summarize the business model, estimate company size, and output valid JSON with keys for `industry`, `size_tier`, and `buy_intent`. I parse the JSON in the following module. If the API returns malformed JSON, Make routes the record to a Google Sheet labeled "needs_review" so I can fix it manually later.

I keep the prompt under 200 words. Longer prompts cost more per run and increase latency without improving accuracy.

## 3. Route based on score

I assign a lead score from 1 to 10 inside the AI prompt. The routing logic looks like this:

- Score 8 to 10: create a record in Airtable, send a Slack direct message to my phone, and draft a Gmail reply using a saved template.
- Score 5 to 7: add to a nurture Google Sheet and trigger a three-email sequence spaced four days apart.
- Score 1 to 4: log to a rejection sheet and send a polite decline template.

This split means I only personally engage with the top 20 percent of inbound traffic. The rest runs on autopilot.

## 4. Close the loop in a spreadsheet

I maintain a master Google Sheet with one row per lead. Columns include source, score, AI summary, outreach status, and revenue outcome. Make appends a row at every stage. At the end of each month, I filter by "won" to see which workflows produced actual income. Last month, the top workflow attributed $3,200 in closed projects to leads that required fewer than five minutes of my total attention.

## Tools and costs

I run eight active scenarios. Monthly spend breaks down to roughly $29 for Make, $18 for API usage, $10 for Airtable, and $0 for n8n because I self-host. That is under $60 per month to handle about 150 leads.

## The honest limitation

The trade-off is brittleness. If Tally changes a field name or the AI provider alters its output format, the scenario breaks and I wake up to a queue of failed executions. I do not use these workflows for client invoicing or contract generation because a silent error there costs more than the time saved. For everything else, a manual fallback sheet keeps the business moving while I repair the automation.
