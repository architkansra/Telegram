# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

I didn't set out to build a portfolio of automation income streams. I started with a single Python script that saved me four hours a week at my day job, and the rest compounded from there.

## The First One: Lead Enrichment for Agencies

**What it does:** Takes a CSV of company domains, returns verified decision-maker emails, LinkedIn profiles, and company revenue data.

**Stack:** Python, Apollo API, Hunter.io, Clearbit enrichment, hosted on Railway ($5/month).

**Revenue path:** Started charging $297/month for 5,000 lookups. Three agencies signed up in month two. Now at $1,800 MRR with five clients.

**The real work:** Not the code. The code is 200 lines. The work is handling bounce rates, API rate limits, and the client who uploads 50,000 rows at once and wonders why it times out. I added a queue worker with Redis and a simple dashboard so they can track progress. That dashboard took a weekend and cut support emails by 80%.

**Numbers that matter:**
- Cost per 1,000 enrichments: $0.42 (Apollo + Hunter blended)
- Client churn: 12% annually
- Time to maintain: 2 hours/month

## The Second: Etsy Listing Generator for Print-on-Demand Sellers

**What it does:** Sellers upload a design + target keywords. The system generates 50 SEO-optimized listings with titles, tags, descriptions, and mockup images across multiple POD platforms.

**Stack:** Node.js, OpenAI GPT-4o for copy, Printful/Printify APIs, Cloudinary for image composition, Stripe for billing, hosted on Fly.io.

**Revenue path:** $47/month for 200 listings. 87 active subscribers. $4,089 MRR.

**The trap I fell into:** I originally charged per listing ($0.25 each). Sellers with 500 designs loved it. Sellers with 5 designs hated it. Switched to tiered subscriptions. Revenue doubled in 60 days.

**The limitation nobody talks about:** Etsy's API rate limits are brutal. 10 requests/second per app, shared across all users. I built a distributed queue with exponential backoff and a priority lane for paying customers. Still hits the ceiling during Q4. I lose ~3% of potential listings in November-December. That's the trade-off: either build for peak and overpay 11 months a year, or accept seasonal degradation.

## The Third: Invoice Reconciliation for Freelance Devs

**What it does:** Connects to Upwork, Toggl, and Stripe. Matches hours logged to invoices sent to payments received. Flags discrepancies automatically.

**Stack:** Go, PostgreSQL, OAuth flows for three platforms, hosted on a $12 DigitalOcean droplet.

**Revenue path:** One-time $197 license. 234 sales in 18 months. No recurring revenue, but zero churn and near-zero support.

**Why I built it this way:** I didn't want another subscription to manage. Freelancers hate subscriptions. They'll pay once for a tool that saves them tax-season panic.

**The honest trade-off:** No recurring revenue means I have to keep selling. SEO brings ~15 sales/month organically. If I stop writing blog posts about freelance finances, sales drop to 3/month within 60 days. I've accepted this as marketing overhead: 4 hours/month writing = $3,000 revenue.

---

## What I'd Do Differently

**Don't build for imaginary scale.** My first version of the lead enrichment tool used Kubernetes "because it's best practice." Ran me $180/month for three clients. Moved to Railway, cut costs 97%, zero downtime in 14 months.

**Charge more, sooner.** The Etsy tool launched at $19/month. Raised to $47. Zero cancellations. I left $2,400/year on the table for six months because I was afraid of "pricing out beginners." Beginners don't pay for automation tools. Professionals do.

**Document the API quirks in a Notion page, not your head.** Hunter.io changes their response format every 8-10 months. Apollo deprecates endpoints with 30 days notice. When (not if) something breaks, you'll be debugging at 11 PM. Write the runbook now.

---

## The Stack That Actually Matters

| Component | Tool | Monthly Cost |
|-----------|------|--------------|
| Hosting | Railway / Fly.io / DO | $17 |
| Databases | PostgreSQL (managed) | $15 |
| Queues | Redis (Upstash) | $0-5 |
| Monitoring | UptimeRobot + Sentry free tier | $0 |
| Email | Resend | $0-20 |
| Payments | Stripe | 2.9% + 30¢ |

Total infrastructure: ~$60/month across all three products.

---

## One Question Before You Start

**Can you sell it manually first?**

I don't mean "validate with a landing page." I mean: can you find three people, show them a Google Sheet version of the output, and get them to Venmo you $100 for a month of access?

If no, the automation doesn't matter. You have a product problem, not a technical one.

I learned this after building a Shopify inventory sync tool that zero store owners wanted. Two months of Go code, deleted in an afternoon. The Google Sheet prototype would have taken four hours.

---

## Current Status

Three products. $7,500 MRR combined. ~10 hours/month maintenance. One part-time contractor for support ($800/month).

The mortgage is covered. The day job is optional.

But I still write the blog posts. Because when the SEO traffic dips, so does the one-time license revenue. That's the trade-off I chose. Yours will be different.
