# Automation side hustles

# I Built Automation Workflows for Small Businesses on the Side for Two Years — Here's What Actually Paid

I started offering automation services as a side hustle because I was tired of watching small business owners copy-paste data between apps for two hours every morning. I'm a developer by day, and I already knew tools like Zapier, Make, and n8n from my own work. The gap between what I knew and what a local dentist office, real estate agent, or ecommerce shop needed was enormous. That gap is where the money was.

This is not a "make $10k/month in 30 days" post. It's what worked, what didn't, and the honest math.

## The Three Services That Actually Sold

I tried selling a lot of things. Custom bots, full SaaS builds, "AI automation." Most of that died in the sales call. What consistently closed was narrow, repeatable work:

**1. Lead capture and routing.** A form submission on a website → creates a row in Google Sheets → sends a Slack message → books a Calendly meeting → drops a tag in the CRM. I charged a flat $300–$600 depending on number of steps. Build time: 2–4 hours. Most clients had zero of this connected.

**2. Invoice and document processing.** A scanned receipt or PDF invoice arrives in Gmail → OCR extracts amount, vendor, date → row appended to a Google Sheet → flagged for approval if over $500. I used Make with the built-in OCR module plus a small Claude API call for messy receipts. Charged $400–$800. Build time: 3–6 hours.

**3. Reporting automation.** Pulling weekly numbers from Shopify, Meta Ads, and Google Analytics into one formatted Google Slides or PDF report, emailed to the owner every Monday. Charged $500–$1,200 setup plus $50/month maintenance. Build time: 6–10 hours.

Notice the pattern: each one replaces a task someone was doing manually, badly, and resentfully. That's the pitch. Not "automation" — "you never have to do that spreadsheet again."

## The Stack I Actually Used

I kept tools boring and reliable:

- **Make (Integromat)** for 80% of builds. Visual, good error handling, cheap.
- **Zapier** only when a client wanted to own and edit the workflow themselves. Its UI is friendlier for non-technical owners.
- **n8n** self-hosted on a $5/month VPS for clients with sensitive data or high volume. One client's workflow ran 40,000 executions/month; Make's pricing would have eaten the margin.
- **Google Sheets** as the universal database. Clients understand it. Don't fight that.
- **Claude API** for any step involving unstructured text — receipts, emails, support tickets. Cost roughly $0.003 per extraction. I billed a flat per-document rate and kept the spread.
- **Calendly, Slack, Gmail, Stripe** as the common connectors.

I deliberately avoided building custom code for clients. The moment you hand over a Python script, you become their IT department forever. Visual workflow tools transfer ownership cleanly.

## How I Found Clients

No ads, no cold email blasts. Three channels worked:

1. **Local business owners in Facebook groups and community Slack/Discord servers.** Not "I do automation" posts — I'd answer specific questions. Someone asks "how do I stop manually entering leads?" I'd reply with a 3-sentence explanation and "happy to show you how I'd set it up." That converted better than any landing page.

2. **Upwork, but only for fixed-price jobs under $500.** I filtered for posts mentioning Zapier, Make, or "connecting apps." Bidding on vague "automate my business" posts wasted hours. Specificity in the job posting predicted a client who actually knew what they wanted.

3. **Referrals from existing clients after I asked.** I added one line to my final delivery email: "If this saved you time, do you know one other business owner who deals with the same problem?" Roughly one in four clients sent someone. My best single month came from a real estate broker who referred three other brokers.

## Pricing and the Honest Math

I charged flat project fees, never hourly. Clients hate hourly for this work because they can't predict the bill, and I hate it because I got faster at the same task over time — hourly punishes skill.

Rough numbers from my second year:
- 3–4 projects per month
- Average project: $500
- Plus ~$400/month recurring maintenance (retainers at $50–$100/client)
- Total: roughly $1,900–$2,400/month
- Time: 10–15 hours/week

Not life-changing money. But it was money for something I'd have done for free anyway, and it compounded: each workflow I built became a template I could reuse for the next client. By month 18, a lead-routing build took 45 minutes instead of 4 hours.

## The Limitation Nobody Talks About

Here's the honest trade-off: **you are selling a depreciating asset.** The tools change constantly. Make renamed itself and restructured pricing. Zapier's free tier shrank. A workflow I built in 2022 broke twice in 2024 because an API endpoint changed. Clients don't care whose fault it is — they call you.

That means your "passive" income isn't passive. Every client on retainer is a small liability: a future 3 a.m. "it stopped working" message. I capped myself at eight retainer clients specifically because beyond that, support ate the margin and my evenings.

The other trap: scope creep disguised as "just one more step." A client asks to add Slack notifications to an existing invoice workflow. Then a second approval path. Then a PDF export. Each is small; together they tripled my unpaid time on several projects before I learned to quote changes as separate mini-projects.

## What I'd Do Differently Starting Over

1. **Sell a productized package, not custom work.** "Lead Routing Setup — $450, delivered in 5 days, includes 30 days of fixes." Fixed scope. Easier to sell, easier to deliver, easier to template.

2. **Charge for maintenance from day one.** I used to include 90 days free. Bad idea. A $25/month "care plan" starting immediately filters out clients who will never pay for support and funds the time you'll inevitably spend fixing things.

3. **Pick one niche.** Real estate
