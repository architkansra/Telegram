# Automation side hustles

- DigitalOcean droplet: $5/month (1 CPU, 1 GB RAM)
- n8n Docker container: free (self‑hosted)
- Notion personal plan: free (up to 1,000 blocks)
- Stripe account: 2.9 % + 30¢ per transaction (no upfront cost)

## Honest limitation

The biggest trade‑off is the initial learning curve; setting up the self‑hosted n8n instance required a few evenings of debugging Docker commands and writing a small JavaScript snippet. Once running, the automation runs unattended, but any API rate‑limit changes can abruptly reduce the number of tasks you can process.

## Scaling tips

- Move the workflow to a cheaper VPS if traffic grows; a $4/month Linode instance handles 10,000 tasks easily.
- Add a monitoring webhook to Slack so you’re alerted when a step fails.
- Diversify by chaining multiple workflows; each new micro‑task can be billed independently.

This approach lets you turn a few lines of code into a repeatable income stream without needing a full‑time job. The only constraint is the time you invest upfront to build and test the pipeline.

# Automation Side Hustles

I started by wiring a simple workflow with n8n on a $5 DigitalOcean droplet. The droplet runs a Python script that pulls data from a public API, processes it, and posts to a Twitter bot. The whole stack costs less than $10 per month and handles about 300 tasks daily.

## Choosing the right tool

- **n8n**: open source, self‑hosted, supports unlimited workflows. I installed it via Docker and set a limit of 500 executions per month on the free tier.  
- **Zapier**: if you prefer a hosted solution, the free plan gives 100 tasks per month, which is enough for low‑volume tasks like email parsing.  
- **Make (Integromat)**: offers 1,000 operations per month on the free tier; I used it to connect a Google Sheet to a Stripe webhook.

## Step‑by‑step workflow

1. **Define the micro‑task** – I created a service that scrapes product titles from an e‑commerce site and writes them to a Notion database.  
2. **Set up the trigger** – Used n8n’s HTTP Request node to poll the site every 6 hours (the interval can be adjusted).  
3. **Parse and transform** – A JavaScript code node extracts the title and price, then formats a JSON payload.  
4. **Store the result** – The “Notion” node adds a new row; the database URL is kept in an environment variable.  
5. **Monetize** – I charge $2 per entry. With an average of 50 entries per day, the side hustle nets roughly $300 a month.

## Tools and costs

- DigitalOcean droplet: $5/month (1 CPU, 1 GB RAM)  
- n8n Docker container: free (self‑hosted)  
- Notion personal plan: free (up to 1,000 blocks)  
- Stripe account: 2.9 % + 30¢ per transaction (no upfront cost)

## Honest limitation

The biggest trade‑off is the initial learning curve; setting up the self‑hosted n8n instance required a few evenings of debugging Docker commands and writing a small JavaScript snippet. Once running, the automation runs unattended, but any API rate‑limit changes can abruptly reduce the number of tasks you can
