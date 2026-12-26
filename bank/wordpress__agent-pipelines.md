# Agent pipelines

# Building Agent Pipelines for Automated Online Earnings

I run three agent pipelines that handle lead generation, qualification, and follow-up for my affiliate and service offers. A pipeline is just a chain of autonomous steps where an LLM decides what to do next based on the output from the previous step. I do not check them daily. They run on schedule and flag exceptions when something breaks.

Here is how I built them, what they cost, and where they fail.

## The Stack I Actually Use

- **n8n** self-hosted on a $6-per-month VPS as the workflow orchestrator
- **Apify** for scraping Google Maps and local business directories
- **Serper.dev** for finding contact pages and email patterns
- **OpenAI GPT-4o mini** for drafting outreach and scoring leads
- **SendGrid** for email delivery
- **Google Sheets** as the lightweight database and lead log

Total monthly tooling cost sits around $40 to $60 depending on volume.

## A Concrete Pipeline Walkthrough

**Step 1: Trigger.**  
n8n runs a cron job every six hours. It pulls a list of target cities and service categories from a Google Sheet.

**Step 2: Scrape.**  
An Apify actor searches Google Maps for businesses matching the query, such as "emergency plumber" or "mobile car detailing," filtered by businesses without a website listed. It returns name, address, phone number, and rating. Cost runs roughly half a cent per record.

**Step 3: Enrich.**  
Serper.dev searches for the business name plus "contact" to locate a contact page or email format. The LLM then drafts a two-sentence critique of their current online presence—missing contact form, no booking link, slow mobile load time, or similar.

**Step 4: Decide.**  
An agent node evaluates the enriched data. If the business has a working contact form and fewer than 50 reviews, it routes to outreach. If the phone number is disconnected or the business is permanently closed, it skips.

**Step 5: Outreach.**  
SendGrid sends a plain-text email using the LLM draft. I cap each pipeline run at 20 emails to stay under spam-filter thresholds. The message references the specific issue found in Step 3 and offers a fixed-price audit.

**Step 6: Log.**  
n8n writes a row to Google Sheets with the lead name, city, status, estimated deal value, and timestamp. If a lead replies, the sheet flags it for manual follow-up.

## Real Numbers From My Setup

Each pipeline processes between 50 and 100 leads per week. My blended cost per qualified lead is about $0.40 in scraping and API fees. One closed service client typically pays $800 to $1,200 per month, so a single conversion covers pipeline costs for several months.

I spend roughly two hours per week reviewing the exception log and adjusting prompts. The rest is hands-off.

## The Limitation

The biggest trade-off is fragility. When a directory changes its HTML structure or Google updates its Maps layout, the scraper breaks and the pipeline returns empty results. I have to spend an hour fixing the selector or switching actors. Agent pipelines are not set-and-forget; they are set-and-monitor.

If you are building your first one, start with a single pipeline and one traffic source. Add complexity only after the first lead pays for the infrastructure.
