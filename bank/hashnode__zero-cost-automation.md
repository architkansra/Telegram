# Zero-cost automation

# The $0 Automation Stack That Replaced Six Hours of Recurring Work

I run a small content operation with no budget for tools. Every dollar goes to writing, so automation had to cost nothing or it wasn't happening. Over a few weekends I built a stack that now handles the boring middle of my workflow — the parts between "idea exists" and "published post" — and it runs on free tiers and self-hosted open source. Here is exactly what I used, what it does, and where it breaks.

## The constraint that shaped everything

No budget means no Zapier Pro, no Make, no paid API keys at scale. It also means no managed hosting bills. The honest truth: free tiers are generous but they come with ceilings, and those ceilings become the design constraint. I stopped trying to automate everything and instead picked the three tasks that ate the most time:

1. Turning a finished draft into a scheduled social post.
2. Logging every published URL into a single spreadsheet with metadata.
3. Pinging me when a client link goes down.

Those three alone were roughly six hours a week of copy-paste. Automating them was the whole goal.

## The stack

- **n8n (self-hosted)** — the orchestrator. Open source, runs in Docker. Free forever because I host it myself.
- **Oracle Cloud Always Free tier** — one ARM instance with 4 OCPUs and 24 GB RAM at no cost. That is where n8n lives. I have never hit the ceiling.
- **Google Sheets API** — free, used as the database and audit log.
- **Telegram Bot API** — free, used as the notification channel.
- **GitHub Actions** — free for public repos and generous for private ones. Used for the uptime checks.
- **Python 3 with requests and BeautifulSoup** — does the actual scraping and link checking.

Total monthly cost: zero. Total setup time: about fourteen hours across two weekends, most of it fighting Docker networking on the ARM box.

## Workflow one: draft to scheduled post

When a draft is marked ready in my Notion database, an n8n webhook fires. The workflow does four things:

1. Pulls the title, excerpt, and canonical URL from Notion via the Notion API.
2. Generates a short social copy variant using a templated prompt sent to a free LLM endpoint (I use a self-hosted Ollama model on the same Oracle instance).
3. Schedules the post through a free-tier social scheduler's API.
4. Writes a row to Google Sheets with status "scheduled" and a timestamp.

The Ollama part is the fragile one. On a 4-core ARM box, a 7B model generates a social copy variant in about twelve seconds. That is acceptable for a single post and painful for bulk. I keep it to one variant per post and accept that quality ceiling.

## Workflow two: the audit log

Every time something publishes — blog, newsletter, social — n8n appends a row to a Google Sheet. Columns: title, URL, channel, publish date, word count, tags. This took one afternoon to build and is the single highest-value piece of the stack. Before this, I kept URLs in a notes app and lost track of roughly one in five.

The Sheets API free quota is 60 requests per minute per user. My volume is well under that. If I ever scale past it, the fix is batching writes every fifteen minutes instead of per event.

## Workflow three: link monitoring

A GitHub Actions cron runs every six hours. It reads the URL column from the Google Sheet via the Sheets API, checks each URL with a HEAD request, and opens a GitHub issue if any return non-200. A second n8n workflow watches that repo's issues and forwards new ones to Telegram.

Six-hour cadence is a deliberate trade-off. Daily would be nicer, but GitHub Actions minutes on private repos are limited, and the free tier is roughly 2,000 minutes per month. Six-hourly checks on about 120 URLs cost me around 180 minutes a month. Daily would push past 700.

## The honest limitation

The whole stack depends on free tiers not changing their terms. Oracle has not touched Always Free yet, but there is no contract. Google has tightened Sheets quotas before. GitHub has adjusted Actions minutes. n8n's free self-hosted edition is stable, but the hosted version's pricing has shifted. If any of these change, a piece of the stack breaks and I either rebuild or pay.

The second limitation is maintenance. Self-hosted means I am the on-call engineer. In the last three months, n8n failed to start after a Docker update, the Oracle instance ran out of disk space from unrotated logs, and a Telegram token expired silently for four days. Each took under an hour to fix, but they did not
