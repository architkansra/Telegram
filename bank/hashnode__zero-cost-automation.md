# Zero-cost automation

# Zero-Cost Automation: What I Actually Run for Free

I spent three months paying for automation tools I barely used before I forced myself to build the same workflows with free tiers and scripts I already had access to. The result surprised me: roughly 80% of what I was paying for worked at zero cost, and the remaining 20% was either unnecessary or better handled by a single paid tool.

Here is what I run today for free, how I built it, and where the free approach breaks down.

## The Stack I Actually Use

I don't use one platform. I use four, each for what it does best:

- **Google Apps Script** for anything that lives inside Google Workspace: form responses, sheet updates, email parsing, calendar events. It runs on Google's servers, needs no hosting, and the quotas are generous for solo use.
- **Make (free tier)** for cross-app glue where I need branching logic and error handling. I keep my scenario count low and watch the monthly operation cap.
- **IFTTT (free tier)** for dead-simple single triggers: a new RSS item posts to a social account, a weather alert sends a push notification. I only use it when the logic is truly one step.
- **Cron + Python on a machine I already own** for anything that needs custom logic, file processing, or API calls that free tiers throttle. I run these on a laptop that stays on, or on a cheap always-on box I already had for other reasons.

I stopped using Zapier's free tier for anything beyond single-step zaps because the 100-task monthly cap disappears fast once an automation runs daily.

## Three Workflows I Run for Zero Cost

### 1. Invoice and Payment Reminder

**Tools:** Google Form + Google Sheet + Apps Script

A client fills out a simple form with name, email, amount, and due date. Apps Script triggers on form submit, writes a row to a sheet, and sends a confirmation email. A separate time-driven trigger checks the sheet every morning and emails a reminder three days before and one day after the due date.

**Time saved:** About 12 minutes per invoice, and I have roughly 15 invoices a month. That's three hours back, with zero missed reminders since I set it up.

**Key detail:** I store the email template in the script as a plain string with placeholders like `{name}` and `{amount}`. I don't use a templating library. Replacing strings with `String.replace()` is enough and keeps the script readable.

### 2. Content Distribution

**Tools:** RSS feed + Make free tier + three social accounts

When I publish a new post, the RSS feed triggers a Make scenario. It formats the title and link, posts to one account immediately, and schedules the other two with a delay. I added a filter step so only posts with a specific tag in the title get distributed. This prevents drafts and low-priority updates from going out.

**Key detail:** I cap the scenario at 10 operations per run. If a social API fails, Make retries twice and then stops. I get an email on failure, which is enough for me to fix it manually without paying for monitoring.

### 3. Weekly Metrics Summary

**Tools:** Python script + cron + Gmail SMTP

Every Sunday evening, a Python script pulls data from three sources I already use (an analytics API, a payment processor API, and a task tracker API), compiles a short summary, and emails it to me. The script is about 120 lines, uses `requests` and `smtplib`, and runs in under 10 seconds.

**Key detail:** I store API keys in a `.env` file and load them with `python-dotenv`. I don't commit that file. Cron runs the script with `python3 /path/to/script.py >> /path/to/log.txt 2>&1` so I can debug failures after the fact.

## The Honest Limitation

Free automation is not free in time. Every one of these workflows has broken at least once: a Google API changed a method name, a social platform revoked an app permission, a cron job silently failed because my laptop went to sleep. The total time I spend maintaining these automations is about two hours a month. That is far less than the three hours a month I spend on the invoices alone, so the math works. But if I valued my debugging time at a high rate, or if I needed these to run with 99.9% uptime for a client-facing product, I would pay for a managed platform with proper monitoring and support.

Free automation is also fragile around data privacy. Google Apps Script runs inside my account, which is fine for my own data, but I would not use it to process other people's sensitive information without reviewing the terms carefully. And self-hosted scripts on a personal
