# Automation side hustles

# I Built a $3,200/Month Side Hustle Automating Other People's Boring Work

Six months ago I was spending my evenings writing Python scripts to clean up CSVs for a friend's landscaping business. He paid me $150 a pop. Then another small business asked. Then another. I realized the thing I found trivially easy — gluing apps together so humans didn't have to copy-paste between them — was a service people would pay for every month.

This is the playbook I use now. No agency, no employees, just me, a laptop, and a handful of recurring clients.

## What I actually sell

I sell "automations" — workflows that move data between the tools a small business already pays for, without them touching it. Examples that are currently live for clients:

- New Typeform lead → row in Airtable → Slack ping to the owner → personalized welcome email via Gmail
- Stripe payment → invoice PDF generated → emailed to customer → logged in Google Sheets
- Daily 6am pull of yesterday's orders from Shopify → formatted summary → posted to a Notion dashboard
- Webflow form submission → CRM contact → tagged → added to a Mailchimp segment

Each one took me 2–6 hours to build. Each one bills $200–$600/month in "maintenance and hosting," even though after month one I barely touch them.

## The stack I use (and why)

I'm not loyal to one tool. I pick based on the client's existing setup:

- **Make (formerly Integromat)** for anything visual and multi-step. $9/month for the tier I resell access to. Best for clients who want to "see" their automation.
- **n8n** self-hosted on a $6/month Hetzner VPS when I want zero per-execution costs and full control. I run about 40 workflows on one box.
- **Zapier** only when the client already has a Zapier account and refuses to migrate. I bill a premium for supporting it.
- **Python + cron** for anything needing custom logic, scraping, or PDF generation. Hosted on the same VPS.
- **Airtable** as the "database" layer for clients who don't want a real database. Surprisingly robust up to ~50k records.

The honest rule: I never make a client learn a new tool. I build inside what they already have open every day.

## How I find clients

I don't cold pitch. I do three things:

1. **Audit my own network.** I message 10 small business owners I know and ask: "What's a task you do every day that you wish you didn't?" About half reply with something automatable.
2. **Offer a free 30-minute "automation audit."** I screen-share, watch them work for half an hour, and point out 3–5 automatable steps. Roughly 1 in 4 becomes a paid build.
3. **Ask for referrals after delivery.** My close rate on warm referrals is around 60%, which is the highest-ROI channel I have.

I tried Upwork for two weeks. Got one $80 job and a lot of unpaid "can you just..." messages. Dropped it.

## Pricing that doesn't make me hate myself

Early on I charged per hour ($45/hr) and hated it — every client felt like a boss. Now I charge flat:

- **Setup fee:** $300–$1,200 depending on complexity, paid 50% upfront, 50% on go-live.
- **Monthly retainer:** $150–$600/month for "monitoring, fixes, and small changes." This is where the real money is — it's almost pure margin because the automations mostly run themselves.

My current book: 11 clients, average retainer ~$290/month, plus 2–3 new setups per month. Roughly $3,200/month recurring, $1,500–$3,000/month in setup fees.

## The part nobody warns you about

Automations break. APIs change field names. A client renames a Google Sheet column and suddenly nothing flows. Email deliverability tanks. Zapier has an outage at 2am.

I learned this the hard way in month three, when a client's lead pipeline silently died for nine days because a webhook URL expired. I now build defensively:

- Every workflow has an error branch that emails me and the client.
- I run a weekly "health check" script that pings each automation's last successful run timestamp.
- I keep a changelog per client so when something breaks I know what changed.
- I tell clients upfront: "I'll fix breakages within one business day; I don't guarantee 100% uptime because I don't control the platforms."

That last sentence is the limitation I have to live with. I am not the platform. When Make has an outage, I look like I failed. I mitigate with redundancy where it matters (critical lead flows get a backup email notification) but I can't promise what I don't own.

## If you want to start this weekend

1. Pick one tool and get good at it. I'd start with Make — the free tier is generous enough to build a real demo.
2. Build one automation for yourself or a friend that saves at least 3 hours/week. Document it with a Loom video.
3. Show that video to 5 small business owners. Not a pitch — just "look what I made, does this look useful?"
4. Charge for the second one. Don't work free twice.

The barrier to entry is low, which is both the opportunity and the risk. Anyone can drag-and-drop a Zap. The moat is understanding a business's process well enough to know *which* steps to automate and *what to do when it breaks*. That part takes months of real client work. There's no shortcut I've found.

If you've built automations for clients, I'd love to hear how you price maintenance — that's still the part I'm least confident about. Drop it in the comments.
