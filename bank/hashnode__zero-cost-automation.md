# Zero-cost automation

# Zero-Cost Automation: The Stack I Run on a $0 Budget

I started automating my side projects with no money to spend on tools. Two years in, I still spend $0/month on automation, and the things I've built with free tiers handle more work than I ever managed by hand. This is the exact stack, the limits I hit, and the one trade-off I'd warn anyone about.

## The constraint that shaped everything

When you have zero budget, you stop asking "which tool is best" and start asking "which tool's free tier is generous enough to carry this workload." Every choice below came from that question. I also made one rule early: never build a workflow that breaks if a free tier shrinks. That means no single point of failure, and no data that lives only inside a vendor's dashboard.

## The stack

**GitHub Actions** is the backbone. I run scheduled jobs there using cron triggers in workflow files. Public repositories get unlimited minutes; private repos get 2,000 minutes per month on the free tier. For my use that's plenty — a typical job runs 30–90 seconds and fires a few times a day. I keep repos public when the code isn't sensitive, which removes the minute anxiety entirely.

**Google Apps Script** handles anything that touches Google Sheets, Gmail, or Drive. It's free, runs inside Google's infrastructure, and the quotas are generous for personal-scale work: 6 minutes per execution, 20,000 URL fetch calls per day, and triggers that run on a schedule. I use it to move rows between sheets, send batched emails, and pull data from APIs into a spreadsheet that acts as my cheap database.

**n8n (self-hosted)** is where I build visual workflows. The hosted version costs money, but self-hosting on a free Oracle Cloud Always Free instance or a Raspberry Pi costs nothing. I run it in Docker with a Postgres backend. The trade-off: I'm responsible for updates and uptime. I accept that.

**Zapier free tier** is my glue for things I can't be bothered to code. Five Zaps, 100 tasks per month. I reserve it for one-off integrations between SaaS tools where writing code would take longer than the task is worth.

**Telegram bots** are my notification layer. Creating a bot is free, the API is free, and messages arrive instantly on my phone. Every automation that needs human attention sends a Telegram message rather than an email I'd ignore.

## A concrete workflow: daily content digest

Here's one pipeline running today, start to finish:

1. A GitHub Actions cron job fires at 06:00 UTC daily. It runs a Python script that fetches RSS feeds from twelve sources using `feedparser`, deduplicates by URL, and scores each item by keyword match against a list I maintain in a plain text file.
2. The script writes the top ten items to a JSON file and commits it back to the repo. GitHub Pages serves that file as a public endpoint.
3. A Google Apps Script trigger runs thirty minutes later, reads the JSON endpoint, and appends new rows to a Google Sheet tab called "Inbox."
4. n8n watches that sheet via a Google Sheets trigger node. When new rows appear, it passes each through an OpenAI node — but only the free-tier-compatible approach: I use a local Ollama instance running on the same server as n8n for summarization, not a paid API. The summary gets written back to the sheet.
5. A second n8n node formats the digest and sends it via my Telegram bot.

Total monthly cost: $0. Total time saved: roughly 45 minutes a day of manual reading and triage.

## The step-by-step I'd give a beginner

1. Pick one repetitive task you do weekly. Not five. One.
2. Write it as a shell script or Python script first. Get it working locally before touching any cloud tool.
3. Move it to GitHub Actions with a cron trigger. Start with `on: schedule: cron: '0 6 * * *'`. Test by triggering manually with `workflow_dispatch`.
4. Add notifications last. A Telegram bot takes ten minutes to create and removes the need to check dashboards.
5. Keep secrets in GitHub Secrets or environment variables. Never commit API keys. I learned this the hard way once; a leaked key cost me an afternoon of cleanup.
6. Add retries. Free tiers fail more often than paid ones. A simple `retry: 3` in the workflow or a try/except with sleep in Python covers most transient errors.

## The honest limitation

Here's the trade-off: free tiers are unreliable by design, and you are the ops team. GitHub Actions queues can delay jobs during peak hours. Google Apps Script has execution time limits that bite when a sheet grows past a few thousand rows. Self-hosted n8n needs manual updates, and if the server reboots, workflows stop until you notice. I've lost data twice because a free-tier service silently changed its API. Paid tools buy you someone else's on-call rotation. If a missed run would cost you real money or a client relationship, that's the point where $20/month for a managed tool stops being optional. For personal projects and low-stakes side work, the free stack is genuinely excellent. For anything with a SLA, it isn't.

## Closing thought

The real skill isn't knowing which free tool to use. It's keeping each piece small and replaceable, so when one free tier disappears, you swap it in an afternoon instead of rebuilding everything. That modularity is what lets me sleep fine on $
