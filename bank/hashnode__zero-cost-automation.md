# Zero-cost automation

# Zero-Cost Automation That Works Without a Subscription

I first stumbled into zero-cost automation while trying to stop wasting an hour every Friday night manually posting links from a spreadsheet to a Discord channel. What started as a frustration turned into a reliable workflow that still runs without costing a dime, and I’ve been using variations of it for years.

If you’re reading this hoping to avoid monthly SaaS fees while still getting real automation, you’re in the right place. Here’s exactly how I build zero-cost automations that hold up, the tools I lean on, and the one trade-off I’ve learned to accept.

### The Core Mindset
Zero-cost automation isn’t about finding the newest free AI tool. It’s about chaining together things that already exist—spreadsheets, web hooks, simple scripts, or built-in OS features—and making them talk to each other. The goal is to eliminate a repetitive manual step, not to build a startup-grade pipeline from scratch.

### Tools I Use (and Why They’ve Stayed Free)
I keep a small, stable toolkit. None of them require a credit card to start, and all of them have been around long enough that their free tiers aren’t likely to disappear tomorrow:

- **Google Sheets + Apps Script**: I use this for everything from data transformation to sending email summaries. The script editor is built in, and you can write JavaScript (or a simplified version of it) to respond to form submissions, time-driven triggers, or edits. Scripts run on Google’s infrastructure, so there’s no server cost.
- **Zapier’s free tier (or n8n self-hosted if you’re comfortable with Docker)**: For visual workflows, I’ll start here. The free plan allows up to 100 tasks per month, which is enough for low-volume personal automations. If I need more flexibility, I self-host n8n on a cheap VPS or even a home server. Both approaches are free if you already have a place to run them.
- **IFTTT**: Good for simple “if this, then that” triggers across apps like Telegram, Twitter, or smart home devices. It’s not suitable for complex logic, but for glue work it’s hard to beat.
- **Cron + Bash/ Python on a local machine**: When I need something that doesn’t depend on third-party APIs, I set up a simple cron job. A one-line `0 9 * * * /path/to/script.sh` in a crontab has automated my weekly report delivery for years without any uptime concerns.

### A Concrete Workflow: “Weekly Link Digest”
Here’s exactly how I automate a weekly digest of article links I save across different platforms:

1. **Save**: I use a simple Telegram bot command `/save <url>` that appends the URL and timestamp to a Google Sheet. The bot is free to host on Render or Railway’s free tier, and the sheet stays in my account.
2. **Transform**: An Apps Script trigger runs every Monday at 9 AM. It reads the sheet, filters out duplicates, formats the links into Markdown, and saves the result to a second sheet.
3. **Publish**: Another tiny script reads that second sheet and posts the Markdown to a Discord channel via a webhook. I’ve had this running on a Monday morning for over two years with zero downtime.

The whole chain takes about 20 minutes to set up, and once it’s running, I never think about it again. The “cost” was the initial time investment, not money.

### The One Honest Limitation
If there’s a trade-off I’ve come to accept, it’s this: **zero-cost automation always requires either your time or your technical attention.** Free tiers have limits—Zapier’s task cap, Google Script’s execution time, IFTTT’s trigger frequency
