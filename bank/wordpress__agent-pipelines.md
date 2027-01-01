# Agent pipelines

# How I Built an Agent Pipeline That Runs My Online Earnings

I stopped checking my earnings dashboard every morning because the pipeline does it for me. An agent pipeline is a chain of autonomous workers where the output of one agent becomes the input for the next. Instead of me manually researching a niche, writing content, posting it, and inserting affiliate links, I built a sequence that handles each step and hands off to the next without me touching it.

Here is the exact setup I use, the tools in the stack, and the trade-off you should know before you build your own.

## What the Pipeline Does

My pipeline watches for product signals, validates demand, writes comparison content, publishes it, and places monetization links. It runs on a schedule, not on my motivation. I have five agents in the chain:

1. **Signal agent** — scans keyword data and marketplace feeds for products with steady search volume and low competition.
2. **Research agent** — pulls specifications, pricing, and user reviews from public sources to build a fact sheet.
3. **Writing agent** — turns the fact sheet into a 1,200-word review with a buying guide structure.
4. **Publish agent** — formats the article and pushes it to my WordPress site via API.
5. **Monetization agent** — inserts affiliate tracking IDs, checks that links resolve, and logs expected commission rates.

Between agents, I use a small database to store state. If agent two fails to find enough review data, agent three never starts. That prevents low-quality content from going live.

## The Stack I Use

- **Orchestration framework:** CrewAI (you can substitute LangChain or AutoGen; the logic is the same)
- **Language model:** A mid-tier large language model accessed through an API
- **Database:** Airtable for tracking pipeline runs, agent outputs, and commission IDs
- **Automation glue:** Make.com to trigger the pipeline on a timer and move data between services
- **Publishing:** WordPress REST API for automated posting
- **Search and data:** Serper.dev for search results and a lightweight scraper for product pages

Monthly tool costs run between $120 and $180 depending on API usage. I do not use enterprise plans.

## How I Built It, Step by Step

**Step 1: Define the trigger.**  
I decided the pipeline should run every six hours. That is frequent enough to catch new product launches but not so frequent that it burns through API credits. I set a Make.com scenario to start the CrewAI flow on that schedule.

**Step 2: Build the signal agent.**  
This agent takes a seed list of categories (for example, "home office gear" or "kitchen appliances") and checks search volume and affiliate program availability. It outputs a shortlist of five to eight products per run. I hard-coded a rule: skip anything with fewer than 500 monthly searches or a commission rate below 3 percent.

**Step 3: Build the research agent.**  
For each product on the shortlist, this agent pulls the official product page and two independent review sources. It extracts price, warranty terms, main features, and common complaints. It saves everything to an Airtable record. If it cannot find at least two independent sources, it marks the product as "insufficient data" and stops.

**Step 4: Build the writing agent.**  
This agent receives the research record and writes a review article. I gave it a strict outline: introduction, who this is for, key specs, pros and cons, alternatives, and verdict. It must include a comparison table. I set a word count target of 1,000 to 1,400 words and instructed it not to invent prices or release dates.

**Step 5: Build the publish agent.**
