# Automation side hustles

# How I Turned Weekend Automation Scripts Into a Steady Side Income

I didn't start an automation side hustle with a grand plan. I got tired of watching a friend manually copy order data between Shopify, Google Sheets, and a fulfillment portal every morning. I wrote a small Python script using the Shopify Admin API and the Sheets API, scheduled it with cron, and charged $300. That single invoice is what convinced me there was real money in boring automation.

## What I Actually Sell

Nobody pays me for "AI." They pay me for hours back. The work that converts is unglamorous:

- Moving leads from Facebook Lead Ads into HubSpot and Slack
- Parsing PDF invoices into accounting software fields
- Syncing inventory between a Shopify store and a wholesale portal
- Generating weekly client reports from three ad platforms
- Routing support emails to the right owner based on keywords

One concrete example: a 12-person agency was spending roughly 6 hours per week manually re-entering leads. I built an n8n workflow with a webhook receiver, field mapping, and a Slack notification. Runtime dropped to about 10 minutes. I charged $900 for setup plus $75 per month for monitoring.

## The Stack I Use

I keep the toolset small on purpose:

- **n8n**, self-hosted on a $5 per month VPS, for visual workflows clients can later inspect
- **Make** when a client wants to own and edit the automation themselves
- **Python** with `requests`, `pandas`, or `playwright` when an API is messy or missing
- **Stripe** for invoicing and recurring retainers
- **GitHub** private repos for version control of every script
- **Loom** for handoff videos

n8n is my default because I can self-host it, export workflows as JSON, and hand the file to a client. Make is faster for one-off jobs but locks the client into a subscription they may not want to manage. Python is the escape hatch for anything involving scraping, complex transforms, or rate-limit handling.

## My Delivery Process

I follow the same six steps on every gig:

1. **Audit (30 minutes).** Screen share, record the session, and ask them to show me the actual clicks. "Show me the clicks" finds edge cases that descriptions hide.
2. **Map the flow.** I sketch it in Excalidraw and mark failure points: missing fields, null values, rate limits, timezone mismatches.
3. **Build in staging.** I run the automation against 50 real-ish records and inspect every output before touching production.
4. **Deploy with logging.** Every run writes a row to a Google Sheet or streams to a logging endpoint. If something fails at 2 a.m., I want a record, not a mystery.
5. **Handoff doc.** One page: environment variables, restart steps, where logs live, and a 3-minute Loom walking through it.
6. **30 days of included support.** After that, it moves to the retainer or they self-serve.

## Pricing

I price on outcome, not hours. A client saving 6 hours per week at $40 per hour in labor value is worth far more than the 4 hours it
