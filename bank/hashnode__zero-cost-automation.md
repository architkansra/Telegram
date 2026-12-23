# Zero-cost automation

# How I Automated My Entire Solo Workflow for $0/Month

I run a one-person content and product business. A year ago I was paying $147/month across Zapier, Buffer, ConvertKit, and a scheduling tool. Now I pay $0. The automation still covers: lead capture, email sequences, social cross-posting, invoice reminders, and weekly reporting. Here is the exact stack and what each piece costs me.

## The free tiers I actually use

**n8n (self-hosted).** I run it on a $5/month VPS — wait, that's not zero. So instead I run n8n locally on my laptop via Docker and trigger it with GitHub Actions cron jobs. The GitHub Actions free tier gives 2,000 minutes/month on private repos. My automations consume about 180 minutes/month. Net cost: $0. The trade-off: if my laptop is off, scheduled jobs don't run until GitHub Actions picks them up. That's fine for my use case.

**Make (Integromat) free tier.** 1,000 operations/month. I use it only for the one workflow that needs a managed OAuth connection I couldn't be bothered to maintain myself: new Gumroad sale → add row to Airtable → send Telegram message. That's ~40 operations/month. Well within limits.

**ConvertKit free tier.** Up to 10,000 subscribers. I'm at 3,400. The free tier includes landing pages, forms, and broadcasts. What it does NOT include: visual automations and sequences. I work around this with n8n webhooks — ConvertKit fires a webhook on new subscriber, n8n waits 24 hours, then calls the ConvertKit API to send the next email via their broadcast endpoint. Hacky but functional.

**Buffer free tier.** 3 channels, 10 scheduled posts per channel. I only post to 2 channels (X and LinkedIn) and batch-schedule exactly 10 posts per channel every Monday. That's 20 posts/week covered. Anything beyond that goes out manually.

**Plausible Analytics** — not free. I use **Umami** self-hosted on Vercel free tier instead. Setup took 20 minutes. I get pageviews, referrers, and device breakdown. No cookie banner needed.

**GitHub Actions for cron.** This is the backbone. I have 6 workflows:
- Monday 6am: fetch RSS feeds, dedupe, post to Buffer via API
- Daily 8am: check Stripe for new payments, log to Google Sheet
- Daily 9am: send invoice reminders (3 days overdue, 7 days overdue)
- Wednesday 10am: compile analytics into a markdown report, commit to a private repo
- Friday 5pm: backup Airtable base to JSON, commit
- Sunday 11pm: clean up expired cache in a Cloudflare KV namespace

Total runtime last month: 142 minutes. Zero cost.

## The one integration that almost killed the whole thing

OAuth token refresh. Every service expires tokens. n8n handles this for most connectors, but for the ones it doesn't (my custom Stripe webhook verification, my Gumroad polling script), I wrote a 40-line Python script that runs on GitHub Actions, refreshes tokens, and stores them in GitHub Secrets via the Actions API. It broke twice in the first month because I didn't handle the case where the refresh token itself had expired. Now it alerts me via Telegram when refresh fails, and I re-auth manually. That's the honest trade-off: $0 automation means you become your own on-call engineer. When something breaks at 2am, there's no Zapier support chat. It's you, the logs, and patience.

## The limitation I accepted

No redundancy. If GitHub Actions has an outage (it has, twice in the last year), my Monday posting batch doesn't run. I missed one week of scheduled content. If I were paying for Zapier, that wouldn't have happened — their uptime is better and they have retry logic I'd have to build myself. For my revenue level (under $4k/month), the $147/month savings is worth one missed week per year. If I were at $20k/month, I'd pay for managed tools without thinking.

## What I'd tell someone starting today

Pick one workflow. Not five. Automate the one that annoys you most — for me it was invoice reminders, which used to take me 90 minutes/week manually. Build that end to end. Verify it runs for 30 days without intervention. Then add the next one. I tried to automate everything in a weekend once. It took 3 weeks to debug, and two workflows silently failed for a month before I noticed. Slow is fast here.
