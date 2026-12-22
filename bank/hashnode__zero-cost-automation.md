# Zero-cost automation

# Zero-Cost Automation: How I Reclaimed 12 Hours a Week Without Spending a Dollar

I run a small consulting practice and a newsletter, and for about two years I told myself I didn't have time to automate anything. The irony was that I was spending roughly twelve hours a week on tasks that were identical every single week: copying new subscriber emails into a CRM, renaming downloaded invoices, posting the same three links to three platforms, and chasing overdue invoices with the same polite template. When I finally audited it, the work was boring enough to be trivial and frequent enough to be expensive.

I assumed automation meant paying for Zapier, Make, or a custom developer. It didn't. Everything I built cost exactly zero dollars, and the stack has held for over a year without breaking. Here is what I actually did, in the order I did it, including the one piece that still annoys me.

## Step one: the audit that made the whole thing possible

Before touching any tool, I wrote down every recurring task for one week on a single sticky note. Not a fancy spreadsheet. A sticky note. If a task took under two minutes and happened less than twice a week, I left it alone. If it took longer or repeated more often, it went on the list. That filter eliminated about forty percent of my "automation ideas," which were really just procrastination dressed up as productivity.

The survivors were: subscriber sync, invoice filing, social posting, and invoice follow-ups. Four processes. That's it. Naming the exact four saved me from the classic mistake of building a giant Rube Goldberg machine.

## Step two: Google Apps Script for the boring document work

For subscriber sync and invoice renaming, I used Google Apps Script. It is free, runs inside your Google account, and needs no hosting. I wrote a script that runs every morning at 6 a.m.: it reads new rows in a Google Sheet where my form dumps submissions, checks whether each email already exists in my CRM sheet, and appends the missing ones. A second script watches a Drive folder for new PDFs, reads the filename, and moves each file into a year-month subfolder with a standardized name like `2024-09-acme-invoice-0142.pdf`.

Total code: about ninety lines, written over a weekend with help from the Apps Script documentation and a lot of trial and error. The learning curve is real if you have never touched JavaScript, but the functions you need are basic: `SpreadsheetApp`, `DriveApp`, `MailApp`. Nothing exotic.

## Step three: n8n self-hosted on a free tier

For anything involving an external service, I run n8n on a free cloud instance. The free tier gives me enough executions for my volume, which is roughly two hundred workflow runs a week. My social posting workflow takes a new post from a Google Sheet, formats three slightly different captions, and pushes them to LinkedIn, X, and a newsletter draft via their APIs. My invoice follow-up workflow reads a "due date" column, and on day three, seven, and fourteen past due, sends an email from a template with the invoice attached.

Self-hosting is the trick here. The cloud version's paid tiers get expensive fast. Running it myself on a small free VPS keeps the cost at zero, though it means I am responsible for updates and backups.

## Step four: GitHub Actions for the things that must run on a schedule

For two jobs that need to run even when my laptop is closed, I use GitHub Actions with a cron trigger. One job pings a health-check URL for a client site every fifteen minutes and emails me if it fails. The other pulls a CSV from a vendor portal once a week and commits it to a private repo. Both run on free public-repo minutes, which for a solo operator is more than enough.

## Step five: a single source of truth in a Sheet

Every workflow reads from or writes to one Google Sheet. That sheet is my dashboard. If something breaks, I open it and can see the last run time, the last row processed, and the last error. Without that single source of truth, debugging four separate automations would be a nightmare. With it, I can usually find a problem in under five minutes.

## The honest limitation

Here is the trade-off nobody mentions: free automation is cheap in dollars and expensive in attention. When a free tier changes its limits, when a service updates its API, or when a script silently stops because of a permissions expiry, I am the support team. I have spent entire Saturday mornings fixing a workflow that broke because a vendor renamed a JSON field. Paid tools buy you someone else's on-call rotation. Free tools buy you ownership, and ownership means maintenance. If you are not willing to spend a few hours a month babysitting your automations, budget for a paid tool instead. For me, the twelve hours I got back each week still outweigh the occasional Saturday morning, but that math depends on how much you value your weekends.

## What I would do differently

I would start with one workflow, not four. My first n8n workflow took me three weeks to get right because I was building it while also learning the tool. If I had shipped the subscriber sync alone, validated it for a month, then added the next piece, I would have saved myself a lot of rework. Automation compounds, but only if the foundation is solid. Start small, prove it, then expand. That is the whole playbook, and it costs nothing but time.
