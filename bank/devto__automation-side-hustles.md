# Automation side hustles

# I Made $340/Month Automating a Boring Task Nobody Wanted to Do

Six months ago I was manually checking a competitor's pricing page every morning. It took about twelve minutes. I finally automated it on a Saturday afternoon with a forty-line Python script and a cron job. The script emails me a diff whenever something changes. That's not the side hustle — the side hustle is that I now do the same thing for three small e-commerce shops, and they pay me $90–$150 a month each to keep the feeds running.

This is the pattern I've found works: find a repetitive, low-drama task that a business already pays a human to do, replace the human part with a script, and charge a fraction of the labor cost. Automation side hustles aren't about building the next SaaS. They're about being the person who already has the script.

## The Three Shapes That Actually Work

**Price and inventory monitoring.** Retailers need to know when a supplier changes stock or price. I use `httpx` + `BeautifulSoup` (or Playwright when the site is JavaScript-rendered), store the previous snapshot in a SQLite file, and diff on each run. Cron triggers it every four hours. Delivery is a plain email or a Slack webhook. Charge per monitored URL: $15–$40/month. Margin is basically 100% after setup.

**Lead list enrichment.** A small agency gave me a CSV of 2,000 companies and wanted LinkedIn employee counts and tech-stack hints appended. I wrote a script using a scraping API (ScrapingBee, $49/mo plan) plus a cached company domain lookup. Took me a weekend. Billed $0.15 per row. That's $300 for roughly nine hours of work, and I reused 70% of the code for two more clients.

**Scheduled reporting.** One client wanted a weekly PDF of their Shopify sales broken down by channel, emailed to the founder every Monday at 7am. I used the Shopify Admin API, `pandas` for aggregation, and `reportlab` for the PDF. Took four hours to build. They pay $120/month. I haven't touched it in five months.

## My Actual Stack

- **Python 3.11** for everything. Not Node, not Go. Python because most of the libraries I need already exist and the debugging is fast.
- **n8n** (self-hosted on a $5 VPS) for the glue work: cron triggers, email delivery, Slack messages, retry logic. I switched from Zapier because at 15+ zaps the pricing gets painful. n8n is free and the visual editor means I can hand a workflow to a client and they can see what it does.
- **Playwright** when the target site needs JavaScript. Slower, heavier, but it works.
- **SQLite** for state. I resisted Postgres for these small jobs and I was right. Each client gets their own `.db` file. Backups are a `cp` command.
- **systemd timers** or **cron** for scheduling. Nothing fancy.

## How I Find Clients

I don't cold-email. I post in two places: local business Facebook groups and a niche Slack community for indie e-commerce operators. My pitch is one sentence: *"I automate the boring recurring task you're currently paying someone $15/hour to do, and I charge a flat monthly fee."* That's it. I've gotten four clients from that sentence. Two came from referrals after the first one worked.

## The Pricing Rule I Use

Charge 30–40% of what the manual task costs them in labor. If a human spends six hours a week at $18/hour, that's ~$430/month. I charge $150. The client feels like they're getting a deal. I feel like I'm getting paid to maintain a script. Everyone wins, and the gap is my margin.

## The Honest Limitation

The part nobody warns you about: **sites change.** A client's supplier redesigned their product page in March and my selector broke silently for eleven days. Nobody noticed because the email still sent — it just said "no changes." I now run a health check that verifies each scrape returns a non-empty payload and alerts me if it fails twice in a row. Maintenance is the real job. Budget roughly two hours per client per month for breakage, and price accordingly. If you price at $30/month for a scraper you'll hate your life.

## Where to Start This Weekend

Pick one task you already do manually. Write the script. Run it for yourself for two weeks. If it saves you time, that's your proof of concept and your sales demo. Then find one person who has the same problem and offer to set it up for free for the first month. After that, charge. The whole thing can be live in a weekend. The first $100 is the hardest; after that it compounds.
