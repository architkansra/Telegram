# Agent pipelines

# My Agent Pipeline Setup for Automated Online Earning

I run agent pipelines to handle repetitive steps in my online earning setup instead of doing them manually. A pipeline is a sequence of autonomous agents that pass work to each other without human intervention between stages. I use mine for lead qualification, content drafting, and offer delivery.

## The stack I actually use

- Python 3.11 for orchestration
- LangChain for agent chaining
- OpenAI API for reasoning and generation
- n8n for visual workflow triggers and webhooks
- PostgreSQL for state and run history
- Redis for short-term caching between steps
- Docker to keep the environment identical across machines

Monthly infrastructure cost lands between $30 and $90 depending on volume. Token usage is the variable piece.

## How the pipeline is structured

My pipeline has four stages. Each agent receives input, does one job, and writes output to a shared database before handing off to the next agent.

**Stage 1: Intake agent**  
Watches a webhook from my landing page form. Validates email format, checks if the domain is disposable, and scores budget seriousness on a scale of 1 to 5. It auto-rejects about 40 percent of submissions that score below 3.

**Stage 2: Research agent**  
Takes the accepted lead’s website URL, scrapes the homepage and pricing page, then writes a three-sentence business summary. It uses roughly 1,500 tokens per run and saves the summary to PostgreSQL.

**Stage 3: Offer agent**  
Matches the summary against four service tiers I maintain in a spreadsheet. It drafts a proposal, generates a PDF, and calculates a price based on the tier. Proposals above $2,000 get flagged for my review.

**Stage 4: Delivery agent**  
Sends the PDF via SendGrid, logs the send time and message ID to PostgreSQL, and creates a Trello card only if the lead replies within 48 hours.

A full run takes 12 to 18 seconds. Cost per run is about $0.04 to $0.07. I process roughly 200 runs per month.

## One honest limitation

The biggest trade-off is latency versus autonomy. Because each agent waits for the previous one to finish and write to the database, a slow API response in stage two stalls the entire chain. I have seen single runs stretch past 90 seconds when an external site is slow to scrape, which means I cannot promise instant delivery to leads. I mitigate this with a 30-second timeout and a retry queue, but the delay remains.

## How I deploy it

1. Write each agent as a separate Python module with a single `run(input_dict)` function.
2. Wrap each module in an n8n HTTP Request node or a custom Python node.
3. Connect nodes in sequence: intake → research → offer → delivery.
4. Add a PostgreSQL node after every stage to save state. If the pipeline breaks at stage three, I can resume from stage two without re-scraping.
5. Set a webhook URL in n8n and point your form or lead source to it.
6. Monitor failed runs in a dashboard. I check the error log once a week and reprocess anything stuck in a retry loop.

Agent pipelines work best when each stage has a narrow, verifiable output. If you try to make one agent do everything, debugging becomes impossible and costs spike. I keep my agents small, cheap, and replaceable.
