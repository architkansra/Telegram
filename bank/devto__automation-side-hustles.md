# Automation side hustles

# Three Automation Side Hustles That Actually Generate Revenue (Not Just Hype)

I've spent the better part of two years building small automation businesses on the side of my main engineering job. Not the "start a faceless YouTube channel with AI scripts" kind of side hustle — actual systems that solve specific problems for specific people and charge money for the solution. Here's what has worked, what the numbers look like, and where the cracks are.

## The Lead Scraper + Enrichment Pipeline

The first one started because a local marketing agency kept complaining that their VAs spent six hours a day manually finding prospects on LinkedIn and filling Google Sheets with contact info. I built them a script that does the following:

- Pulls businesses matching specific SIC codes from Google Maps API (costs roughly $0.025 per result)
- Enriches each record with an email lookup via Hunter.io ($0.04 per credit on their starter plan)
- Filters out duplicates and invalid domains using a simple Python pipeline
- Delivers the output as a formatted CSV pushed directly into their CRM via Zapier webhook

Total infrastructure cost: about $35/month across API subscriptions and a $5/month DigitalOcean droplet to run the scraper on a cron schedule. I charge the agency $400/month for the service. Their VAs now handle 15 minutes of quality review instead of six hours of data entry.

The honest limitation: Google Maps scraping sits in a legal gray zone depending on your jurisdiction and how aggressively you hit their API. I use the official Places API with proper key management, but if you're tempted to reverse-engineer their front-end endpoints, expect to get blocked and potentially receive a cease-and-desist. Stick to official APIs and accept the higher per-request cost.

## Automated Content Repurposing for Podcasters

Podcasters are great at recording and terrible at distribution. I built a pipeline that takes a single 45-minute episode and produces:

1. A transcript (using Whisper API — about $0.006 per minute of audio)
2. Five pull-quotes formatted as social media graphics (Pillow library in Python for image generation, or the Canva API for nicer templates)
3. A newsletter draft with episode summary and timestamps (GPT-4 API call, roughly $0.03 per episode)
4. Audiogram clips for the three best moments (ffmpeg for waveform generation, moviepy for the final render)

I run this as a monthly subscription at $150 per podcaster. I currently have 11 clients paying this rate. The entire pipeline runs in about 8 minutes once triggered by an RSS feed poll.

The trade-off here is margin compression. Every time I improve the output quality — better templates, smarter summarization, cleaner audiograms — my API costs creep up. I'm currently spending about $18 per client per month in API costs, so my net margin is roughly 88%. Not bad, but it means I can't afford to serve clients who demand unlimited revisions. I cap it at one revision round.

## E-commerce Inventory Monitor with Alert Actions

This one came from a weird angle. I was buying and reselling vintage tools on eBay and wanted to track when specific categories got underpriced listings. I generalized it into a product I now sell to three small e-commerce stores.

The system:

- Monitors competitor product pages every 15 minutes using a headless Chrome instance (Playwright, not Selenium — faster and less likely to get flagged)
- Detects price drops, stock changes, and new listing patterns via DOM diffing and structured data extraction
- Fires alerts through Slack webhooks for immediate human review
- Optionally triggers repricing actions through the store's Shopify or WooCommerce API

I charge $200/month per store. The monitoring server runs on a $20/month Hetzner VPS. My cost per client is about $3/month in compute. Three clients equals $600/month recurring for roughly 4 hours of maintenance work per month.

Where it breaks: anti-bot systems. Amazon, Walmart, and Target actively fight scrapers. I've had to maintain a rotating proxy pool (about $30/month for 1,000 residential IPs) and periodically rewrite my scraping logic when sites change their DOM structure. For clients targeting those specific retailers, I charge a $75/month premium to cover the maintenance overhead.

## What I'd Tell Someone Starting Out

Don't build a product first. Find one person — one business owner, one freelancer, one agency lead — who has a task they describe as "painful and repetitive." Ask them what they currently spend doing it. Then automate that specific thing and charge less than what they currently lose by doing it manually.

The pricing math is simple: if a task costs someone $800/month in labor or opportunity cost, and your automation costs you $35/month to run, you can charge $300–$400 and still feel obviously valuable to them.

Start with one client. Get them paying before you write a single line of code for version two. The temptation to over-engineer is real — I've lost months to building "scalable" architectures for businesses that had exactly one user. Ship the ugly script. Charge the money. Improve later only if the revenue justifies it.

Three side hustles, each generating $400–$600/month, is a combined $1,500–$1,800 in recurring revenue that requires maybe 10–15 hours of total monthly maintenance. That's not a get-rich-quick number. But it's real, it compounds through word-of-mouth referrals, and it doesn't require me to be available at any specific hour of the day.
