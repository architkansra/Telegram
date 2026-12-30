# Zero-cost automation

# The Zero-Cost Automation Stack I Actually Run in Production

I spent two years paying for Zapier before I realized I was using it for things that free tools did better. That realization didn't come from a blog post. It came from a $400 monthly bill and a Monday morning where I couldn't figure out why a single broken Zap had silently dropped 200 leads over a weekend.

This is the stack I run now. It costs nothing in subscription fees, and it has been more reliable than the paid one.

## The Core Principle

Zero-cost automation is not about finding free clones of paid tools. It is about picking tools that are free at the tier you actually need, and accepting the constraints that come with that tier. Every tool below has a free ceiling. I design workflows to stay under it.

## The Stack

**n8n self-hosted on a $5 VPS.** This is the brain. n8n is open source, and self-hosting it means no per-execution billing. I run it on a small Hetzner or DigitalOcean droplet. The droplet costs money, technically, but it runs six other services too, so the marginal cost of automation is effectively zero. If you truly cannot spend $5, you can run n8n on a free Oracle Cloud instance, but I would not recommend it for anything critical. The instance goes to sleep at inconvenient times.

**GitHub Actions for scheduled jobs.** Anything that runs on a cron and does not need to talk to a webhook, I put in a GitHub Actions workflow. Free for public repos, and private repos get 2,000 minutes per month on the free tier. I use Python scripts for data pulls, report generation, and CSV processing. The YAML is simple:

```yaml
on:
  schedule:
    - cron: '0 6 * * 1-5'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: python daily_report.py
```

**Google Apps Script for Google Workspace tasks.** If the automation touches Sheets, Gmail, Drive, or Calendar, Apps Script is unbeatable and free. I have scripts that read a form submission, write to a Sheet, send a templated email, and archive attachments to Drive. All within a single Google account's quota. The daily email send limit is 100 on free consumer accounts, which has bitten me exactly once.

**Cloudflare Workers for webhooks.** When a third-party service sends me a webhook and I need to process it fast, I use a Cloudflare Worker. Free tier gives 100,000 requests per day. I write them in plain JavaScript. They cold-start in milliseconds and never go down. This replaced a whole category of Zapier "webhook catch" workflows.

**Telegram bots for alerts.** Instead of paying for Slack upgrades or email sending services, I built a small bot that posts to a private Telegram channel. Free, reliable, and I already have Telegram on my phone. The Bot API is simple enough that I wrote the integration in about 40 lines of Python.

## A Concrete Workflow: Weekly Client Report

Let me walk through one real automation so you can see how these pieces fit.

Every Friday at 6 AM, a GitHub Actions job runs. It pulls data from three sources: a Google Sheet (via the Sheets API with a service account), a Stripe account (via their API), and a custom internal endpoint. It runs calculations in pandas, generates a PDF using ReportLab, and uploads the PDF to a Google Drive folder using a service account.

Then n8n takes over. A webhook fires from GitHub Actions on completion. n8n downloads the PDF, composes an email with the report attached, sends it to the client via a Gmail node, and posts a summary to my internal Telegram channel. Total external cost: zero. Total time to build: about six hours, spread over two evenings.

## The Honest Trade-off

Here is the part the "free automation" tutorials skip. You are trading money for maintenance. Paid tools have support teams. Free tools have documentation and GitHub issues. When something breaks, you are the on-call engineer.

Concretely, this means:

- **You will debug YAML.** GitHub Actions errors are not friendly. Expect to spend 20 minutes on a missing indentation more than once.
- **You will manage secrets.** Every API key lives in GitHub Secrets, n8n credentials, or Cloudflare environment variables. Rotating them across three systems is tedious and error-prone.
- **You will hit rate limits.** Google Sheets API quotas, Telegram message limits, Cloudflare request caps. Free tiers are generous but not infinite. I once had a workflow quietly fail for three days because I exceeded the Apps Script daily trigger quota without noticing.
- **Self-hosted n8n needs a backup.** I back up the SQLite database nightly to a separate bucket. If I skip this and the server dies, I lose every workflow and credential. I have skipped it. I have paid for it.

## When To Just Pay

I am not anti-paid. There are cases where paying is correct. If an automation generates revenue directly and downtime costs you money, pay for the managed version. If you need compliance guarantees (SOC 2, GDPR data processing agreements), self-hosting can work but the paperwork is on you. If you are not comfortable reading logs and writing small scripts, the "free" stack will cost you more in time than a $30 monthly subscription ever would.

## Getting Started

If you want to try this, do not migrate everything at once. Pick one workflow. The best candidate is something repetitive, low-stakes, and currently done by hand. Automate it with one tool from this stack. Run it for a month. If it holds, add the next one.

Start with Google Apps Script if you live in Google Workspace. Start with GitHub Actions if you are comfortable with Python. Start with n8n if you need visual workflow building and want to own your data.

The goal is not zero cost. The goal is automation that you understand well enough to fix at 2 AM without calling anyone.
