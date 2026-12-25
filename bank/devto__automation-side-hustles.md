# Automation side hustles

# Automation Side Hustles: How I Earn Consistent Income Building Bots and Workflows

I got into automation side hustles by accident. A friend ran a small landscaping company and was copy-pasting leads from a web form into a spreadsheet every morning. I wrote a twenty-line Python script that did it in under a second. He paid me $80 to build it, then $40 a month to keep it running. That was the moment I realized most small businesses have a version of that same problem sitting right in front of them.

Since then, I've built everything from price-monitoring bots to invoice-reminder workflows to data pipelines that sync three different SaaS tools. None of it is glamorous. All of it pays reliably. Here's how the whole thing actually works from the inside.

## The Three Kinds of Automation Work That Pay

I group my projects into three buckets. Each one has a different earning shape, and knowing the difference keeps you from quoting wrong.

**1. One-off scripts and bots.** A client needs something scraped, transformed, or moved once, or on a simple schedule. Examples: pulling competitor prices daily, downloading all files from a client portal, converting a folder of PDFs into structured rows. These are typically $150 to $600, scoped tightly, and done in a weekend. I charge a flat fee plus a small handoff doc.

**2. Workflow automation for small businesses.** This is the bread and butter. A client has a process that touches four tools, say a form, an email, a spreadsheet, and a CRM, and wants it to run without a human. I build it in Make.com or n8n, test it for a week, and hand over a documented flow. Pricing lands between $400 and $1,200 depending on branch logic and error handling. I also offer a $50 to $150 monthly maintenance retainer, and roughly half my clients take it.

**3. Data pipelines and integrations.** Slightly bigger. A client needs sales data from Shopify, ad spend from Meta, and email metrics from their ESP combined into one reporting sheet or dashboard. These run $800 to $2,500 and usually take one to two weeks. The deliverable is the pipeline plus a short video walkthrough.

## A Real Example With Real Numbers

A local home-services company was paying a virtual assistant six hours a week to copy leads from a web form into their CRM, tag them by service type, and send a welcome email. I built a Make.com scenario: webhook catches the form, a router splits by service type, CRM record created, tag applied, welcome email sent, and a Slack notification to the owner. Total build time was about four hours. I charged $500 for setup and $60 a month to monitor and fix edge cases.

Their VA hours dropped to about thirty minutes a week of review. The owner told me the $60 retainer paid for itself in the first hour it saved. That is the pitch in one sentence: I sell back time at a discount.

## The Stack I Actually Use

I keep tools boring on purpose. Clients do not care about cleverness; they care that it keeps running.

- **Make.com** for business workflows with lots of app connectors. Fast to build, easy for clients to understand, and the pricing tiers are predictable.
- **n8n** when a client wants self-hosting or has strict data rules. I run it on a small VPS.
- **Python with requests, BeautifulSoup, and Playwright** for scraping and anything Make cannot reach. Playwright earns its keep on JavaScript-heavy sites.
- **Airtable and Google Sheets** as the cheap database layer. Most small businesses already live in spreadsheets, so meeting them there reduces friction.
- **cron or a simple scheduler** for timing. I avoid overengineering. A daily cron job is fine until volume demands a queue.
- **A $5 VPS** for anything that must run continuously. Total infrastructure cost per client is usually under $10 a month, which makes retainers almost pure margin.

I write everything in plain Python or no-code first, and only reach for a framework when a project clearly needs it. Half my projects never touch a framework at all.

## Finding Clients Without Cold Outreach

I do not cold email. My pipeline comes from three places.

First, **existing small-business owners I already know.** The landscaping friend referred two more. Word of mouth is slow but the trust is pre-built, and those clients rarely haggle.

Second, **Upwork, but only on specific searches.** I filter for "Make.com," "Zapier," "scraping," and "data entry automation." I ignore the vague postings. A posting that says "need someone to automate my Shopify to Google Sheets" is a real job with a real budget. I reply with a two-sentence plan and a fixed price. Conversion is decent because specificity signals competence.

Third, **a simple portfolio page** listing three past projects with the problem, the tool, and the result in hours saved. No case-study novel. Clients skim; give them numbers.

## Pricing Rules I Learned the Hard Way

- Quote fixed prices, not hourly, for scoped work. Hourly invites scope creep and awkward conversations.
- Always include a "what happens when it breaks" clause. Data sources change. APIs deprecate. Say upfront whether fixes are billable.
- Charge for the first month of monitoring separately. If it survives thirty days without intervention, it is stable enough to drop to a lower retainer.
- Never discount the build to win a retainer. The build is where the value is; the retainer is gravy.

## The Honest Trade-Off

Here is the part most automation content skips. Automation work is not passive income, at least not for the first year. Every client's site will change its markup.
