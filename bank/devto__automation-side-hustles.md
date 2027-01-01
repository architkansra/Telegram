# Automation side hustles

# How I Run a $1,500-a-Month Automation Side Hustle

I started selling small automations after I built one for my own job and realized the same problem existed everywhere else. I do not have a computer science degree. I use no-code tools, a few paid APIs, and a handful of templates I reuse across clients.

## The offer I actually sell

Most small businesses have one process that eats five to ten hours a week: copying data from a form into a spreadsheet, enriching lead lists, or generating weekly reports from Shopify or Stripe. I find that process, build an automation that runs it without human intervention, and charge a flat build fee plus a small monthly maintenance fee.

My typical project looks like this:

- **Build fee:** $500 to $900
- **Maintenance:** $50 to $100 per month
- **Build time:** 6 to 12 hours using templates I already own

At that rate, two clients a month gets me to roughly $1,500 in side income before maintenance.

## A concrete example

One client ran a boutique wholesale business. Every Monday, someone downloaded orders from their e-commerce platform, matched them to a supplier spreadsheet, and emailed purchase orders. It took four hours weekly.

I built this stack:

1. **Trigger:** New order in the e-commerce platform (webhook)
2. **Logic:** Make.com scenario that matches SKUs to supplier data in Airtable
3. **Action:** Generate a PDF purchase order and email it to the supplier via Gmail
4. **Notification:** Slack message to the owner if an SKU is missing

Total build time: 9 hours. Fee: $750 upfront, $75/month for uptime monitoring and occasional mapping updates. The client saves four hours every week, and I have a recurring line item that requires about 30 minutes of attention per month unless something breaks.

## The stack I use

I keep the toolbox small so I am not learning new software for every client:

- **Make.com** for workflow orchestration (cheaper than Zapier at higher task volumes)
- **Airtable** as a lightweight database when clients need a UI to view records
- **Google Sheets** when the client already lives in spreadsheets and refuses to move
- **Apify** or **PhantomBuster** for light web scraping when there is no API
- **Stripe** for invoicing clients

I avoid custom Python scripts unless a client specifically needs them, because maintaining code I wrote at midnight six months ago is not a side hustle; it is a second job.

## How I find clients

I do not run ads. I look for public complaints in niche Facebook groups, Reddit threads, and industry forums where someone asks, “Is there a way to stop doing this manually every week?” I reply with a short Loom video showing a similar automation I built, not a sales pitch. Three of my four current clients came from that exact motion.

Pricing conversation is simple: I ask what the manual process costs them in labor hours per week, multiply by their hourly rate or their own salary, and show that my build fee pays for itself in two months.

## The honest limitation

Automation income is not passive. When a client changes a column name in their spreadsheet, updates their e-commerce theme, or revokes an API key, the workflow breaks. I am the on-call engineer. If I go offline for two weeks, revenue from new builds stops completely, and existing clients may start emailing about broken automations. The monthly maintenance fee covers only light upkeep, not feature changes or platform migrations.

## Getting started

If you want to try this, pick one repetitive task you or someone you know already does manually. Record a Loom of yourself doing
