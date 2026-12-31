# Zero-cost automation

# Zero-Cost Automation: How I Run a Small Business on Free Tools

I run a one-person consulting operation. For the first two years, I paid roughly $200 a month across Zapier, Calendly, and a handful of SaaS tools that I never used past their basic features. Then I spent a weekend rebuilding everything on free tiers. That was the best weekend I've had in years.

Here's what I actually use, what I've given up, and the honest limitation that still bites me.

## The Stack

Four tools carry almost all of my automation load.

**n8n (self-hosted, free).** I run it on a $5/month VPS, which technically violates "zero-cost" until you realize that same VPS also hosts my website. n8n is the backbone. It replaced Zapier entirely. The free tier of n8n cloud exists, but self-hosting gives unlimited executions, which matters once you're running more than 20 workflows.

**Google Apps Script.** Still free, still underused. I use it for anything that touches Google Sheets, Gmail, or Calendar. It's slower than n8n for complex logic, but for "when a form is submitted, append a row and send an email," it's ten lines of code and zero cost.

**Make (formerly Integromat) free tier.** 1,000 operations per month. I use it for one specific workflow: watching a shared Dropbox folder and moving new files into a Google Drive structure. I kept this on Make because the visual router is genuinely faster to build for file operations, and 1,000 ops covers it.

**IFTTT free tier.** Two applets. One posts new blog entries to a Slack channel. One logs Stripe charges to a spreadsheet. That's it. IFTTT's free tier now limits applets, so I don't build anything critical on it.

## The Workflow That Actually Saves Time

My favorite automation is client onboarding. It runs end to end without me touching anything.

1. Client pays an invoice through Stripe.
2. A webhook fires into n8n.
3. n8n creates a folder in Google Drive from a template.
4. n8n adds a row to my master client spreadsheet with name, email, project type, and start date.
5. n8n sends a welcome email from my Gmail with a Calendly link and a questionnaire.
6. n8n creates a task in Notion with a due date seven days out.

Before this, onboarding took me about 40 minutes per client. Now it takes zero. The only part I still do manually is the actual kickoff call.

The build took me about six hours the first time. I've rebuilt it twice since, and each version takes about 90 minutes because I keep a template workflow saved.

## The Honest Limitation

Free tiers break in predictable ways, and this is the trade-off I live with.

n8n self-hosted is free, but it's mine to maintain. When it goes down at 2 a.m. because a node version changed or a webhook URL rotated, I'm the one debugging it at 2 a.m. That has happened three times in two years. Each fix took under an hour, but it's real downtime, and it happened during a period when I had active client work.

The second limitation is scale. Free tiers have operation limits that bite suddenly. Make's 1,000 ops per month sounds generous until a single misconfigured loop burns through 800 in an afternoon. I now have alerts set at 50% and 80% of monthly quota, and I check them every Monday.

The third is support. When something breaks on a paid tool, you open a ticket. When something breaks on a free tool, you search GitHub issues and hope someone else had the same problem. For n8n, the community is excellent. For IFTTT, support is effectively nonexistent.

## What I'd Tell Someone Starting Today

Pick one tool and learn it deeply. Don't spread yourself across five platforms because they're all free. n8n if you're technical. Zapier's free tier if you're not. Build your first automation around something you do at least five times a week, not something that happens once a month. The time savings only compound when the trigger fires often.

Also: write down what each automation does. I have a single Google Doc that lists every workflow, its trigger, its actions, and what to check when it breaks. It took me an hour to write. It has saved me at least ten hours of confused debugging.

Zero-cost automation is real, but it's not free. You pay in maintenance time instead of money. For me, that trade is worth it. It might not be for you, especially if your time is billed at a high rate or if your business can't tolerate the occasional 2 a.m. outage.

That's the honest answer.
