# Zero-cost automation

# Zero-Cost Automation: The $0 Pipeline I Actually Run

I run a content pipeline that takes a single long-form draft, turns it into a newsletter issue, three social posts, and a task in my project tracker — without paying for a single SaaS subscription. Total monthly cost: $0. Total monthly time spent maintaining it: about 40 minutes. This is the honest breakdown of how it works, what it costs in hidden labor, and where it breaks.

## What "Zero-Cost" Actually Means

Zero-cost does not mean free in the accounting sense. It means every dollar line item is $0 while something else absorbs the cost — usually my time, sometimes my data, occasionally my patience. The tools I use are free tiers of commercial products, open-source software I self-host, or platforms that monetize something other than me (ads, data, ecosystem lock-in). Before adopting anything, I check three numbers: the free-tier ceiling, the overage price, and the export path. If any of those three is missing, I skip the tool.

## The Stack

Here are the specific pieces and their actual limits as I use them:

- **GitHub** (free personal account) — stores scripts, configs, and a small SQLite database as a repo. Private repos are free. I commit automation state as JSON so I can roll back any run.
- **GitHub Actions** — 2,000 minutes/month on free tier. My pipeline uses roughly 340 minutes/month. Each run is a 90-second Python job triggered by a webhook.
- **n8n (self-hosted)** — running on a free-tier Oracle Cloud VM (Always Free: 1 OCPU, 1 GB RAM, 50 GB block storage). Handles routing, webhooks, and retries. n8n's free self-hosted version is full-featured.
- **Make.com** — 1,000 operations/month free. I use it only for the one integration n8n handles poorly: posting to a specific social API. I stay under 400 ops/month by batching.
- **Google Sheets** — my human-readable dashboard and approval queue. Free. The pipeline writes rows; I approve by changing a cell value from "draft" to "approved."
- **Telegram Bot API** — free, unlimited for personal use. My notification layer. Every pipeline event sends me a message with a approve/reject inline button.
- **Cloudflare Workers** — 100,000 requests/day free. Hosts a tiny webhook receiver that validates signatures and forwards to n8n.
- **SMTP via my domain host** — included with hosting I already pay for unrelated to automation. Sending cost is effectively zero marginal.

## The Pipeline, Step by Step

1. I write a draft in a markdown file and push it to a GitHub repo.
2. A GitHub Actions workflow triggers on push. It runs a Python script that parses frontmatter, extracts the title, summary, tags, and body.
3. The script calls my Cloudflare Worker webhook with a signed payload.
4. The Worker validates the HMAC signature (key stored as a secret, never in code) and forwards to n8n.
5. n8n writes a row to Google Sheets with status "draft" and sends me a Telegram message.
6. I review in Sheets. If I set status to "approved," a scheduled n8n poll (every 15 minutes) picks it up.
7. n8n splits the body: newsletter version (full), social version one (hook + link), social version two (quote card text), social version three (thread starter).
8. Make.com posts version one to the social platform; n8n emails the newsletter version to my list via SMTP; the task tracker receives a row via its free API.
9. n8n updates the Sheets row to "published" and logs the timestamp and message IDs.
10. If any step fails, n8n retries three times with exponential backoff, then sends me a Telegram alert with the error payload and the run ID.

## The Honest Trade-Off

Here is the limitation I keep coming back to: **free tiers are not contracts, they are goodwill.** Twice in the last year a provider changed its free-tier ceiling with 30 days' notice. Both times I had to restructure a workflow. The second time, a free tier disappeared entirely and I rebuilt that branch on self-hosted n8n in a weekend. That weekend cost me more than a year of the cheapest paid alternative would have.

The other hidden cost is observability. Paid tools give you dashboards, logs, and replay. My stack gives me GitHub Actions logs (good for 90 days), n8n execution history (stored locally, I prune weekly), and Telegram messages I scroll through. Debugging a failed run at 11pm means SSH-ing into a VM, reading container logs, and correlating timestamps across three systems. I accept this because my volume is low. If I were processing hundreds of items per day, I would pay for a managed platform immediately — the debugging tax would exceed the subscription cost.

## What I Would Not Automate for Free

Two categories stay manual. First, anything involving money movement or customer data — the liability is not worth the savings. Second, anything where a silent failure costs more than a paid tool's monthly fee. My newsletter send has a fallback: if SMTP fails twice, n8n drafts the email and sends me the body so I can send it manually. The social posts do not get this fallback because a missed post is cheap; a missed newsletter to a paying list is not.

## If You Are Starting Today

Start smaller than you think. Pick one repetitive task that happens at least weekly, has a clear input and output, and where a 24-hour delay is acceptable. Build it with GitHub Actions and a spreadsheet before touching n8n or Make. Measure your time spent maintaining it for a month. If maintenance exceeds the time the task itself took manually, the automation is costing you money disguised as savings — abandon it or simplify it. The goal is not zero cost
