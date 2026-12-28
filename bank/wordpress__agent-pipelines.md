# Agent pipelines

# How I Built an Agent Pipeline That Runs My Online Earnings

I stopped manually qualifying leads and built an agent pipeline instead. It is a chain of four connected agents that takes raw input from a website form, enriches it, scores it, and either books a call or sends a rejection email—all without me touching it.

Here is the exact pipeline I run.

## Stage 1: Intake

A webhook catches submissions from a Typeform. The payload hits an n8n workflow that writes the name, email, and business URL into a Google Sheet row. I use Google Sheets as the source of truth because it is easy to audit when something breaks.

## Stage 2: Enrichment

A Python agent reads the new row, visits the business URL, and pulls the company description, estimated employee count, and tech stack. I use the Serper API for search and BeautifulSoup for scraping. If the site is unreachable, the agent marks the row "insufficient data" and stops. This keeps bad data from polluting the next stage.

## Stage 3: Scoring

A second agent, prompted with my ideal customer profile, scores the enriched data from 1 to 100. I weigh three factors: industry fit (40 points), company size (30 points), and tech stack compatibility (30 points). Anything above 70 moves forward. Anything below 40 gets an automated rejection email through the Gmail API. The middle range gets a follow-up question sequence.

## Stage 4: Handoff

Qualified leads trigger a Calendly booking link and a Slack message to my phone. The Slack message includes the lead's score, company name, and a one-sentence summary written by the agent. I have 24 hours to confirm the call. If I do not respond, the pipeline sends a second email and moves the lead to a "cold" tab in the sheet.

## The Numbers

I process about 300 submissions per month through this pipeline. Roughly 18 percent score above 70. Of those, about 12 percent book a call. Before the pipeline, I spent six hours a week sorting emails and copying data into spreadsheets. Now I spend about 20 minutes a week reviewing the Slack log and adjusting scoring weights.

My monthly stack costs $89: n8n self-hosted on a small VPS, Serper API credits, and Gmail API usage. That is less than one hour of my time at my billing rate.

## The Limitation

The pipeline works only as well as the weakest input source. If a lead enters a fake URL or a website changes its structure, the enrichment agent returns blank fields, and the scoring agent guesses based on incomplete data. I check the "insufficient data" tab daily to catch these failures, but I cannot fully automate away bad inputs.

If you are building one, start with two stages, not four. Prove the data flow works before you add scoring and handoff logic. A broken pipeline costs more time than manual work.
