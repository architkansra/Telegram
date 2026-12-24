# Zero-cost automation

# Zero-Cost Automation: What I Actually Run for Free

I run about a dozen small automations and I have never paid a subscription for any of them. The trick is not finding the one magic free tool. It is stacking free tiers, self-hosting where it is cheap, and being honest about what each tier will and will not do.

This is the exact setup I use for a one-person operation that publishes content, syncs data between apps, and monitors a few things while I sleep.

## The constraint I set

I gave myself a hard rule: no automation may cost money to run. If a task genuinely needs a paid service, I either do it manually or skip it. That rule sounds annoying but it forced me to learn which automations actually matter. Most of the ones I thought I needed turned out to be nice-to-haves.

The honest answer to "what does free automation cost" is: your time, once, to set it up, plus occasional maintenance when a free tier changes its limits.

## The stack

- **n8n** self-hosted on a small VPS I already pay for (so marginal cost is zero). n8n itself is free and open source. This is the brain. It replaces Zapier for 90% of my flows.
- **GitHub Actions** for scheduled jobs. Free for public repos, and the free minutes on private repos cover my needs easily. I use this for cron-style tasks: fetch a feed, check a price, run a script.
- **Cloudflare Workers** free tier for tiny HTTP endpoints and webhooks. 100,000 requests per day is more than enough for my use.
- **Google Sheets** as a poor man's database. Free, and every tool on earth can write to it.
- **Telegram bot** for notifications. Free, and the API is simple.
- **Make.com** free tier as backup when I need a quick integration n8n does not have built in. 1,000 operations per month.

## Flow 1: Content syndication

When I publish a post, I want it pushed to two secondary platforms and a notification sent to a Telegram channel.

1. The publish action fires a webhook to an n8n workflow.
2. n8n formats the payload and POSTs to platform A's API.
3. A second branch POSTs to platform B's API.
4. A third branch sends a Telegram message with the title and link.

Total code: one n8n workflow with three HTTP request nodes. Setup time: about 40 minutes, most of it reading each platform's API docs. Running cost: zero.

## Flow 2: Price and availability monitor

I monitor a handful of product pages and get alerted when something changes.

1. A GitHub Actions workflow runs every morning via cron.
2. It fetches each URL, extracts a CSS selector with a small Python script using BeautifulSoup.
3. It compares the result to the previous value stored in a JSON file committed to the repo.
4. If anything changed, it sends a Telegram message and opens a GitHub issue as a log.

No database needed. The git history is the database. Setup time: about two hours because I wrote the selector logic carefully. Running cost: zero.

## Flow 3: Lead capture to sheet

A simple landing page form submits to a Cloudflare Worker, which appends a row to Google Sheets via the Sheets API, then sends me a Telegram ping.

The worker is maybe 40 lines of JavaScript. The whole thing runs well inside the free tier. I never touch it.

## The honest limitation

Free tiers break. Not often, but they break. Make.com changes operation counting. GitHub Actions adjusts minute limits. n8n self-hosted needs me to update it and occasionally restart it when a node hangs. Cloudflare Workers have CPU time limits per request that bite if you do heavy work inside them.

The trade-off is this: I save money and I pay in attention. Every few weeks something needs a small fix. I accepted that deal because my time spent fixing is still far less than a paid subscription would cost, and I learn the systems deeply enough that I can debug them fast.

If you are running a business where an hour of downtime costs real money, this stack is the wrong choice. Pay for managed automation and sleep. If you are a solo operator with patience and curiosity, free automation is genuinely viable, and the skills you build transfer directly into paid work later.

## Where to start

Pick one manual task you do every week. Automate only that. Do not build the whole stack on day one. One working flow teaches you more than ten tutorials. Once it runs reliably for a month, add the next one. That is how the dozen I run actually happened.
