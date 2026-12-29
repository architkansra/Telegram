# Zero-cost automation

# Zero-Cost Automation: My $0 Stack for Hands-Off Workflows

I built my first zero-cost automation because I was tired of manually copying form submissions into a spreadsheet every week. The script ran on an old laptop under my desk and cost nothing to operate. It still runs.

Here is the exact stack I use, the workflow I trust, and the trade-off I accept.

## The rule I follow

If a tool charges a monthly fee just to move data from point A to point B, I do not use it. Free tiers are acceptable for experiments, but they create a usage cliff: one day your automation stops because you crossed an invisible limit. Self-hosted open-source tools remove that cliff entirely.

## My actual stack

These are the tools I run, with the specific limits I work inside.

**Orchestration:** n8n, self-hosted via Docker. It is free and open source. I run it on hardware I already own. A single container handles workflow logic, error handling, and branching without a subscription.

**Scheduling:** GitHub Actions for cloud-triggered jobs, or cron on the local machine for anything running behind my firewall. GitHub Actions provides 2,000 free minutes per month for public repositories. That is enough for a job that runs every fifteen minutes and finishes in under thirty seconds.

**Scripting:** Python 3 using only the standard library plus `requests` for HTTP calls. No paid APIs. No proprietary SDKs.

**Storage:** SQLite. It is a single file on disk. No database server, no hosting cost, no connection limits.

**Notifications:** Telegram Bot API. Creating a bot is free. Sending messages to yourself is free. I use it for alerts instead of paying for SMS or push notification services.

**Webhooks:** Cloudflare Tunnel, free tier. It exposes a local service to the internet without opening ports on my router or paying for a static IP.

## A concrete workflow: price monitoring

I use this exact sequence to track price changes on a product page and alert me when it drops.

**Step 1:** Write a Python script that fetches a page with `requests`, parses the price with `BeautifulSoup`, reads the last known price from a SQLite database, and sends a Telegram message if the price changed.

**Step 2:** Save the script as `monitor.py` on a machine that stays powered on.

**Step 3:** Add a cron entry to run the script every thirty minutes:
```
*/30 * * * * /usr/bin/python3 /home/user/automation/monitor.py
```

**Step 4:** Test it manually once. Confirm the Telegram message arrives. Confirm the SQLite file updates.

**Step 5:** Leave it alone. Check the database file occasionally to verify it is still logging runs.

Total recurring cost: zero. Total maintenance: about ten minutes per month to confirm the script has not broken because the target website changed its HTML structure.

## Scaling without spending

When I need more than one machine, I add Docker containers to the same host rather than buying new services. n8n workflows can call local Python scripts, write to SQLite, and trigger Telegram alerts in one visual canvas. I keep logic in n8n when it benefits from a visual interface, and in Python when I need fine control over HTTP headers or parsing.

If a workflow needs to run from the cloud instead of my desk, I move the Python script to a GitHub Action. The action checks out the repository, installs Python, installs `requests`, runs the script, and uploads the updated SQLite file as an artifact. I do not pay for a virtual server. I use the free minutes already available.

## The honest limitation

Zero-cost automation runs on hardware and free tiers that I do not control. If my laptop loses power, my cron jobs stop. If GitHub changes
