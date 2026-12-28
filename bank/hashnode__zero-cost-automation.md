# Zero-cost automation

# How to Automate Everything Without Paying a Dime

I stopped paying for automation tools years ago. What started as a way to save a few dollars a month turned into a reliable system that handles form submissions, data syncing, and light web scraping without a single subscription fee. If you’re willing to trade a bit of convenience for freedom from monthly charges, here’s exactly how I built it.

## The Stack I Use (and Why It’s Still Free)

I keep things to three core tools, all of which offer a forever-free tier that won’t vanish if a pricing page changes next year:

1. **GitHub Actions** – 2,000 free minutes per month, enough for most light-triggered tasks. I use it to run a Python script every time a form entry is submitted via a simple webhook.
2. **n8n (self-hosted)** – I run the open-source version on a cheap VPS. The community edition is fully functional for workflow orchestration; you just host it yourself. If self-hosting isn’t your thing, the free cloud plan has enough nodes for personal projects.
3. **Google Sheets (with Apps Script)** – The free spreadsheet tier is surprisingly capable. I use Apps Script to push data from GitHub Actions into a sheet, trigger emails, or flag entries that need review.

Together, these handle everything from lead capture to daily report generation without costing a cent.

## A Concrete Workflow I Run Weekly

Here’s the exact sequence I set up, step by step, so you can replicate it:

1. **Form endpoint** – I use a lightweight PHP script (or formspree.io’s free tier) that POSTs data to a GitHub repository webhook.
2. **GitHub Actions trigger** – A workflow YAML file watches for that push. It runs a Python script that validates the data, appends a row to a Google Sheet via the Sheets API, and posts a summary to a Slack channel I’ve whitelisted.
3. **n8n backup** – If the GitHub run fails, n8n catches the error, logs it to a separate sheet, and sends me a Telegram message. This dual-path cost nothing extra to configure.

The whole chain takes under five minutes to set up the first time, and the only ongoing cost is the VPS hosting n8n, which I pay $4/month for—a price I consider separate from “automation cost” since it’s server hosting, not software-as-a-service.

## The One Honest Trade-Off

The setup isn’t magic. The free tiers come with limits: GitHub Actions caps at 2,000 minutes monthly, n8n’s cloud plan restricts the number of active workflows, and Google Apps Script has execution time quotas. If you need to run 10,000 tasks a month, the free tier will hit a wall. I accept that limitation upfront: zero cost means you’ll spend more time troubleshooting quotas and adjusting thresholds than you would clicking “next” in a paid wizard.

## Getting Started Without Writing a Single Line of Code (If You Want)

If Python scripts and YAML files feel too heavy, start smaller. Create a Google Form, open the linked Sheet, go to Extensions → Apps Script, and paste a trigger that emails you whenever a new response arrives. That’s automation too—free, instant, and entirely within the Google ecosystem. From there, you can graduate to the GitHub → Sheets pipeline when you’re ready.

The beauty of zero-cost automation is that it rewards curiosity over budget. Pick one task you do repeatedly, find the lightest free tool that can touch it, and build from there. The system grows only as fast as you need it to, and the only thing you’re really paying with is your time—upfront.
