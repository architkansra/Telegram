# Automation merch quote

# How I Automated Merch Quotes and Cut Turnaround Time in Half

The biggest time sink in my merch operation wasn't printing or fulfillment. It was the back-and-forth of quoting. A customer would message me asking for "50 hoodies with a 2-color front print," and I'd spend fifteen minutes pulling up supplier pricing, calculating margins, factoring in shipping tiers, typing up a clean response, and sending it back. Multiply that by twelve inquiries a day and I was losing three hours to arithmetic and email.

I fixed it by building a quote calculator that pulls pricing automatically. Here's the exact setup.

## The Problem With Manual Quotes

Manual quoting has three failure points:

1. **Inconsistent margins.** I'd quote 40% on one order and 35% on another because I was doing mental math under pressure.
2. **Slow response time.** Customers shopping for merch often message three vendors. The first quote back usually wins.
3. **Typo risk.** Transposing a digit on a $400 order is expensive.

## The Tool Stack I Landed On

After testing five approaches, I settled on this combination:

- **Google Sheets** as the pricing database (one tab per supplier)
- **Make.com** for the automation logic
- **Stripe Payment Links** for the actual charge
- **Gmail** for delivery

Total monthly cost: $12 for Make.com's starter plan. Everything else is free.

## Building the Quote Calculator

### Step 1: Structure the pricing sheet

I created a Google Sheet with these columns:

| Column | Purpose |
|---|---|
| SKU | Internal identifier |
| Product | Hoodie, Tee, Tote, etc. |
| Supplier | Gildan, Bella+Canvas, etc. |
| Base cost (1-24) | Unit price at low volume |
| Base cost (25-74) | Tier pricing |
| Base cost (75-149) | Tier pricing |
| Base cost (150+) | Tier pricing |
| Print location | Front, back, sleeve |
| Print colors | 1, 2, 3, 4+ |
| Print cost | Per unit |
| Shipping zone | Domestic, EU, etc. |

I add a row for every product variation. Yes, this takes a weekend to set up the first time. It's worth it.

### Step 2: Build the Make scenario

The scenario triggers when a form submission comes in. I use a simple Google Form embedded on my site with fields:

- Name
- Email
- Product type (dropdown)
- Quantity
- Print locations (checkboxes)
- Number of colors (dropdown)
- Shipping country

Make receives this, searches the pricing sheet for matching rows, calculates the total, applies my margin multiplier (1.42), and generates a quote.

### Step 3: The calculation logic

Here's the formula I use inside Make:

```
Total = (Base Cost × Quantity) + (Print Cost × Quantity) + Shipping
Quote = Total × 1.42
```

I hardcode the 1.42 multiplier. It gives me a 29.6% margin after payment processing fees. Your number will differ based on your overhead.

### Step 4: Auto-generate the quote document

Make creates a Google Doc from a template using the calculated numbers, converts it to PDF, and attaches it to an email sent via Gmail. The email goes out within 90 seconds of form submission.

The template includes:
- Itemized breakdown
- Total with and without shipping
- Payment link (Stripe)
- 14-day validity note
- My contact info

### Step 5: Payment link automation

For orders under $500, I send a Stripe Payment Link automatically. For orders over $500, the email routes to me for manual review before sending the link. This was the one guardrail I kept manual because large orders often need custom terms.

## Results After 60 Days

- Quote turnaround: from ~15 minutes to under 2 minutes
- Margin consistency: within 0.3% across all quotes
- Inquiry-to-order conversion: up roughly 22%
- My daily admin time: down from 3 hours to 40 minutes

The conversion bump surprised me. I expected speed to help, but the bigger factor was that quotes looked professional and consistent every time. Customers trust a clean PDF more than a typed email.

## The Honest Trade-Off

The limitation: this system is rigid. If a customer asks for something outside the form's dropdowns — "can you do foil printing on the sleeves?" — the automation can't handle it. Those inquiries still come to me manually, and they always will. I estimate about 15% of orders need human judgment.

Also, the pricing sheet is only as good as my maintenance of it. When a supplier raises prices, I have to update the sheet before the next quote goes out wrong. I set a monthly calendar reminder to audit it, and I've been burned once by forgetting. That one quote cost me $80 in margin.

## If You Want to Copy This

Start small. Build the form and the pricing sheet first. Test the calculation by hand on ten sample orders before connecting Make. The most common mistake I see is people automating bad math — if your manual process is inconsistent, automating it just makes the inconsistency faster.

Get the human version working first. Then automate the boring parts.

---

*Pin this for later reference. Updated periodically as the workflow evolves.*
