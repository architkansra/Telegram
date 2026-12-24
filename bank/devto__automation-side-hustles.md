# Automation side hustles

# How I Built a $1,200/Month Side Hustle Automating Other People's Busywork

I'm a software developer by day. Three evenings a week, I build automations for small business owners who are drowning in repetitive tasks. Last month that side income crossed $1,200. It took me about four months to get there, and the work is surprisingly low-stress once you have a repeatable process.

This isn't a "make money while you sleep" pitch. It's closer to freelance development with a narrow, boring niche: taking something a person does by hand every week and making software do it instead.

## What the Work Actually Looks Like

A typical client is a consultant, real estate agent, or small e-commerce owner. They have a recurring task that eats 3 to 6 hours a week. Common examples:

- Copying leads from a form into a CRM, then sending a personalized welcome email
- Pulling a weekly sales report from Shopify, formatting it, and posting it to a Slack channel
- Matching invoices in QuickBooks to purchase orders in a spreadsheet
- Following up with past customers 30 days after a purchase with a review request

None of these require writing a full application. They require connecting tools that already exist and handling the edge cases the client never thought about.

## The Stack I Actually Use

I keep the toolset small on purpose. Learning five platforms deeply beats knowing twenty shallowly.

- **Make (formerly Integromat)** for most workflows. Visual, handles branching logic well, and the pricing is friendly for small clients. I use Zapier only when a client already has an account and prefers it.
- **n8n** for clients who want self-hosted or have strict data privacy needs. Slightly more setup, but no per-task pricing.
- **Airtable** as a lightweight database when a client needs a simple approval queue or staging table before data goes into their main system.
- **Google Sheets** as the universal fallback. Every client already understands it, and it's the fastest way to give them a visible record of what the automation did.
- **Python with requests and pandas** for the jobs that don't fit any integration platform. Usually this means scraping a portal that has no API, or transforming a messy CSV into something clean.

I avoided no-code website builders entirely. They look impressive in demos but clients can't maintain them, and maintenance is where the money is.

## A Real Example With Real Numbers

One client runs a small property management company. Every Monday morning, a staff member spent about four hours downloading rent-payment CSVs from three different portals, combining them, flagging late payers, and emailing the owner a summary.

I built the following over two weekends:

1. A Python script using `selenium` to log into each portal and download the CSVs
2. A pandas script that merges them, normalizes the date formats, and flags accounts more than five days late
3. A Make scenario that takes the final CSV, uploads it to Google Drive, and sends a formatted summary email through Gmail

Total build time: roughly 14 hours. Client pays $150/month for hosting, monitoring, and small tweaks. I spent about $8/month on a small VPS to run the Python scripts on a cron schedule.

The client saves roughly 16 hours a month. At the rate their staff member is paid, that's about $240/month in labor. They happily pay $150 because the time savings are reliable and they don't have to think about it. That asymmetry is the entire business model.

## How I Find Clients

I don't run ads. I do three things:

1. **Post in local business Facebook groups and Slack communities** offering a free 30-minute audit. I ask them to describe one task they hate. Usually within two messages I can tell whether it's automatable and roughly how long it'll take.
2. **Ask existing clients for referrals.** This is where most of my work comes from now. Small business owners talk to each other, and "the guy who automated our rent reports" is a memorable introduction.
3. **Write short case studies** on my personal site describing the before and after. No hype, just the task, the tools, the time saved, and a rough price range. Business owners search for exactly these phrases.

Cold outreach to random businesses has a terrible conversion rate for me. The audit-first approach works because it forces them to articulate the pain before I pitch a solution.

## Pricing That Doesn't Undervalue the Work

I charge a setup fee plus a monthly retainer. Setup fees range from $200 for a simple two-step Zap to $1,500 for a multi-system pipeline with error handling and documentation. Monthly retainers run $50 to $250 depending on how many moving parts need watching.

The trap I fell into early was charging only for build time. That ignores the ongoing value of the automation running correctly. A broken integration at 9am on a Monday costs the client their whole morning. I now price the retainer as insurance against that scenario, and clients understand it immediately.

## The Honest Trade-Off

Here's the part that doesn't fit the side-hustle highlight reel: **you are on call for other people's chaos.** When a client changes their CRM password, or an API updates without warning, or a form field gets renamed, the automation breaks silently and I'm the one who finds out three days later because the client finally noticed their numbers looked wrong.

I've mitigated this with Slack alerts on every failure and a weekly check-in email to each client, but I can't fully eliminate it. Every new client adds monitoring load. I capped myself at eight active clients for this reason, and I turn down work when I'm at capacity. The income ceiling is real and self-imposed, which is the opposite of passive income.

## If You Want to Start This Weekend

Pick one tool and learn it well. Make or n8n are the best starting points. Then
