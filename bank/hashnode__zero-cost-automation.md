# Zero-cost automation

# Building Zero-Cost Automation: My Free-Tool Stack

I started automating because I was tired of copying form entries into spreadsheets and sending the same follow-up email by hand. I did not have a budget for software, so I learned to stitch together free tiers, open-source tools, and scripts I host myself. This is what I actually run, not a wishlist.

## The zero-cost stack I rely on

I use five tools that cost nothing to operate at my volume:

- **n8n** (self-hosted): A visual workflow builder I run on a single-board computer at home. It connects apps through API nodes without me writing glue code for every step.
- **GitHub Actions**: Scheduled jobs that run Python scripts or shell commands on a timer. The free tier covers more minutes per month than I use.
- **Google Apps Script**: A JavaScript environment tied to a Google account. It can read and write Sheets, send email, and trigger on form submissions at no charge.
- **Telegram Bot API**: Free to use for sending messages from scripts to a private chat. I use it as a poor man’s alert system.
- **cron + shell scripts**: On the same machine that hosts n8n, cron handles simple file moves and backups that do not need a visual builder.

## A concrete workflow I run weekly

Here is one automation that has run without manual intervention for months.

**Trigger:** A visitor submits an intake form.  
**Step 1:** The form posts to an n8n webhook.  
**Step 2:** n8n parses the JSON payload and appends a row to a Google Sheet using the Sheets API.  
**Step 3:** n8n sends a Telegram message to my private bot with the submitter’s name and email.  
**Step 4:** A separate GitHub Action runs every Sunday, pulls the Sheet as a CSV, and commits it to a private repository as a backup.

I handle roughly 400 form submissions per month through this flow. The infrastructure cost is zero. I estimate it saves about four hours of manual copying and emailing every month.

## How I keep it running without paying

Self-hosting n8n means I do not pay for cloud execution minutes. I run it in a container on hardware I already own, and I update the image when a new version is released. For authentication, I use OAuth2 tokens stored as environment variables rather than hardcoding passwords in workflow files.

When a third-party service changes its API, I only fix the affected node in n8n or the corresponding line in a Python script. I do not have to upgrade a subscription to regain access.

## The honest limitation

Free tiers and self-hosting come with a support trade-off: when the automation breaks, I am the on-call engineer. If the home router reboots and the container loses network access, no one receives the Telegram alert until I notice and restart it. I spend roughly one to two hours per month just keeping the pipes unclogged, which is time I would not spend if I paid for a managed platform with uptime guarantees.

## What I would automate next

If you are starting from zero, pick one repetitive task that takes at least fifteen minutes a week. Build the smallest possible version using a free tier or a script you already have permission to run. Once that runs unattended for a month, add the next task. Zero-cost automation is not about eliminating all manual work; it is about removing the tasks that feel like copying numbers from one screen to another while paying nothing for the privilege.
