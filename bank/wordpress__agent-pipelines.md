# Agent pipelines

# How I Build Agent Pipelines for Automated Earnings

I run a small automated earning system that depends on agent pipelines. Rather than building one large bot that tries to do everything, I split the work into a chain of agents. Each agent has one narrow job, takes structured input, and passes output to the next agent in line. This setup has been more stable and easier to debug than a single all-purpose automation.

## What an agent pipeline means to me

An agent pipeline is a sequence of LLM-powered steps connected by data handoffs. In my system, the pipeline moves like this:

1. A discovery agent scans source data and emits candidates.
2. A filter agent scores those candidates against hard rules.
3. A writer agent converts approved candidates into marketplace listings.
4. A publisher agent pushes the listings to sales channels.
5. A monitor agent checks performance and triggers price changes.

Each agent writes to a shared state store, usually a Supabase table, so if the pipeline breaks at step four, I can restart from step three without re-running the scraper.

## My stack

- **Orchestration:** CrewAI with Python
- **LLM:** OpenAI API (GPT-4o-mini for classification, GPT-4 for writing)
- **State and logging:** Supabase (PostgreSQL)
- **Scheduling and webhooks:** Make.com
- **Scraping:** BeautifulSoup and Scrapy
- **Sales channels:** eBay and Shopify APIs

I keep the stack boring. The value is in the pipeline design, not in using the newest framework.

## A concrete pipeline I run

Here is one pipeline I use for reselling digital products:

**Agent 1 — Discovery.**  
Scrapes a supplier feed every six hours. It outputs a JSON array with product title, source URL, and wholesale cost. Typical run: 300 to 400 items.

**Agent 2 — Margin filter.**  
Reads each item, checks current marketplace sold listings for comparable products, and calculates potential markup. It keeps only items with at least a 25 percent estimated margin after fees. It rejects about 70 percent of the discovery output.

**Agent 3 — Listing writer.**  
Takes approved items and writes a title, description, and tags optimized for the target marketplace. It follows a template I refined over about twenty test runs.

**Agent 4 — Publisher.**  
Sends the listing to eBay via API. It waits for a 201 Created response before marking the item as published in Supabase. If the API returns an error, it logs the payload and skips to the next item instead of crashing.

**Agent 5 — Price monitor.**  
Runs once daily. It checks active listings against recent sold data and lowers the price by 5 percent if an item has not sold after fourteen days.

## Numbers I track

- API cost per full pipeline run: roughly $0.60 to $1.10, mostly from the filter and writer agents.
- Items processed per run: around 120 after filtering.
- Listings published per week: between 40 and 60, depending on supply.
- Human review step: I manually approve any item priced above $50 before Agent 4 publishes it.

## One honest limitation

Errors compound. If Agent 2 misreads a sold-listing price and approves a low-margin item, Agent 3 writes a listing for it and Agent 4 publishes it. I lost roughly $120 in one month from a misconfigured margin agent before I added hard price caps and a mandatory human review for high-ticket items. Validation gates between agents are not optional; they are the part that keeps the pipeline from losing money while I sleep.

## How I start a new pipeline
