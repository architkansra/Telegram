# Automation merch quote

# Automating Merch Quotes: How I Cut Quote Time From 20 Minutes to 90 Seconds

I run a small custom merchandise shop. For two years, every quote was a manual chore: open a spreadsheet, look up blank cost, apply decoration cost, add shipping, add markup, format an email, send it. Twenty minutes per quote. Most leads never replied. I was spending eight hours a week on quotes nobody bought.

Then I automated the whole thing. Here's the exact setup.

## The Problem With Manual Quotes

The issue wasn't just time. Manual quotes introduced errors — I'd forget a setup fee, misread a blank cost, or send a price that was 15% too low. One bad quote on a 500-unit order can erase a month of profit.

Consistency matters more than speed. Speed just makes consistency possible.

## The Stack I Use

- **Google Sheets** as the price database (blank costs, decoration rates, shipping tiers)
- **Zapier** to connect the form to Sheets and back
- **Typeform** for the customer-facing quote request
- **Gmail** for delivery
- **PandaDoc** (optional) for formal proposals on large orders

Total monthly cost: roughly $45. Time saved: about 6 hours per week.

## Step-by-Step Build

### Step 1: Build the Price Matrix in Sheets

One sheet per decoration method. Columns:

| Blank Item | Supplier Cost | Decoration Cost | Setup Fee | Shipping (per unit) | Markup % | Final Quote |

I use `=IF` formulas to handle volume breaks. Example: 1–24 units at 40% markup, 25–99 at 35%, 100+ at 30%. The formula:

```
=ROUND((B2+C2+D2+E2)*(1+F2),2)
```

Where F2 pulls the markup percentage from a lookup table based on quantity.

I keep a separate tab for "specials" — items I'm running low on or want to push. Those override the standard matrix.

### Step 2: Create the Intake Form

Typeform with these fields:

1. Name and email
2. Product type (dropdown: tees, hats, mugs, totes, stickers)
3. Decoration method (screen print, embroidery, DTG, sublimation)
4. Quantity
5. Number of colors (for screen print)
6. Artwork status (have file / need design / not sure)
7. Turnaround needed (standard / rush)
8. Additional notes

Keep it under 8 fields. Every extra field drops completion rate by roughly 5–10%.

### Step 3: Connect With Zapier

Zap 1: New Typeform submission → Create row in Google Sheets (logging every request).

Zap 2: New Typeform submission → Lookup in Sheets → Send Gmail.

The lookup step uses the quantity and product type to find the right row in the price matrix, pull the final quote, and inject it into an email template.

### Step 4: The Email Template

Subject: Your quote for [quantity] [product] — [business name]

Body:

> Hi [name],
>
> Thanks for reaching out. Here's your quote:
>
> - Product: [product]
> - Quantity: [quantity]
> - Decoration: [method]
> - Unit price: $[unit price]
> - Total: $[total]
> - Turnaround: [standard/rush + days]
>
> This quote is valid for 14 days. To proceed, reply to this email or click here to pay a 50% deposit.
>
> [link to deposit invoice]
>
> Questions? Just reply.

I include the deposit link directly. Removing friction here doubled my conversion rate.

### Step 5: The Follow-Up Sequence

Zap 3: If no reply in 3 days → send follow-up email #1 (gentle check-in).

Zap 4: If no reply in 7 days → send follow-up email #2 (social proof + deadline reminder).

Zap 5: If no reply in 14 days → mark as "cold" in Sheets, stop emailing.

I tested longer sequences. Three emails is the sweet spot. Four felt pushy and got spam complaints.

## Handling Edge Cases

**Rush orders:** I add a 25% rush fee automatically when "rush" is selected. The Sheets formula checks the turnaround field and multiplies accordingly.

**Complex art:** If "need design" is selected, I add a flat $75 design fee and note that final price may adjust after art review. I review those manually before sending.

**Large orders (500+):** Those bypass automation entirely. I get a Slack notification and handle personally. Margins on big orders are too important to trust a formula.

**International shipping:** I don't automate this. Too many variables. Those get a manual quote with a note that shipping is estimated.

## The Results

- Quote time: 20 minutes → 90 seconds (mostly just reviewing the auto-generated draft before sending)
- Weekly hours saved: ~6
- Quote accuracy: went from roughly 90% to effectively 100%
- Response rate: unchanged (automation didn't help here)
- Conversion rate: improved from ~12% to ~21% (faster response time was the driver)

## One Honest Limitation

The system breaks when my supplier changes pricing. I update the Sheets matrix manually, and if I forget, every quote for that product is wrong. I've been burned twice. Now I have a calendar reminder to check supplier price lists every 30 days. It's not perfect, but it catches most changes before they cost me money.

## What I'd Do Differently

I'd start with just the form and the email template. Skip Zapier for the first month and manually generate quotes from the form data. That way you validate the pricing matrix before automating. I rushed into full automation and had to rebuild the matrix three times because my initial markup percentages were too low.

Build the pricing logic first. Automate second.
