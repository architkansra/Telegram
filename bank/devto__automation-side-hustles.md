# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

I didn't set out to build a portfolio of automation income streams. I started with a single Python script that saved me four hours a week at my day job, and the rest compounded from there. Three years later, these three hustles cover my mortgage payment with about six hours of maintenance per month.

Here's exactly what they are, how they work, and what I'd do differently.

## Hustle 1: Etsy Shop Automation for Digital Planners

**Monthly revenue:** $1,200–$1,800  
**Time invested:** 2 hours/month maintenance  
**Stack:** Python, Pillow, Etsy API, GitHub Actions

A friend who sells digital planners on Etsy was manually creating 50+ variations of each planner—different color schemes, dated/undated, Monday-start vs Sunday-start, letter/A4/A5 sizes. She spent 15 hours per product launch just on file generation.

I wrote a Python script that takes a single master template (a layered PSD exported as PNGs) and generates every variant automatically. The script:
- Reads a JSON config defining all size/color/format combinations
- Uses Pillow to apply color overlays, swap dated pages, resize canvases
- Outputs organized folders ready for Etsy's bulk upload CSV
- Runs on GitHub Actions every Sunday night

She pays me $300/month for the pipeline plus $15 per new product template. I have four sellers on this now. The code is 400 lines total.

**The trade-off:** Every time Etsy changes their API or CSV format (happens roughly twice a year), I spend a Saturday debugging. I've learned to build defensive parsing and alert on failures, but it's never fully hands-off.

## Hustle 2: Lead Gen Scraper for Local Service Businesses

**Monthly revenue:** $2,100 (3 clients at $700/month)  
**Time invested:** 3 hours/month  
**Stack:** Node.js, Puppeteer, Google Sheets API, Twilio

Three local businesses—roofing, HVAC, and landscaping—pay me to scrape their competitors' Google Maps reviews for phone numbers, then auto-send a templated SMS offer. Sounds sketchy. It's not. They're requesting quotes from public review data where customers explicitly left contact info asking for callbacks.

The pipeline:
1. Puppeteer scrolls Maps reviews for target keywords ("need roof repair," "AC quote")
2. Regex extracts phone numbers from review text
3. Deduplicates against a PostgreSQL table of previously contacted numbers
4. Sends via Twilio with STOP compliance
5. Logs responses in Google Sheets for the business owner

Each client gets 200–400 leads/month. Conversion to booked jobs runs 8–12%. They'd pay double if I could scale it, but Maps rate-limits hard.

**The trade-off:** Twilio's 10DLC registration took six weeks and requires annual re-verification. One client got their number flagged for spam when they changed their message template without telling me. Now I control the template and they request changes through a form.

## Hustle 3: Amazon FBA Reimbursement Auditor

**Monthly revenue:** $900 (15% of recovered fees, averaged)  
**Time invested:** 1 hour/month  
**Stack:** Python, SP-API, PostgreSQL, AWS Lambda

FBA sellers lose money on damaged inventory, lost inbound shipments, and fee miscalculations. Amazon owes them money but won't auto-refund—you have to file cases with evidence. Most sellers don't have time.

My auditor:
- Pulls 90 days of inventory events via SP-API
- Cross-references inbound shipment quantities vs. received quantities
- Flags fee discrepancies (dimension/weight errors, referral fee miscalculations)
- Generates pre-filled case templates with evidence JSON
- Seller clicks "submit" in Seller Central

I charge 15% of recovered amount, invoiced quarterly. Average seller recovers $2,000–$6,000/quarter. I have 12 active sellers.

**The trade-off:** SP-API throttling is brutal. I run Lambda functions with exponential backoff and still hit limits during peak seasons. I've considered moving to a dedicated EC2 instance with request queuing, but the $40/month isn't worth it for current volume.

## What I'd Do Differently

**Charge more, sooner.** I underpriced the Etsy pipeline at $150/month for the first year. When I raised it to $300, zero clients left. The lead gen started at $400/month; should have been $700.

**Build admin dashboards earlier.** For the first 18 months, every client request meant I ran a script manually or queried the database. A simple React admin panel (two weekends of work) eliminated 90% of support messages.

**Document the failure modes.** Each hustle has a `RUNBOOK.md` now: common errors, how to retry, who to contact at each platform. Six months ago I didn't have these. When the Etsy API deprecated an endpoint, I spent four hours figuring out what broke. Now it's a 15-minute fix.

## The Numbers Summary

| Hustle | Monthly Revenue | Monthly Hours | Stack Complexity |
|--------|----------------|---------------|------------------|
| Etsy Automation | $1,200–1,800 | 2 | Low |
| Lead Gen Scraper | $2,100 | 3 | Medium |
| FBA Auditor | $900 | 1 | High |
| **Total** | **$4,200–4,800** | **6** | — |

My mortgage is $3,100. The buffer covers taxes, tooling costs (Twilio, AWS, domains), and the occasional weekend fire drill.

## If You're Starting Now

Pick one platform you already understand. Don't learn Puppeteer *and* SP-API *and* the Etsy API simultaneously. I knew Python and AWS from my day job. The Etsy hustle started because I already had a seller friend with a painful manual process.

Automate something you've personally done manually at least five times. You'll know the edge cases, the data quirks, and—most importantly—whether anyone actually pays for the solution.

The best automation side hustle isn't the cleverest code. It's the one where the customer feels the pain acutely enough to hand you money before you've finished the README.
