# Automation side hustles

# Three Automation Side Hustles That Actually Pay (And One That Didn't)

I maintain automation scripts for a living — web scrapers, data pipelines, API integrations. At some point I realized the same skills I use at work could generate income outside of it. Not "passive income" in the motivational-poster sense, but real money from automations that solve specific, boring problems for people who'd rather pay $50–$500 than deal with them.

Here's what worked, what didn't, and the numbers behind each.

## 1. Custom Scrapers and Data Extraction

I built a small gig listing where clients describe what data they need extracted from a website, and I deliver a working script plus documentation.

**The setup:**

- Stack: Python with Scrapy or Playwright, depending on how hostile the target site is
- Delivery: A single `.py` file with requirements.txt, plus a 1-page README explaining how to schedule it (cron, Task Scheduler, or a simple Docker container)
- Pricing: I charge $75 for a straightforward single-page scrape, $150–$300 for multi-page or authenticated flows

**Where clients come from:** Upwork (still alive for this), but mostly I get repeat clients through a simple landing page with two examples and a contact form. I rank on page one of Google for long-tail searches like "extract product prices from [specific site] script."

**The honest trade-off:** Maintenance requests. Sites change their structure. Every scraper I deliver will break within 30–90 days. I charge a $25/month retainer per scraper for fixes, and about 60% of clients take it. That retainer is where the real recurring revenue lives — the initial build is almost break-even once you account for the back-and-forth.

## 2. Automated Report Generation for Local Businesses

This one came from a neighbor who runs a small landscaping company. He spent 4 hours a month compiling client reports in Google Sheets. I built him a script that pulls data from his invoicing tool (FreshBooks API), formats a branded PDF, and emails it to each client on the 1st of the month.

He paid $400 for the build and $30/month to keep it running.

**I then packaged this into a service:** "I'll automate your monthly client report." The target market is any service business that bills recurring clients — landscapers, tutors, cleaning services, freelance designers.

**The process per client:**

1. 30-minute call to understand their invoicing tool and report format
2. 4–6 hours of development (API integration, PDF templating with WeasyPrint, email delivery via SMTP or the client's existing email tool)
3. One revision round
4. Handoff with a monitoring script that alerts me if the job fails

**Revenue:** I've done 14 of these over the past year. Roughly $7,000 in build fees plus about $380/month in recurring maintenance. Not life-changing, but it required zero ongoing client interaction after delivery.

**The limitation:** Every invoicing tool has its own API quirks. FreshBooks and QuickBooks are well-documented. But when a client uses something niche like Zoho Books or a spreadsheet-based system, development time doubles. I now only take clients on tools I've already worked with, or I charge more.

## 3. Workflow Automations for Small Teams (Zapier/Make Consultant)

This is the least technically interesting but most reliably profitable. Small businesses — real estate agents, e-commerce stores, recruiting firms — have manual processes that Zapier or Make can handle, but the owners don't have time to configure them.

**My rate:** $100 per automation workflow. A typical project involves 3–5 workflows, so $300–$500 per engagement.

**What I automate most often:**

- Lead capture from web forms → CRM → automated follow-up email sequence
- Order confirmation flows (purchase → inventory update → shipping notification → review request)
- Internal notifications (new hire onboarded → Slack message to IT → calendar invite for training → task assignment in project tool)

**Where the work comes from:** I post in local business Facebook groups offering a free 15-minute audit of their workflow. About 1 in 5 audits converts to a paid project. The audit itself is just me watching them describe their process and identifying the 3 most automatable steps.

**The honest trade-off:** Zapier's pricing model eats into client value. If a client's plan limits them to 500 tasks/month, I have to design workflows that minimize "tasks" (Zapier's billing unit). Sometimes this means recommending Make instead, which is cheaper but requires the client to be slightly more technical. I've lost a few clients because I recommended switching platforms.

## What Didn't Work: Selling Pre-Built Automation Templates

I spent about 60 hours building a library of 20 pre-made automation templates — things like "auto-post RSS feeds to Twitter and LinkedIn" or "sync Typeform responses to a Google Sheet with conditional formatting." I listed them on Gumroad at $15–$30 each.

Total revenue after 8 months: $210.

The problem is that pre-built templates have infinite competition and zero differentiation. Anyone can find a free YouTube tutorial for most of these. The templates that sell are the ones solving a problem so specific that the buyer can't easily replicate it — which is exactly what custom work provides.

If I were to try again, I'd only offer templates for platforms with poor native integration options (e.g., niche project management tools, industry-specific CRMs). But even then, the support burden would likely outweigh the revenue.

## The Pattern

Every automation side hustle that worked had three things in common:

1. **Specificity** — not "I automate things" but "I extract data from real estate listing sites" or "I automate monthly reports for service businesses"
2. **Recurring component** — either a maintenance retainer or a platform subscription that keeps the client dependent on you
3. **Low acquisition cost** — all three came from either existing work (neighbor), SEO on long-tail keywords, or free audits in communities where the target clients already hang out

The work isn't passive. Each project requires 4–15 hours of active development and communication. But the hourly effective rate ($50–$120/hour depending on the project) is significantly above what I'd earn doing generic freelance development, because I'm not competing on price — I'm competing on knowing exactly which automation solves their specific bottleneck.
