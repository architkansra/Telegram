# Zero-cost automation

# How I Automated 80% of My Repetitive Work for $0

I used to spend roughly three hours every week on tasks that required zero brainpower. Copying data between spreadsheets. Sending the same follow-up emails. Renaming and filing invoices. None of it was hard. All of it was stealing time I could have spent on actual work.

So I decided to automate it. The constraint I gave myself: spend nothing. Not one dollar on subscriptions, not one dollar on tools. Here's what actually worked, what didn't, and the one trade-off I still live with.

## The stack I ended up with

Everything I use is free at the tier I need:

- **Google Sheets** with Apps Script for data transformation and triggers
- **Make (formerly Integromat)** free tier — 1,000 operations per month
- **n8n** self-hosted on a free Oracle Cloud always-free VM
- **Gmail filters + canned responses** for email triage
- **Zapier free tier** — 100 tasks per month, used only as a backup

That's the whole thing. No premium plans. No trials I'll forget to cancel.

## Automation 1: Invoice filing (saves ~45 minutes/week)

When a client emails me an invoice, I want it in a Google Drive folder named by month, logged in a tracking sheet, and a row added to my accounting spreadsheet.

I built this in Make with three modules:

1. Gmail trigger — watches for emails with attachments and the word "invoice" in the subject
2. Google Drive — creates a subfolder if it doesn't exist (using the current month as the folder name)
3. Google Sheets — appends a row with sender, amount (parsed from the email body via a simple regex), and date

The regex part is where I lost an afternoon. Invoices arrive in different formats. Some say "Total: $450", some say "Amount due $450.00", some put the number on its own line. I wrote a regex that tries three patterns in sequence and falls back to leaving the field blank if none match. About 15% of invoices still need manual entry, but 85% handle themselves.

Cost: 1 Make operation per invoice. With ~20 invoices a month, I use 20 of my 1,000 free operations.

## Automation 2: Weekly status reports (saves ~1 hour/week)

I need to send a status update to clients every Monday. The data lives in a project tracker in Google Sheets.

I wrote an Apps Script that runs every Monday at 7 AM. It reads the tracker, pulls tasks completed in the last 7 days, tasks in progress, and blockers, then formats them into an email body and sends it via Gmail's MailApp. The script is 60 lines of JavaScript. I spent two hours writing it and one hour testing edge cases (empty task lists, missing owners, tasks with no due date).

The honest limitation: the email reads like a robot wrote it. Because a robot did. I add a two-line personal note at the top before it sends, which takes 30 seconds. Without that, clients would feel the automation. With it, they feel the care.

## Automation 3: Lead capture and first response (saves ~30 minutes/week, plus faster response time)

When someone fills out my contact form, I want them in my CRM sheet, a Slack message to myself, and an automated first reply within two minutes.

n8n handles this on my free Oracle VM. The workflow:

1. Webhook receives form submission (Netlify Forms sends a POST)
2. n8n parses name, email, project type
3. Appends to Google Sheets CRM
4. Sends me a Slack message via webhook
5. Sends a canned first reply via Gmail

The first reply is templated but personalized with their name and project type. It says I'll respond within 24 hours with specific next steps. This isn't a sales pitch — it's a holding pattern that keeps leads warm while I actually read their message.

The 2-minute response time mattered more than I expected. I tracked it: leads who got an automated reply within 2 minutes converted to calls at 34%. Leads from before automation, who waited hours for my manual reply, converted at 19%. Same leads, same service, different speed.

## Automation 4: File renaming and organization (saves ~20 minutes/week)

Downloads folder chaos. I use a small Python script that watches my Downloads folder with the `watchdog` library. When a file lands, it checks the filename for patterns:

- Files matching `*invoice*` or `*.pdf` from known clients → moved to `Invoices/YYYY-MM`
- Files matching `*screenshot*` → moved to `Screenshots`
- Everything else → left alone

The script runs as a background service on my laptop. It's 40 lines. It doesn't run when my laptop is off, which is fine — it catches up on next boot by scanning the folder once.

## What didn't work

**Zapier for anything complex.** The free tier is 100 tasks. A multi-step Zap burns 3-4 tasks per run. I blew through my monthly allowance in two weeks. Zapier is great for simple one-to-one triggers. For anything with branching logic, I moved to Make or n8n.

**Trying to automate client communication too much.** I built an automated follow-up sequence for proposals that went out 3 days after sending. It felt efficient. Two clients told me it felt "automated and impersonal." I killed it. Some things need a human. Automation is for process, not relationship.

**OCR for receipt parsing.** I tried extracting data from receipt images. Accuracy was around 60% on messy photos. The manual correction time exceeded the time saved. I abandoned it. Scanning receipts with my phone camera and letting Google Drive's built-in OCR handle search works well enough.

## The trade-off I still live with

Zero-cost automation means I maintain everything myself. When Make changes their API, or Google updates Apps Script, or n8n releases a breaking change, I fix it. I've spent roughly 4 hours in the last six months on maintenance. That's still way less than the hours I save weekly, but it's not zero.

The alternative is paying $50-100/month for Zapier or similar services that handle maintenance for you. That's a legitimate choice. I chose to keep the money and spend the time. Your calculus may differ.

## Where to start if you're at zero

Pick the one task you do most often that requires the least judgment. Automate just that. Don't try to automate everything at once. My first automation took three evenings to get right. Each subsequent one took less time because the patterns repeat.

The goal isn't to remove yourself from your work entirely. It's to remove yourself from the parts that don't need you.
