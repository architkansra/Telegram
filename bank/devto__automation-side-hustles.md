# Automation side hustles

# Three Automation Side Hustles That Actually Paid My Rent (And One That Didn't)

I've built five automation side projects over the last few years. Three generated consistent income. One was a complete waste of time. One barely broke even. Here's the honest breakdown.

## The Winner: PDF Form Filling for Insurance Adjusters

**Monthly revenue:** $2,800–$3,400  
**Time investment after setup:** 3–4 hours/month  
**Stack:** Python, pdfplumber, openpyxl, hosted on a $5 DigitalOcean droplet

Insurance adjusters receive hundreds of claim forms weekly—PDFs with 40+ fields each. They were copy-pasting data from Excel exports into these forms manually. I built a script that reads their standardized Excel export, maps columns to PDF form fields, and outputs filled PDFs in batches.

The key insight: their export format never changed. Same column order, same field names. I charged $0.15 per form, they processed ~2,000 forms monthly. The script runs via cron every morning at 6 AM.

**What made it stick:** Recurring revenue from a boring, high-volume task that nobody wants to do. The adjuster firm has zero incentive to build this internally—their IT backlog is years long.

**The catch:** If their vendor changes the export format (happened once in three years), I have 24 hours to fix it before they miss their daily filing deadline. That's the SLA I agreed to.

---

## The Steady One: Etsy Listing Generator for Print-on-Demand Sellers

**Monthly revenue:** $1,200–$1,600  
**Time investment after setup:** 6–8 hours/month  
**Stack:** Node.js, Sharp for image processing, Etsy API v3, PostgreSQL on Railway ($20/month)

Print-on-demand sellers need 50+ listing variations per design (sizes, colors, mockups). They were doing this manually in Canva. I built a tool that takes one design file, generates all required mockups across 12 products × 5 sizes × 3 colors, writes SEO-optimized titles/tags from a keyword database, and pushes draft listings via the Etsy API.

I charge $29/month per shop. Current client count: 47 shops.

**What made it stick:** High switching cost. Once a seller has 500+ listings generated through my tool, moving away means redoing all that work. Churn is under 3%.

**The catch:** Etsy's API rate limits are brutal—100 requests per minute per IP. I spent three weeks building a queue system with exponential backoff and distributed workers across three VPS instances. That infrastructure cost eats ~15% of revenue.

---

## The Break-Even: Shopify Order Sync for Dropshippers

**Monthly revenue:** $400–$600  
**Time investment after setup:** 10–15 hours/month  
**Stack:** Python, FastAPI, Redis, Celery, hosted on Fly.io

Dropshippers with 5+ suppliers needed orders routed automatically: split line items by supplier, convert to each supplier's CSV format, email/FTP/SFTP the file, track fulfillment, update tracking numbers back to Shopify.

Sounded great. Reality: every supplier has a different CSV schema, different FTP credentials, different cutoff times, different error handling. I spent more time maintaining supplier-specific edge cases than building features.

**Why I keep it running:** One client pays $300/month and refers new stores. The other three clients cover infrastructure costs. It's a loss leader for referrals.

**The honest trade-off:** This taught me to say no to "just one more integration" requests. Every new supplier adds 40 hours of custom mapping work that never gets reused.

---

## The Failure: Twitter/X DM Lead Gen Bot

**Revenue:** $0  
**Time invested:** 120 hours over 6 weeks  
**Stack:** TypeScript, Puppeteer, Supabase

The idea: monitor tweets matching keywords, find users who match ICP criteria, send personalized DMs at scale. Built the scraper, the lead scoring, the DM templates, the rotation logic for 20 accounts.

What killed it: Platform enforcement. Within three weeks, 17 of 20 accounts were suspended. The remaining three got rate-limited to 5 DMs/day. Twitter's spam detection catches automation patterns I couldn't replicate manually.

**Lesson learned:** Never build a business on a platform that actively fights your core value prop. The API terms changed two weeks after I launched—coincidence or not, the timing was fatal.

---

## What I'd Do Differently

If I started over, I'd filter every idea through three questions:

1. **Does the client have budget authority?** The insurance adjuster firm had a department budget. The Etsy sellers pay from personal revenue. The dropshippers needed owner approval for every $50/month tool.
2. **Is the data source stable?** Excel exports from a 15-year-old claims system? Stable. Etsy's API? Stable enough. Supplier CSV formats? Chaos. Twitter's DOM? Actively hostile.
3. **Can I charge per outcome, not per seat?** Per-form pricing scales with their volume. Per-shop pricing scales with their catalog. Per-seat pricing caps my upside.

---

## The Stack I Actually Use Now

| Component | Choice | Why |
|-----------|--------|-----|
| Compute | Fly.io / Railway | Deploy in 2 minutes, autoscale, predictable pricing |
| Queue | Redis + BullMQ | Handles 10k jobs/day on $5/month Redis |
| Database | PostgreSQL | JSONB for flexible schemas, reliable, cheap |
| Monitoring | Uptime Kuma + custom /health endpoints | Self-hosted, free, catches 90% of issues |
| Billing | Stripe Billing Portal | Handles proration, cancellations, invoices automatically |

---

## One Rule I Won't Break

I don't take on projects where the client says "we just need a simple script." That phrase has cost me 400+ hours of scope creep. Now I send a fixed-scope proposal with a clear definition of done, or I pass.

The three working hustles all started with a written scope document. The two that failed didn't.

---

*Currently running the first two. The third is in maintenance mode. The fourth is archived. If you're building automation for B2B workflows—especially document processing or marketplace operations—feel free to reach out. I'm always looking for the next stable, boring, high-volume problem.*
