# Agent pipelines

# How I Build Agent Pipelines for Automated Online Earnings

I run three agent pipelines that handle content publishing, affiliate link insertion, and earnings tracking without me touching them after setup. This is not a theory post. It is the exact architecture I use, with the tools, steps, and one honest trade-off included.

## What an agent pipeline means here

An agent pipeline is a sequence of autonomous steps where each agent hands off structured data to the next. In my setup, one agent scrapes a merchant page, another rewrites the product summary, a third publishes it to WordPress, and a fourth logs the affiliate click and payout. The pipeline runs on a schedule. I only intervene when something breaks.

## The stack I use

- **n8n** for workflow orchestration and scheduling
- **Puppeteer** for headless browser scraping
- **OpenAI API** for rewriting and formatting
- **WordPress REST API** for publishing
- **Airtable** as the queue and source of truth
- **Stripe webhooks** for conversion tracking

Total monthly tool cost sits around $90, not counting hosting.

## Build steps

### Step 1: Create the intake queue
I maintain an Airtable base with three columns: Source URL, Affiliate ID, and Status. When I add a URL, Status is set to "Pending." n8n watches this table every six hours and pulls rows where Status equals "Pending."

### Step 2: Scrape the source page
The first agent launches Puppeteer, loads the merchant URL, and extracts the product title, price, description, and main image URL. I save this raw data as JSON and pass it forward. If the page requires a login or shows a CAPTCHA, the agent marks the row as "Blocked" and stops.

### Step 3: Rewrite with a language model agent
The second agent receives the JSON and sends it to the OpenAI API with this instruction: rewrite the product description into a 300-word WordPress post, keep the tone helpful rather than salesy, include one H2 heading, and output HTML ready for the WordPress editor. I store the generated HTML back in Airtable.

### Step 4: Publish to WordPress
The third agent authenticates to the WordPress REST API using an application password. It creates a new post with the generated HTML, sets the category to "Reviews," and inserts my affiliate link into the first mention of the product name. It then updates the Airtable row to "Published" and saves the WordPress post ID.

### Step 5: Track earnings
When a visitor clicks the affiliate link and completes a purchase, Stripe sends a webhook to n8n. The fourth agent matches the transaction to the affiliate ID, finds the corresponding WordPress post ID, and logs the commission amount in a Google Sheet. I review that sheet once a week.

## Real numbers from my setup

- Pipeline count: 3 active pipelines
- Run frequency: every 6 hours
- Average posts generated per week: 12
- Average time from URL entry to live post: 8 minutes
- Average monthly income attributed to these pipelines: $400 to $700, depending on niche seasonality

## The honest limitation

Scraping is fragile. If a merchant changes their HTML class names or adds a bot-protection layer, the Puppeteer agent returns empty fields and the pipeline stalls. I spend roughly two hours per month updating selectors and fixing broken scrapes. The trade-off is speed versus maintenance: the pipeline publishes fast, but it is not fully set-and-forget.

If you are building your own, start with one pipeline and one merchant. Get the handoff between scraper and writer stable before you add the publishing and tracking agents.
