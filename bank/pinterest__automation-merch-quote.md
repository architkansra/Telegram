# Automation merch quote

# How I Automated Merchandise Quote Requests (And Cut Response Time From Days to Hours)

When a client asked me to source 500 custom hoodies for a conference, I did what most people do: opened seven supplier tabs, filled out seven contact forms, and waited. Two suppliers responded in two days. Three never responded at all. One sent a quote that was 40% higher than a competitor I almost didn't reach.

That experience pushed me to build a small automation for merchandise quote requests. It's not flashy. It's a Zapier flow plus a Google Sheet plus a templated email. But it changed how I handle quote requests, and I've used it for over 200 projects since.

## The Problem With Manual Quote Collection

Manual quote collection has three failure modes that waste money:

**Supplier fatigue.** Filling out the same form fields (quantity, material, print method, ship-to address) seven times is tedious. By supplier four, I'd start abbreviating or skipping fields. Incomplete requests get deprioritized by suppliers.

**Inconsistent comparison.** One supplier quotes per-unit. Another quotes total. A third includes shipping in the line item, fourth adds it separately. Without a standardized response format, comparing quotes takes as long as collecting them.

**Lost responses.** A quote lands in an inbox buried under 80 other emails. By the time you find it, the price lock has expired.

## The System I Built

The core idea: send one structured request to multiple suppliers simultaneously, force responses into a single comparable format, and never let a quote expire silently.

### Step 1: The Request Intake Form

I built a Google Form with these fields:

- Product type (dropdown: hoodie, tee, mug, tote, cap, other)
- Quantity
- Color(s) requested
- Decoration method (screen print, embroidery, DTG, sublimation)
- Print locations (front, back, sleeve, etc.)
- Ship-to ZIP code
- Deadline date
- Budget range (optional)
- Artwork file link

This form lives on a bookmarked URL. When a new project comes in, I fill it once. The form writes to a Google Sheet row.

### Step 2: The Automated Email Blast

A Zapier trigger watches for new rows in that sheet. When a new row appears, Zapier sends an email to my supplier list (currently 9 suppliers) with the request details formatted identically.

The email template looks like this:

```
Subject: Quote Request — {product_type}, {quantity} units, {decoration_method}

Hi {supplier_name},

I'm requesting a quote with the following specs:

- Product: {product_type}
- Quantity: {quantity}
- Color(s): {colors}
- Decoration: {decoration_method}
- Print locations: {locations}
- Ship to: {zip_code}
- Deadline: {deadline}

Artwork reference: {artwork_link}

Please reply with:
1. Unit price (itemized by quantity tier if applicable)
2. Setup/plate fees
3. Shipping cost to {zip_code}
4. Lead time from approval to delivery
5. Minimum order quantity if different from requested

Thanks,
{my_name}
```

The "please reply with" section is the key. Suppliers still sometimes ignore it, but roughly 70% comply. The ones who don't get a single follow-up email with the same template.

### Step 3: Quote Collection and Comparison

Supplier responses land in a dedicated Gmail label ("Merch Quotes"). A second Zapier flow parses incoming emails with that label and extracts the price, lead time, and notes into a "Quotes" tab in the same Google Sheet.

I tried to fully automate the comparison. It didn't work well. Suppliers write prices in wildly different formats — "$4.20/ea at 500+" versus "500 pcs @ 4.20" versus just a number with no context. The parser catches about 60% correctly. The rest I fix manually in about two minutes per quote.

The comparison tab has conditional formatting: lowest unit price highlights green, shortest lead time highlights blue. I can see the trade-off instantly.

### Step 4: The Expiry Reminder

Quotes expire. Suppliers typically hold pricing for 10-14 days. A third Zapier flow checks the Quotes tab daily (via a scheduled Zap) and sends me a reminder when any quote is 8 days old. This prevents the "oh, that price expired, let me re-quote" problem that used to cost me 2-3 days on delayed decisions.

## What It Cost to Build

- Zapier: $20/month (I was already on the Starter plan)
- Google Workspace: already had it
- Time to build: about 6 hours across two evenings
- Time to maintain: roughly 30 minutes per month (updating supplier list, fixing parser edge cases)

## Results

Before automation: average time from client request to best-quote recommendation was 4-6 days. Now it's 1-2 days, mostly because I can send all requests in 90 seconds instead of 45 minutes, and responses come in parallel.

Cost savings are harder to quantify, but I've noticed that getting 6-7 quotes instead of 2-3 consistently surfaces a cheaper option. The spread between highest and lowest quote on identical specs averages around 25%.

## The Honest Limitation

The email parser is the weak link. It handles structured supplier responses well but chokes on freeform replies, attachments (PDF quotes), and anything where the supplier buried the price in a paragraph. I still manually enter about 40% of quotes. If I were starting over, I'd skip the parsing step entirely and just use a manual entry form with the same column structure. The automation would still save 80% of the value with half the complexity.

## What I'd Add Next

I haven't automated the actual purchase order or payment. That's a conscious choice — I want a human decision point before committing client money. The system ends at "here are your options, pick one." That boundary has prevented at least two mistakes where a supplier's lead time wouldn't have met the client's deadline.

If you're sourcing merch regularly, even a simpler version (Google Form → email template → spreadsheet) pays for itself in the first project. Start there. Add parsing later only if the manual entry actually bothers you.
