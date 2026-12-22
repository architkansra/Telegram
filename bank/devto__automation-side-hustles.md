# Automation side hustles

# I Make $400–$1,200/Month Selling Small Automations I Built in a Weekend

I'm a freelance developer with a full-time job. About two years ago I realized my actual marketable skill wasn't "building apps" — it was "gluing APIs together so humans stop doing copy-paste work." That realization turned into a side income stream that's stayed steady across dry months in my consulting business.

Here's the model, the tools, and the parts nobody warns you about.

## What "automation side hustle" actually means

Forget the fantasy of passive income bots. The real version is this: a small business owner has a task they or an employee do manually every week. You write code or configure a workflow that does it instead. You charge for the build and, ideally, a monthly retainer for hosting and maintenance.

Examples from my own book of work:

- A property manager who manually copied new lease inquiries from a web form into a Google Sheet, then emailed a welcome packet. I replaced it with a Make.com scenario plus a small Python script that pulls tenant data, fills a PDF template, and emails it. Build: $350. Retainer: $40/month.
- A solo recruiter who downloaded CSVs from three job boards every Monday and deduplicated them in Excel. I wrote a script that aggregates via API, dedups by email domain, and posts to a Notion database. Build: $600. Retainer: $60/month.
- A Shopify store owner who manually refunded partial orders and restocked inventory. I built a private app that listens for refund webhooks and updates inventory. Build: $800. Retainer: $75/month.

None of these are SaaS. They're single-tenant, single-purpose, and that's why they sell.

## The stack I actually use

I don't standardize on one tool. I pick based on who will own it after I'm gone.

- **Make.com (formerly Integromat)** — for clients who want to see and tweak their own workflows. Visual, cheap ($9–$29/month plans), and the debugger is genuinely good. Most of my builds start here.
- **n8n (self-hosted)** — when a client has data they won't send to third parties. I run it on a $5/month VPS. One-time setup, you own the instance.
- **Python + cron on a cheap VPS** — for anything needing real logic: PDF generation, fuzzy matching, scraping behind auth. Stack: httpx, pandas, reportlab, python-dotenv. Hosted on a $6 Hetzner or DigitalOcean droplet.
- **Playwright** — for the ugly cases where a vendor has no API. Browser automation is brittle but sometimes it's the only door.
- **Zapier** — I almost never recommend it for new builds because task-based pricing punishes high-volume workflows, but clients sometimes already have accounts. I'll use it to avoid forcing a migration.

## Pricing that doesn't eat your weekends

Early on I underpriced. A $150 build that took 12 hours taught me that. My current framework:

- **Discovery call: free, 20 minutes, with a hard rule.** If I can't estimate the build in 20 minutes, I charge $75 for a paid scoping session. Vague clients are the ones who drain you.
- **Build price = estimated hours × $60–$90**, with a floor of $300. Anything below $300 isn't worth the context-switching and support.
- **Retainer = hosting cost + 1 hour of support/month**, usually $40–$90. I require a retainer for anything I host. No retainer, no hosting — they get the code and a README.
- **Change requests are billed separately**, quoted in writing before I touch anything.

The retainer is the part that makes this a real income stream rather than a series of one-off gigs. Ten retainers at $50 average is $500/month for maybe 3 hours of actual work.

## Where clients come from

Cold outreach doesn't work well for this. What works:

1. **Local business groups** — Facebook groups for real estate agents, accountants, small agency owners. I answer automation questions for free for two weeks, then DM the people whose problems match what I can actually solve.
2. **Upwork, narrowly** — I don't bid on "build me an app." I search for keywords like "Zapier," "Make.com," "scrape," "CSV," "automate report." Those postings are from people who already know what they want and have budget.
3. **Referrals from one good client** — my best month came from a single accountant who introduced me to three other accountants. Same industry, same pain points, copy-paste pitch.

## The honest limitation

Automation work is unglamorous maintenance disguised as building. APIs change versions. A vendor quietly adds a CAPTCHA and your Playwright script dies at 2am. A client's Google Workspace admin revokes a token and their entire workflow stops. You will be the person woken up by a "why did my emails stop" message.

The trade-off I accepted: I keep builds small and stateless, I write runbooks for every scenario (literally a Markdown file in the repo: "if X fails, do Y"), and I cap retainers at a number of clients I can actually support in a single evening. My ceiling is about 15 active retainers. Beyond that, quality drops and I start dreading the inbox.

The other thing: this is not a path to quitting your day job unless you productize. Single-tenant custom work doesn't scale past your hours. If you want out, you eventually either build a template product (I haven't) or hire. I'm honest that I haven't cracked that step, and I'm fine with it — $500–$1,200/month of mostly-passive income on top of a salary is a good trade for me.

## If you're starting from zero this week

1. Pick one tool. Make.com if you're visual, Python if you code. Don't learn three at once.
2. Automate something in your own life first — I started by auto-sorting
