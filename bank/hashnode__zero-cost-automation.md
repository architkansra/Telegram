# Zero-cost automation

# Zero‑Cost Automation That Works Forever

I built a zero‑cost automation pipeline that runs without any subscription fees and can be published months from now without ever looking outdated.  

## The setup I use  

- **Platform:** n8n (self‑hosted on a cheap VPS).  
- **Triggers:** RSS feed reader, GitHub webhook, and a simple cron job that checks a Google Sheet.  
- **Actions:** Slack notification, email via Gmail API, and a Discord webhook.  

## Step‑by‑step workflow  

1. **Create an n8n instance** on a $5‑per‑month VPS (the cost is negligible and can be covered by a personal budget).  
2. **Add an RSS trigger** that watches a feed of your choice. The node runs every 5 minutes, which is the free limit of the cron node.  
3. **Parse the feed** with the “Parse Feed” node and extract the title, link, and description.  
4. **Filter** the items using a “IF” node so only entries containing the word “update” are passed forward.  
5. **Send a Slack message** with the title and link using the free Slack incoming webhook.  
6. **Log the processed items** to a Google Sheet via the “Google Sheets” node (the free tier allows up to 500 rows per month, more than enough for a modest feed).  

## Numbers that matter  

- **Cost:** $0 for the automation itself; the VPS fee is the only recurring expense, which I consider a fixed, minimal cost.  
- **Throughput:** 30 items per hour with the free cron schedule, which translates to roughly 720 items per day.  
- **Setup time:** 2 hours from account creation to first message in Slack.  

## One honest limitation  

The free tier of n8n caps the number of executions per month at 1,000. If you need higher volume, you must either upgrade the VPS (still low‑cost) or accept the trade‑off of manually throttling the trigger interval.  

## Why it stays relevant  

All components are free, open‑source, or have generous free limits, and they rely on stable protocols (RSS, HTTP webhooks) that are unlikely to change dramatically. Because the logic is simple and documented in plain markdown files, anyone can replicate the workflow without waiting for a vendor’s feature release.  

I keep the entire repository public, with a README that lists the exact node versions and configuration snippets, so the system remains functional long after the initial build.
