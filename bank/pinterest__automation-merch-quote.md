# Automation merch quote

# How I Automated Merch Quotes and Stopped Losing Hours to Back-and-Forth Emails

Three years ago, quoting a custom merch order took me 45 minutes on average. Not because the math was hard — because every client wanted a slightly different configuration, and I was rebuilding the same spreadsheet from scratch each time.

I'm talking about the classic merch request: "We need 200 hoodies for our company retreat, 3 colors, embroidered logo, sizes S through 3XL, shipped to 4 offices." That one email used to generate six reply threads and a day of back-and-forth.

I fixed it with an automated quote system. Here's what I built and what actually worked.

## The Stack I Use

- **Airtable** — the quote engine and order database
- **Zapier** — connects the form to Airtable and triggers follow-up emails
- **Typeform** — the client-facing intake form
- **Stripe Payment Links** — deposit collection
- **Google Sheets** — cost matrix for blanks, printing methods, and freight

Total monthly cost: roughly $40. I'll get to whether it pays for itself.

## Step 1: Standardize the Input

The biggest mistake I made early on was letting clients describe what they wanted in free text. "Some hoodies, maybe 200ish, embroidery probably." That's not a quote request — it's a conversation starter.

I rebuilt my intake as a Typeform with forced choices:

- Product type (dropdown: tee, hoodie, hat, tote, mug)
- Blank brand (dropdown: Gildan, Bella+Canvas, Next Level, etc.)
- Decoration method (screen print, embroidery, DTG, sublimation)
- Number of print locations (1 to 4)
- Quantity (numeric, minimum 24)
- Size breakdown (checkbox grid)
- Ship-to zip code (for freight calc)

Clients who didn't want to fill out a form could still email me, but I'd send them the form link and tell them I needed it to generate pricing. Almost everyone completed it.

## Step 2: Build the Cost Matrix

This is the unglamorous part. I sat down with my supplier price sheets and built a Google Sheet with one row per product/brand combination. Columns:

- Base blank cost (per unit at each quantity tier: 24, 48, 72, 144)
- Decoration cost (per location, per color count)
- Setup fee (one-time, per location)
- Freight estimate (flat rate by zip zone, which I simplified to 6 zones)

The matrix has about 180 rows. It took me a weekend to build and I update it maybe twice a year when supplier prices change.

## Step 3: The Airtable Automation

In Airtable, I have a "Quotes" table. When a Typeform submission comes in via Zapier, it creates a new row with the client's choices. Then a formula field does the lookup into the cost matrix and calculates:

1. Blank cost at the right quantity tier
2. Decoration cost (setup + per-unit, multiplied by locations)
3. Freight
4. My markup (I use 40% on cost, which covers overhead and a margin I'm comfortable with)
5. Total quote
6. Per-unit price (total divided by quantity, which clients always ask for)

The quote generates automatically. No manual calculation. No spreadsheet errors.

## Step 4: The Follow-Up That Actually Closes Deals

Here's where most automated quote systems stop — and where I think the real leverage is.

When the quote generates, a second Zapier action fires: it creates a Stripe Payment Link for the deposit (I charge 50% upfront) and sends the client an email with:

- A clean PDF of the quote (Airtable's page designer)
- The Stripe link
- A 7-day validity window
- A one-line note: "Reply with any questions or reply 'approved' and I'll move it to production."

That "approved" keyword triggers another Zapier automation that creates a production task in my project tracker and notifies my supplier rep.

## What Actually Happened

Before automation, my close rate was about 35% and my average quote turnaround was 2 business days. After:

- Close rate: 52%
- Quote turnaround: under 10 minutes (most of that is the client filling out the form)
- Time spent quoting per week: from ~8 hours to under 1

The close rate improvement surprised me. I think it's because clients got a price while they were still in "buying mode" instead of waiting 48 hours and losing momentum.

## The Honest Limitation

The system breaks down on edge cases. If a client wants a custom color match, a specialty fabric, or a decoration method I don't have in the matrix (say, puff print or chenille patches), the automated quote is wrong or incomplete. I have a manual override — an "advanced quote" flag that routes to me instead of auto-calculating.

About 15% of requests hit this path. Those still take the old 45 minutes. But I'd rather spend that time on the complex, higher-margin orders than on the standard ones.

## One Thing I'd Do Differently

I initially set my markup at 50%. Too high. I was losing price-sensitive clients who were comparing me to big print shops. 40% turned out to be the sweet spot — competitive enough to win, high enough to cover the inevitable reprints and mistakes (which happen on roughly 1 in 30 orders).

If you're building something similar, start with your real cost floor, add your overhead, then test markup in 5% increments. Don't guess. Your suppliers' price breaks and your actual freight costs will surprise you.

---

*Questions about the setup? I've documented the Airtable schema and Typeform logic in a template — reach out and I'll share it.*
