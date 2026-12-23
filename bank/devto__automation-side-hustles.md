# Automation side hustles

# Automation Side Hustles: What Actually Paid Me (And What Didn't)

I run a small automation practice on the side, and for a while I treated it like a magic money machine. It isn't. But once I stopped selling "AI" and started selling boring, specific time savings, the work got easier to close and easier to deliver. Here is the honest breakdown of what actually produced income, what tools I used, and where I lost money.

## The Three Offers That Consistently Sold

After dozens of conversations, three offers kept getting yeses. Not because they are clever, but because the buyer could picture the exact hours they would get back.

### 1. Workflow Plumbing ($150–$500 per workflow)

This is the bread and butter. A small business has a process that touches four tools, and someone manually copies data between them. I connect them.

A typical build looks like this:

- Trigger: new lead from a form or ad platform
- Step 1: create contact in CRM
- Step 2: add row to a tracking sheet
- Step 3: send a personalized email sequence
- Step 4: post a summary to a Slack channel

Tools: Make.com for clients who want a visual editor they can peek at, n8n (self-hosted on a cheap VPS) for clients who want to own their data, Zapier when the client already pays for it and wants zero maintenance from me.

I price per workflow, not per hour. A three-step workflow is $150. A branching workflow with filters, retries, and error handling is $500. The error handling is the part most beginners skip, and it is the part that determines whether the client calls you back.

### 2. Data Collection and Cleanup ($200–$800 per job)

Small operators need lists, prices, or inventory scraped from sites that do not offer exports. I build a small Python script, run it, and deliver a clean CSV or a live Google Sheet.

Stack: Python, Playwright for JavaScript-heavy sites, BeautifulSoup for static pages, pandas for cleanup. I always deliver the raw output plus a cleaned version, because clients almost always find a column they want renamed or a filter they forgot to mention.

I charge $200 for a one-time scrape under 5,000 rows. $800 when it needs to run on a schedule, handle pagination, and survive layout changes.

### 3. Reporting Dashboards ($300–$1,000)

Owners want one screen that answers "how are we doing this month." I pull from their ad accounts, payment processor, and CRM, then build a Looker Studio dashboard with refresh on a schedule.

The money is not in the dashboard itself. It is in the first hour of the call where I ask what decisions they actually make, and then build only those views. A dashboard with twelve charts and no decisions attached is a dashboard nobody opens.

## The Delivery Process I Actually Use

I stopped improvising after a client watched me debug a webhook live on a call. Now I follow the same sequence every time:

1. Fifteen-minute discovery call. I ask them to screen-share the exact manual process. I record it with permission.
2. I write the steps in plain English and send them back for confirmation. This single step has saved me from building the wrong thing more times than I can count.
3. Build in a staging environment with sample data, not their real data.
4. Run it against real data while they watch, or record a Loom walkthrough.
5. Handover document: what it does, what breaks it, how to pause it, where credentials live.
6. Thirty days of free fixes for bugs I caused. After that, a small monthly retainer or per-incident billing.

## What Didn't Work

Selling "automation" as a category. Buyers do not wake up wanting automation. They wake up annoyed that Friday invoicing takes two hours. Lead with the pain, price the outcome.

Also, building complex multi-step AI chains for small clients. I tried offering GPT-based email drafting pipelines. The outputs needed human review every time, the clients felt the results were "weird," and I spent more time babysitting prompts than I charged for. I now only add AI steps where a human already reviews the output anyway, like summarizing a support ticket before a human replies.

## The Honest Limitation

Automations rot. An API changes a field name, a site updates its markup, a vendor raises a rate limit, and a workflow that worked perfectly starts failing silently. The silent part is the real problem: clients do not notice for weeks, by which point the data is garbage.

I now build in a lightweight health check on every workflow: a daily ping to myself if a run errors, a last-success timestamp written to a sheet, and a monthly ten-minute review call. Even with that, I still eat some unpaid repair time. If you want purely passive side income, automation is not it. It is closer to a small maintenance business with high upfront margins.

## If You Want to Start This Week

Pick one tool and get fluent before touching a client: Make.com is the fastest to learn, n8n is the most flexible
