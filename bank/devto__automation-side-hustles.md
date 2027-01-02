# Automation side hustles

# I Built a $400/Month Side Hustle Automating Other People's Boring Work

The idea arrived while I was automating my own job. I'd written a small Python script that scraped three supplier websites, matched prices against my company's ERP, and emailed me a diff every morning. It took about four hours to build. It saved me roughly two hours a week. Not life-changing, but it felt like a superpower.

Then a friend who runs a small e-commerce store asked me how much time I spent on "that price thing." He was doing the same comparison manually, across five sites, every Tuesday. I built him a version. He paid me $150. Then he told two people. Then I had a side business I hadn't planned.

Here's what I learned running it.

## What I Actually Sell

I don't sell "automation" as a buzzword. I sell hours back. Concretely, I build scripts and small pipelines that do repetitive data work: scraping, matching, transforming, emailing. The deliverable is usually a Google Sheet that updates itself, a scheduled email digest, or a webhook into whatever the client already uses.

The most common requests, in rough order of frequency:

- **Price and inventory monitoring.** Scrape competitor or supplier sites, compare against a client's catalog, flag changes.
- **Report generation.** Pull data from two or three sources (Shopify, QuickBooks, a Google Sheet), join them, format, email.
- **Lead enrichment.** Given a list of company names, find domains, emails, or LinkedIn URLs.
- **File wrangling.** Rename, reformat, merge, or validate CSVs that arrive from partners in inconsistent shapes.

Each of these sounds trivial. Each of them is, in fact, a tiny pile of edge cases. That's where the money is.

## The Stack (Cheap on Purpose)

I keep the tooling deliberately boring and cheap, because my clients are small and my margin depends on low overhead.

- **Python** with `requests`, `BeautifulSoup`, `playwright` (for JS-heavy sites), and `pandas`.
- **Google Sheets API** or **Airtable API** as the delivery layer. Clients already understand spreadsheets. Handing them a new dashboard is friction; handing them a sheet is a gift.
- **GitHub Actions** for scheduling. Free tier is generous, and cron syntax is forgiving.
- **SendGrid** or plain Gmail SMTP for email delivery.
- **Stripe** for invoicing. I send a link, they pay, I start.

Total recurring cost: roughly $12/month across a handful of paid tiers. I do not rent servers. GitHub Actions plus a Sheets API key gets me 90% of the way.

For clients who need something always-on rather than scheduled, I'll deploy a tiny Flask app to a $5 VPS or to Render's free tier. I resist this. Scheduled jobs break less and cost nothing.

## Pricing That Doesn't Bite Me Later

My first mistake was charging per project. I built a price monitor for $300, then spent six months fixing it every time the target site changed its HTML. Unpaid maintenance ate the profit.

I switched to a flat monthly retainer model with a clear scope:

- **Setup fee:** $150–$400, depending on complexity.
- **Monthly:** $40–$120, depending on number of sources and run frequency.
- **Maintenance clause:** if the source site changes structure, that's a billable change, not free support.

The monthly retainer is the real product. The setup fee mostly covers my time on the first build. After month three, the script is stable and I'm earning $60–$120 for maybe twenty minutes of monitoring a month.

I'm transparent about this. I tell clients: "You're paying me to keep this working, and to notice when it breaks before you do." They understand. They've all had a "free" spreadsheet that silently stopped updating.

## The Part Nobody Warns You About

Scraping is the easy half. The hard half is **data that lies**.

A supplier site will list a product as "in stock" when it isn't. A price will include a currency symbol that isn't the currency. A CSV will have a header row that's actually two header rows. Dates will arrive in four formats. SKUs will have leading zeros stripped by Excel somewhere upstream.

I now budget roughly 40% of build time for validation and edge-case handling, not for the happy path. My checklist for any new client:

1. Run the script against real data for a week before handoff. Don't trust the demo.
2. Log every row that fails to parse, with the raw input. Email me a digest of failures daily.
3. Write assertions: "price must be > 0 and < 100000." When an assertion fails, the script emails the client instead of silently writing garbage.
4. Keep a `raw/` folder of every input snapshot, so we can replay and debug.

That last one saved me twice when a client said "the numbers changed and we don't know why." I could replay Tuesday's scrape against Wednesday's and find the diff. The reason, both times: the site had changed a price field from dollars to cents for one category. Silent, plausible, wrong. The kind of bug that quietly costs someone money.

## Honest Limitation

This model has a ceiling, and I hit it around $400/month. Here's why: each client adds a small but real maintenance burden, and the work doesn't compound the way software products do. I'm not building a SaaS. I'm building a portfolio of fragile little machines, each tied to someone else's website.

When a client's source site does a full redesign, that's a rebuild, not a patch. Two of those in one month and I'm working for free. I've turned down two clients because their sources were too volatile — one was a site that changed markup roughly every three weeks, and I could see the support cost in advance.

The realistic path upward is productizing: taking the three or four most common requests and turning them into a small self-serve tool. I haven't done that yet. It's the next project, and it's harder than it sounds, because the edge cases are the product.

## If You Want to Start

Skip the "automation agency" branding. Find one person who does a repetitive task by hand, watch them do it once, and automate one piece of it. Charge $100. Fix what breaks. Repeat. The first client teaches you what to actually build. Everything I've described above came from getting that first $150 job slightly wrong and being too stubborn to quit.
