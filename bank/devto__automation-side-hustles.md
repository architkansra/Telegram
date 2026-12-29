# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay the Bills

I started automating things because I was tired of doing the same repetitive tasks for clients who paid me by the hour. The math never worked: I'd spend four hours on a $200 project, then another two hours invoicing and chasing payment. My effective rate hovered around $33/hour before taxes.

Three years later, I run three automation-based income streams that generate roughly $3,200/month combined. None of them require me to be at my computer when the work happens.

Here's what they are, how I built them, and the trade-offs nobody talks about.

---

## Hustle 1: Form Processing for Local Businesses ($1,400/month)

**The problem:** A friend who runs a plumbing company showed me their intake process. Customers fill out a Typeform. Someone manually copies each field into Jobber (their field service software), creates a Google Calendar event, sends a confirmation email, and logs it in a spreadsheet. Takes 12–15 minutes per lead. They get 40–60 leads a month.

**The build:** I used n8n (self-hosted on a $6/month DigitalOcean droplet) to connect Typeform → Jobber API → Google Calendar API → Gmail API → Google Sheets. The workflow triggers on form submission, does all five steps in parallel, and posts a summary to their Slack channel. Took me about 18 hours to build and test, including learning the Jobber API quirks.

**The deal:** I charge $350/month for the workflow + $50/month for hosting/maintenance. They save ~10 hours/month of admin time. I have three similar clients now (HVAC, landscaping, pest control). Each took 6–8 hours to customize after the first one.

**Tools:** n8n, DigitalOcean, Typeform, Jobber, Google Workspace APIs

---

## Hustle 2: Etsy Order Fulfillment for Digital Products ($900/month)

**The problem:** A seller making $4K/month selling Notion templates and printable planners was manually downloading each order, renaming files based on customer name, uploading to Google Drive, generating share links, and emailing them. 8–12 minutes per order. 150+ orders/month.

**The build:** Built a Make (formerly Integromat) scenario: Etsy webhook → filter digital vs physical → download attachment → rename with `{{customer.last_name}}-{{order.id}}-{{product.name}}` → upload to Google Drive folder structured by product type → create share link → send via Gmail template with dynamic variables. Added a retry module for the 3% of orders where Etsy's webhook fires before the file is ready.

**The deal:** $300/month flat. She saves 25+ hours/month. I have two other Etsy sellers on the same pattern. Each new client takes ~4 hours to onboard because the template is reusable.

**Tools:** Make, Etsy API, Google Drive API, Gmail API

---

## Hustle 3: Competitor Price Monitoring for Amazon Sellers ($900/month)

**The problem:** Two FBA sellers I met at a meetup were manually checking 50–80 competitor ASINs weekly. They'd copy prices into a spreadsheet, calculate their repricing rules, update Seller Central. 3–4 hours/week each.

**The build:** Python script on a scheduled GitHub Action (free tier). Uses Rainforest API ($0.002/request) to pull current prices for their tracked ASINs. Applies their repricing logic (min/max bounds, match lowest FBA, stay $0.50 above FBM, etc.). Pushes updates via SP-API. Logs everything to a Google Sheet they can audit. Runs 4x daily.

**The deal:** $450/month each. They save 12–16 hours/month combined. The script handles ~320 ASINs total. My cost: ~$40/month in API calls. GitHub Actions runs free.

**Tools:** Python, GitHub Actions, Rainforest API, Amazon SP-API, Google Sheets API

---

## The Stack I Actually Use

| Layer | Tool | Monthly Cost |
|-------|------|--------------|
| Orchestration | n8n (self-hosted) | $6 (droplet) |
| Orchestration | Make | $29 (Core plan) |
| Compute | GitHub Actions | Free |
| APIs | Rainforest, Jobber, Etsy, SP-API | ~$80 total |
| Monitoring | Uptime Kuma (self-hosted) | Included in droplet |
| Docs/Client portals | Notion | Free personal |

Total infrastructure: ~$115/month. Revenue: ~$3,200/month. Margin: ~96%.

---

## How I Get Clients (Without Cold Email)

1. **Local meetups** — Chamber of Commerce, BNI, industry-specific groups. I go once a month, listen to people complain about spreadsheets, offer a free 30-min audit.
2. **Upwork, but specific** — I bid only on "automate X with Y" posts where I already have a template. My proposal: "I've built this exact workflow for a [similar business]. Can show you a Loom demo. $X/month, cancel anytime."
3. **Referrals** — Every contract includes: "If you refer someone who signs up, you get one month free." Two of my six clients came this way.

---

## The Honest Limitation

**Maintenance is invisible work that doesn't feel like progress.**

APIs change. Etsy's webhook payload structure shifted twice in 18 months. Amazon SP-API rotated credentials and broke my token refresh logic. n8n updates occasionally break custom nodes. I spend 4–6 hours/month just keeping things running — debugging failed executions, updating selectors, renewing tokens, adjusting for rate limit changes.

That time doesn't scale. If I add two more clients, maintenance becomes 10–12 hours/month. I've thought about hiring a junior dev to handle it, but the context switching cost is high — they'd need to understand six different business logics, not just code.

The trade-off: **high margin, low scale ceiling.** I'm comfortable at $3–4K/month. Past that, the model breaks unless I productize one workflow into a SaaS (which introduces its own problems: support, churn, marketing, infrastructure).

---

## What I'd Tell My Past Self

- **Charge monthly, not per project.** Recurring revenue lets you say no to bad clients. Per-project work pulls you back
