# Automation side hustles

# The Automation Side Hustle That Actually Paid Me (And the One That Didn't)

I started selling automations on the side three years ago, and I've made roughly $14,000 doing it. That's not life-changing money, but it's consistent, and it came from nights-and-weekends work that didn't burn me out. The part I don't see discussed enough: most of the automation "business" advice online is written by people selling courses about selling automations. Here's what the work actually looks like from the practitioner side.

## What I actually sell

I don't sell "AI automation consulting." I sell two specific, narrow deliverables:

1. **Zapier/Make.com rebuilds for agencies.** A marketing agency has a Frankenstein of Zaps connecting HubSpot, Slack, Google Sheets, and their project tool. Things break. I audit the whole thing, rebuild it with error handling and logging, document it, and charge a flat fee. Typical project: 6-12 hours of work, $400-$900.
2. **Python scripts for one-off data tasks.** A recruiter wants to scrape a niche job board daily and email them a digest. A real estate investor wants every new listing in three zip codes dropped into a Google Sheet with a rent estimate. These are ugly, single-purpose scripts. $150-$350 each.

I used to also offer "custom automation retainers" — monthly fees to maintain and tweak things. I stopped. The revenue was predictable but the scope creep was relentless, and I was effectively on call for $200/month per client. Not worth it for side-hustle hours.

## How I find clients

This is the part people skip. Automations are a solution looking for a problem. Nobody wakes up and searches "I need an automation." They search "how to move HubSpot contacts to Slack automatically" or "automate invoice reminders QuickBooks."

So I write. Specifically:

- **Niche forum answers.** I'm active in a handful of communities where operators hang out — small agency owner groups, real estate investing forums, recruiting communities. When someone complains about a manual process, I reply with a specific answer and mention I do this for a living. Roughly one in fifteen of those replies turns into a paid conversation.
- **A small library of "how I built this" posts.** I have maybe a dozen short writeups of automations I've built (with client details scrubbed). They rank for long-tail queries. They bring in maybe two inbound leads a month. That's enough.
- **Upwork, selectively.** I take Upwork work only when the job description is specific and the budget is stated. "Need someone to automate our reporting" with no budget listed is a waste of a proposal. "Need a Zapier flow that pulls Meta ad spend into a Google Sheet daily, $300 budget" — that's a real job with a real buyer.

I don't do cold outreach. I'm bad at it and the conversion is terrible for this kind of work.

## The tech stack that actually matters

I've used a lot of tools. Here's what survived:

- **Make.com over Zapier for anything complex.** Zapier is faster to build in for simple flows, but the moment you need branching, error handling, or data transformation, Make's visual scenario builder saves hours. Pricing is also friendlier for multi-step flows. I still use Zapier for clients who already have it and don't want to migrate.
- **Python with `requests`, `pandas`, `gspread`, and `playwright`.** Playwright for scraping dynamic sites, gspread for Google Sheets. I don't use Selenium anymore — Playwright is faster and less flaky.
- **n8n for self-hosted clients.** Only two clients have wanted this. It's a good tool but the self-hosting overhead is real, and I only recommend it when data privacy is a hard constraint.
- **Notion for documentation.** Every deliverable includes a Notion page: what it does, how to run it, what to do when it breaks, credentials location. This single thing reduced my support load by about 80%.

## Pricing: what I got wrong for a long time

I used to price by the hour. $45/hour. Terrible idea. Clients would micromanage, scope would balloon, and my effective rate would crater.

I switched to flat-fee project pricing with a defined scope and a stated number of revisions. The work didn't change; the money got better, and clients were happier because they knew what they were paying.

The other thing I got wrong: charging for discovery. I used to do free 30-minute calls. Half of them were people who wanted free consulting and had no budget. Now I charge $50 for a discovery session, credited toward the project if they proceed. This filters out roughly 70% of tire-kickers and doesn't seem to deter real buyers.

## The honest limitation

Here it is: **automation side hustles don't scale without becoming a real business.** Every hour is billable. There's no passive income. The "build once, sell many times" dream is mostly marketing — my scripts are too specific to one client's setup to resell, and generic templates compete with free YouTube tutorials. I've tried packaging a couple of common flows as templates on a marketplace. Total revenue: about $90. The marketplace takes 50% and the support burden for a $15 template is the same as for a $400 project.

If you want passive income, this isn't it. If you want a side hustle that pays well per hour, builds a skill that compounds, and has steady demand, it is.

The trade-off I made peace with: I cap this at roughly 10 hours a week. Above that, I'm running a consulting practice, not a side hustle, and I'd rather keep my day job's stability. That cap means I turn away work, which feels wrong but keeps the thing sustainable.

## If you're starting from zero

1. Pick one tool. Make.com is the best starting point — visual, forgiving, generous free tier.
2. Pick one industry. Don't be "an automation person." Be "the person who automates things for [specific niche]."
3. Build three portfolio pieces on your own accounts, with real data, documented publicly. Screenshots and a Loom walkthrough beat a resume.
4. Answer questions in two communities for a month before mentioning you charge money. Build reputation first.
5. Charge flat fees from project one. Don't "start low to build a portfolio." Your first client at $400 teaches you more than ten projects at $50.

The boring truth:
