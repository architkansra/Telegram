# Automation side hustles

# I Made $1,200/Month Automating Boring Tasks for Small Businesses — Here's the Playbook

I didn't learn automation from a course. I learned it because a friend running a landscaping company was spending six hours every Monday copying leads from emails into a spreadsheet, then texting each one. I offered to automate it for $50. He said yes. That was three years ago.

Today I run a small automation side practice on evenings and weekends. It consistently clears $1,200 a month, sometimes more. The work is unglamorous: connecting forms to CRMs, scraping directory listings, routing invoices, sending follow-up emails. Nobody will write a headline about it. That's partly why it pays.

This is the playbook I wish I'd had.

## The Three Buckets of Automation Work

After about forty client jobs, I've noticed the work sorts into three buckets. Knowing which bucket a job falls into tells me the price and the effort.

**Bucket one: "Glue" work.** A business uses Tool A and Tool B, and data has to move between them by hand. Zapier, Make (formerly Integromat), or n8n handles 80% of this. I charge $150–$400 per workflow depending on branches and error handling. These take me two to six hours.

**Bucket two: "Scrape and structure" work.** Someone needs data from websites that don't offer APIs: competitor pricing, real estate listings, government filings, B2B directories. Playwright or Puppeteer does the scraping; Python plus pandas cleans it; I deliver a CSV or a Google Sheet that refreshes on a schedule. $300–$900 per job. The hard part isn't the scraping — it's handling pagination, rate limits, and sites that change their markup every few weeks.

**Bucket three: "Custom bots."** Small tools that do something specific: a Discord bot that posts new listings to a channel, a script that generates weekly PDF reports from a database, a Chrome extension that fills a form. $500–$1,500. These are the most fun and the most underpriced by beginners.

## The Stack I Actually Use

I'm not religious about tools. Here's what's in rotation right now:

- **Make** for visual glue workflows. Faster than Zapier for complex branching, and the pricing is friendlier once a client scales.
- **n8n** (self-hosted on a $5 VPS) when a client is sensitive about data leaving their control, or when I want zero per-task fees.
- **Python with Playwright** for scraping. I moved off Selenium two years ago and never looked back. Playwright's wait conditions alone saved me dozens of hours.
- **Supabase** as a cheap database when a workflow needs to remember state between runs.
- **Google Sheets** as the front-end. Every small business owner already knows it. I've tried giving clients Airtable and Notion dashboards; they prefer Sheets nine times out of ten.
- **Cron on a $5 VPS** for anything that needs to run on a schedule more reliably than a SaaS cron feature.

## How I Find Clients

I don't cold email. I don't run ads. Three channels, in order of what works:

**1. The LinkedIn "boring post."** Once a month I post a short story about a task I automated, with the time saved in hours. Not a humblebrag — a specific before/after. Something like: "A client was manually copying 400 rows a week between Shopify and QuickBooks. Now it takes zero minutes. Here's the shape of the fix." These posts pull two or three inbound messages each. Most don't convert, but the ones that do are pre-qualified.

**2. Referrals from bookkeepers and VAs.** Bookkeepers see the same manual chaos in every client. I found two of them by commenting usefully in a private Facebook group for bookkeepers. One of them has sent me eight jobs. I give her 10% of the first invoice. She earns it.

**3. Local service businesses.** Landscapers, HVAC contractors, cleaners, small e-commerce shops. I walk in, ask what's the most annoying part of their week, and listen. I've closed jobs by sitting in a contractor's truck for twenty minutes while he showed me his clipboard of paper work orders.

## Pricing: The Mistake I Made for a Year

I used to quote hourly. That was a mistake. Automation work has a weird property: the value to the client is enormous (hours saved forever) but the effort to me is small once I know the pattern. Hourly pricing caps my upside and rewards me for being slow.

Now I price per outcome. "I'll connect your intake form to your CRM and your calendar, with a follow-up email sequence, for $600." The client hears a number they can compare against the cost of a VA. I hear a number that, if I'm efficient, works out to $150 an hour.

I also charge a $50/month maintenance retainer on workflows that need watching. About half my clients take it. That's the recurring floor of the $1,200.

## The Honest Limitation

Here's the trade-off nobody mentions: automation clients don't want to think about automation. They want to set it and forget it, and when it breaks at 7am on a Tuesday because a website changed its HTML, they expect me to fix it yesterday. Maintenance is real, unbillable-feeling work, and it scales with the number of live workflows, not with revenue.

I've had months where I spent more time fixing broken scrapers than building new ones. The fix was boring: I now include a "breakage budget" in every quote — one hour of free fixes per month for the first three months, billed after that. Clients accept it because it's framed as a warranty. I accept it because it keeps me honest about fragility.

If you're starting out, build fewer, more robust workflows. A scraper that breaks every two weeks is not a product; it's a second job.

## Getting Started This Weekend

If you want to test this, don't build a portfolio site. Do this:

1. Pick one business you already know — a friend's, a former employer's, your own side project.
2. Find one task done by hand that happens at least weekly.
3. Build the automation. Time it. Document the hours saved.
4. Ask if you can show it to one other person in their industry.

That second person is your first paying client. The first one is your case study. The case study is worth more than the $50 you didn't charge.

The work isn't glamorous. But it's real, it compounds, and once you've built thirty of these, you'll
