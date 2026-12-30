# Automation merch quote

# How I Automated Merch Quotes and Cut Response Time From Two Hours to Four Minutes

When I started selling custom merch through my small studio, the part that drained the most energy wasn't design or production—it was quoting. A single quote meant opening a spreadsheet, checking supplier price tiers, calculating shipping zones, adding margin, formatting an email, and waiting for the client to reply with revisions. Multiply that by a dozen inquiries a day and I was spending more time pricing than creating.

I'm going to walk through the exact system I built to automate merch quotes, the tools I used, the numbers it moved, and the one trade-off I'd warn anyone about before copying it.

## The Problem With Manual Merch Quotes

Manual quoting for custom merchandise has three predictable failure points:

1. **Inconsistency** — Different reps (or the same rep on different days) apply different margins. One quote at 40% margin, another at 28%. The client who got the lower price never comes back; the client who got the higher one leaves a review about overpricing.
2. **Speed** — A detailed quote with tiered pricing (e.g., 50 units vs. 200 units vs. 500 units) takes 15–30 minutes to assemble. By the time it's sent, the lead has already messaged two other vendors.
3. **Version drift** — Supplier base costs change. If the spreadsheet isn't updated, you're quoting 2023 prices in 2024 and eating the difference on every order.

The goal was simple: a buyer submits product type, quantity, and print method; the system returns a branded, tiered quote in under five minutes with zero human intervention.

## The Stack I Chose

I tested three approaches before landing on this one. The final stack costs roughly $47/month and consists of:

- **Typeform** (intake form, $25/month on Basic plan) — clean mobile experience, conditional logic for print methods
- **Zapier** (automation glue, $19.99/month, Starter tier) — connects form to spreadsheet to email
- **Google Sheets** (free) — the pricing engine, with tiered lookup formulas
- **Gmail/Google Workspace** ($6/month) — sends the quote from a branded address
- **Canva** (free tier) — generates a PDF attachment using a template with merge fields

No custom code. No database. No developer needed. Total build time was about six hours spread across a weekend.

## Step 1: Build the Pricing Engine in Google Sheets

The spreadsheet is the brain of the system. Three tabs:

**Tab 1: Supplier Costs**
Columns: Product ID, Product Name, Base Cost (50 units), Base Cost (200 units), Base Cost (500 units), Print Method, Print Cost Per Unit. Updated monthly by me manually (more on this later).

**Tab 2: Margin Rules**
Columns: Quantity Bracket, Margin Percentage. Example:
- 1–49 units: 55%
- 50–199 units: 45%
- 200–499 units: 38%
- 500+ units: 32%

**Tab 3: Quote Calculator (hidden from Zapier writes, read-only for formula lookups)**
This tab takes a product ID + quantity and returns a final per-unit price and total. The formula uses `VLOOKUP` against Tab 1 for base cost, `IFS` against Tab 2 for margin, and adds a flat $8 shipping estimate.

The key insight: **don't calculate margin as a flat dollar amount**. Percentage-based margins scale correctly across quantity tiers and keep you profitable on small orders where per-unit overhead is highest.

## Step 2: The Intake Form

The Typeform has five fields:

1. Name
2. Email
3. Product type (dropdown: T-shirt, Hoodie, Tote, Mug, Sticker Pack)
4. Quantity (number, minimum 10)
5. Print method (dropdown: Screen Print, DTG, Embroidery, Vinyl)

Conditional logic hides irrelevant options. If someone picks "Mug," the print method dropdown shows only "Sublimation" and "Vinyl." This prevents impossible combinations from reaching the pricing engine and producing garbage quotes.

I also added a hidden field capturing the timestamp—useful for tracking response-time metrics later.

## Step 3: The Zapier Workflow

Three Zaps, chained:

**Zap 1: Form Submission → Create Quote Row**
Trigger: New Typeform response.
Action: Create a new row in Google Sheets "Quote Log" tab with all form fields + a generated Quote ID (using Zapier's "Formatter" → "Numbers" → "Random Number" padded to 6 digits, e.g., Q-048291).

**Zap 2: Lookup Pricing → Populate Quote**
Trigger: New row in Quote Log.
Action 1: Google Sheets "Lookup Spreadsheet Row" — find the product in Tab 1 by Product ID.
Action 2: Google Sheets "Lookup Spreadsheet Row" — find the margin bracket in Tab 2.
Action 3: "Formatter" — calculate final price: `(Base Cost + Print Cost) × (1 + Margin) + Shipping`.
Action 4: Update the Quote Log row with calculated values.

**Zap 3: Send Quote Email**
Trigger: Row updated in Quote Log (filtered to only fire when "Status" column = "Ready").
Action 1: Gmail "Send Email" with the quote details.
Action 2: Canva "Create Design" using a template with merge fields (Quote ID, product, quantity, per-unit price, total, terms).
Action 3: Canva "Download" → attach PDF to a follow-up email.

The email itself is plain text, not HTML-heavy. Subject line: `Your merch quote — {Product} × {Quantity} (Quote #{ID})`. Body includes the tiered pricing (50/200/500 units) so the buyer can upsell themselves, plus a 48-hour validity window.

## The Numbers After 90 Days

- Average quote response time: **4 minutes** (down from ~2 hours manual)
- Quote-to-order conversion rate: **31%** (up from 19%)
- Time spent per week on quoting: **45 minutes** (down from ~12 hours)
- Error rate (wrong price sent): **0** (was ~3 per week before)

The conversion bump surprised me. I assumed speed wouldn't matter much for merch buyers. It turns out the 48-hour validity window combined with instant delivery creates urgency that manual quoting couldn't replicate.

## The One Trade-Off I'd Flag

Here's the honest limitation: **the system assumes your
