# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Run for Free

I spent three months paying for Zapier, Make, and a handful of SaaS connectors before I admitted most of my automations were glue code wrapped in a subscription. When I cancelled everything and rebuilt with free tiers plus two open-source tools, my monthly bill dropped to zero and nothing broke. Here is the exact stack and the order I would build it again.

## Start with the free tier that already exists: GitHub Actions

Before you install anything, look at the free compute you already own. A GitHub account gives you 2,000 minutes of Actions runtime per month on Linux runners, and that is enough to run a surprising amount of automation if you batch work instead of triggering it constantly.

My rule: any task that runs on a schedule rather than in response to an event goes into a cron-triggered workflow. A workflow file in `.github/workflows/` with a `schedule` trigger and a Python script is the cheapest durable cron job on the internet. I use it for scraping RSS feeds, checking price pages, generating daily reports, and pinging health checks. Twenty lines of YAML plus a Python file, committed to a private repo, and GitHub hosts and runs it.

The trap is minutes. A workflow that runs every five minutes burns through 2,000 minutes in about two weeks. I moved anything frequent to event-based triggers instead of cron and kept scheduled jobs to once or twice a day.

## Glue logic: n8n self-hosted on a free VM

For multi-step flows with branching, webhooks, and retries, I run n8n on a free-tier Oracle Cloud instance. The Always Free tier gives you two Ampere A1 cores and 1 GB of RAM, which is enough for n8n plus a small Postgres database. I followed the official Docker Compose example, pointed a free Cloudflare tunnel at it, and had a webhook endpoint that never sleeps.

n8n is where I put the automations that need state: "if this row changes, do these three things, retry on failure, log to a table." The visual editor is faster than writing glue code for one-off flows, and because it is self-hosted there is no per-execution charge.

The honest cost is your time. You are now the sysadmin. Backups, updates, and the occasional 3 a.m. restart are yours. I snapshot the VM weekly to object storage and accept that I will lose a few hours a quarter to maintenance.

## The spreadsheet as a database

Airtable's free tier is generous but caps rows and API calls. Google Sheets is less glamorous and has no row limit worth caring about for my scale, so I use it as the system of record for small automations. Append-only logs, lookup tables, manual overrides from a phone. The Sheets API is free and the Python client takes ten minutes to set up.

I keep one sheet per automation domain: leads, content queue, expense log. Each has a "status" column that the automation reads and writes. No database migrations, no schema debates, and anyone on the team can edit a row to fix a bad state.

## Connectors and one-off scripts

For things that are too small for n8n and too weird for GitHub Actions, I write Python and run it on the Oracle VM under a systemd timer or a simple cron entry. httpx for requests, BeautifulSoup for parsing, sqlite3 for local state. Everything lives in a git repo and deploys with a `git pull` over SSH.

This is where most of the real work happens. The visual tools handle the obvious flows; the scripts handle the edge cases, the rate-limited APIs, and the parsing jobs that need actual logic.

## Free-tier limits I actually hit

Make gives 1,000 operations per month on the free plan. That sounds like a lot until you count every array item and every polling run as an operation. I burned through it in a week on one feed-processing scenario. If you use Make, design scenarios to batch and run less often.

Zapier's free tier is five single-step Zaps. Treat it as a demo, not infrastructure.

IFTTT is fine for simple device and notification glue and nothing else. Do not put business logic there.

## The honest trade-off

Zero-cost automation is not free. You trade dollars for hours. Every free tool in this stack demands setup, monitoring, and occasional firefighting. The first month felt like I had a second job. The economics only work if you value your time at less than the subscription cost or if you enjoy the tinkering.

My honest recommendation: start with GitHub Actions for scheduled jobs and a single Google Sheet as the datastore. Add n8n only when you have a flow with branching or retries that a script cannot cleanly express. Resist the urge to build a platform. The goal is automations that run quietly, not an infrastructure hobby.

If you want, tell me what your most expensive recurring automation is and I will sketch a zero-cost version of it in the comments.
