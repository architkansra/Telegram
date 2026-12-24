# Automation side hustles

# How I Turned Small Automation Scripts Into a Steady Side Hustle

My first paid automation was a 40-line Python script that renamed and sorted 200 PDF invoices a client had dumped into one folder. It took me an evening. They paid $120 and have since referred three other clients. That script still runs on a cron job every night.

I want to be clear about what actually worked, because most automation side-hustle advice skips the boring parts.

## What I Actually Sell

I don't sell "AI automation" or "digital transformation." I sell three specific things:

1. **File and data plumbing** — moving CSVs, PDFs, and exports between tools that don't talk to each other.
2. **Notification glue** — sending a Slack message or email when something happens in a spreadsheet, CRM, or form.
3. **Scheduled reporting** — pulling numbers from two or three sources into one weekly summary email.

Each of these is unglamorous, repeatable, and easy to scope. A typical build takes 2–6 hours. I charge between $150 and $450 per automation, depending on how many edge cases the client hands me.

## The Stack I Settled On

I tried to standardize so I'm not learning a new tool on every job.

- **n8n** (self-hosted on a $6/month VPS) for workflows that need branching, retries, and error handling.
- **Make** for clients who want to see and tweak the flow themselves in a visual builder.
- **Zapier** only when the client already pays for it and insists.
- **Python + cron** for anything involving file manipulation, PDFs, or more than ~50 rows of data transformation.
- **Google Sheets** as the "database" for small clients who already live there.

I stopped offering custom web apps. A $300 budget does not buy a maintainable web app, and I got tired of supporting half-finished ones.

## A Real Example With Numbers

A bookkeeper sent me a CSV export from her accounting tool every Monday and manually copied 40 rows into a reporting template. I built an n8n workflow that reads the CSV from her email attachment, validates the row count, reformats the columns, and writes the rows into her Google Sheet template. Build time: 3 hours. Price: $280. She now pays $40/month for me to host and monitor it.

The monitoring is the part most people skip. I set up a simple health check: if the workflow fails or the row count is zero, I get a message. That single check has saved me from three angry phone calls.

## How I Find Clients

I don't cold pitch. I do three things:

- **Ask existing clients for one specific referral.** Not "do you know anyone?" but "do you know another bookkeeper or office manager drowning in spreadsheets?"
- **Post one concrete before/after per month** in local business Facebook groups and on LinkedIn. Not a case study with buzzwords — a screenshot of a messy folder and the tidy result, with a one-line caption.
- **Say yes to the ugly small jobs.** A $90 fix for a friend-of-a-friend is how I got my largest retainer client.

My conversion rate on referrals is far higher than on any public post. The posts exist mostly to give referrals something to point at.

## Pricing and Scope

I use a simple rule: estimate hours, multiply by my rate, then add 40% for edge cases. Clients always have edge cases. A "simple" CSV import becomes a CSV with merged cells, BOM characters, and a column that sometimes has a header and sometimes doesn't.

I scope in writing, always. Three lines:

- **What it does** (specific inputs and outputs)
- **What it does not do** (no UI, no historical backfill, no new features without a new quote)
- **What breaks the agreement** (source format changes, new columns, moved folders)

That last line has saved me more than any contract template.

## The Honest Limitation

Here's the trade-off nobody mentions: **maintenance eats the margin.** A $280 build with a $40/month retainer sounds great until you realize you're spending 45 minutes a month on a client's broken Zap because they renamed a column. At my rates, that's fine for five clients and painful at fifteen.

I now cap active retainers at eight and charge a flat $75/month minimum that includes up to one hour of changes. Beyond that, it's hourly. I also require clients to notify me before changing source formats — which they usually forget, so I build format-change detection into the workflow itself.

## If You Want to Start This Weekend

Pick one person you know who does repetitive computer work. Watch them do it for 20 minutes. Write down every click. Then automate the single most annoying step — not the whole process, just one step — and offer it for free in exchange for a testimonial and a referral.

Don't build a portfolio site. Don't pick a niche. Don't learn five tools. One person, one step, one testimonial. That's how every retainer I have started.
