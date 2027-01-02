# Automation merch quote

# How I Automated My Merch Quote Process (And Cut Response Time From 2 Hours to 4 Minutes)

I sell custom printed merchandise — shirts, mugs, tote bags — and the quoting step was eating my entire afternoon. A customer would email "how much for 50 hoodies with my logo?" and I'd spend 20 minutes digging up blank costs, printing fees, shipping tiers, then typing out a formatted reply. Multiply by 6 quotes a day and that's two hours gone.

Here's the system I built to automate it.

## The Stack (Total Cost: $31/month)

- **Google Sheets** as the pricing database (free)
- **Zapier** to connect intake form to sheet and email ($19.99/mo, free tier exists but limits are tight)
- **Typeform** for the customer-facing quote request ($25/mo, basic tier)
- **Gmail** with a saved template for the final send (free)
- **Pandadoc** for formal quotes above $500 ($12/mo starter)

## Step 1: Build the Pricing Matrix in Sheets

One sheet, five tabs. This took me about 3 hours to build and it's the part that matters most.

**Tab 1 — Blanks:** Product name, supplier, SKU, unit cost at 12/24/48/100 quantity tiers, and a notes column for minimums. I update this weekly (that's my honest trade-off — more on that below).

**Tab 2 — Print Methods:** Screen print, DTG, embroidery, sublimation. Each with setup fee, per-unit fee, and color-count brackets.

**Tab 3 — Shipping:** Zone-based rates I pulled from USPS and UPS published charts. Flat tiers: local, regional, national, international.

**Tab 4 — Margin Rules:** A simple lookup. Orders under $100 = 45% margin. $100–$500 = 38%. $500+ = 32%. I set these based on what my market bears, not what a guru told me.

**Tab 5 — Quote Log:** Every quote generated, with timestamp, customer email, items, total, and status (sent / won / lost). This is the tab that pays for itself — after 90 days I could see my win rate by product type.

## Step 2: The Intake Form

Typeform with 6 questions. No more, no less. I tested 11 questions first and abandonment was brutal — 68% of people bailed before finishing. At 6 questions I got 84% completion.

The six questions:
1. What are you ordering? (multi-select: shirts, hoodies, mugs, totes, other)
2. Quantity needed (dropdown: 12, 24, 48, 100, 250, 500+)
3. Print method (dropdown with a "not sure, recommend" option — about 30% pick this, and it's fine, I default to screen print for 24+)
4. Do you have artwork ready? (yes/no, with upload field if yes)
5. Shipping ZIP or country
6. Email

I embedded the form on my site and also linked it in my Instagram bio and email signature. The link in the signature alone generates about 40% of my quote requests — people reply to old threads asking "can you do X?" and instead of quoting, I send the form link.

## Step 3: The Zapier Chain

This is where the magic happens, and it's simpler than people think.

**Trigger:** New Typeform submission.

**Action 1:** Create a new row in the Quote Log tab with all form data.

**Action 2:** Lookup in the Blanks tab using product + quantity tier. Zapier's "Lookup" action finds the matching row.

**Action 3:** Lookup in Print Methods tab.

**Action 4:** Lookup in Shipping tab using ZIP prefix → zone.

**Action 5:** Calculate total. This was the fiddly part. Zapier's formatter can do basic math but I hit a wall with nested conditionals (margin tier logic). Solution: I wrote a tiny Google Sheets formula in a hidden column that computes everything — subtotal, margin applied, shipping, grand total — using the looked-up values Zapier pastes in. Total: one row, one formula. Clean.

**Action 6:** Send email via Gmail. Subject line: "Your quote for [Product] — [Quantity] units." Body uses a template with merge fields: line items, unit price, total, turnaround time (I hardcode 10 business days), and a "reply to accept" CTA.

**Action 7:** If total > $500, also create a Pandadoc quote with e-signature. This step only fires for larger orders.

## Step 4: The Follow-Up

Here's the part most people skip. Quotes die in inboxes. I added a second Zap:

**Trigger:** Quote Log row where status = "sent" and 3 days have passed with no status change.

**Action:** Send a follow-up email. Short. "Hey [name], just checking this didn't get buried. Happy to adjust quantity or method. Just reply."

I tested 3 days vs 5 days vs 7 days. Three days won by a wide margin — about 22% of stale quotes converted on the follow-up. At 7 days, conversion dropped to 9%. People move on fast.

## What I Got Wrong First

My first version of the pricing sheet had one margin for everything. I was losing money on small orders because setup fees weren't being amortized correctly, and I was overpricing large orders and losing them to competitors. Splitting into three margin tiers fixed both problems. My overall win rate went from 18% to 31% in the first month.

Also: I originally tried to automate artwork approval into the same flow. Bad idea. Artwork review needs human eyes — I caught a customer's low-res logo three times that would have printed terribly. Keep the quote automated, keep the art manual.

## The Honest Limitation

The pricing matrix needs manual updates. Blank costs change, shipping rates adjust, and my print vendor occasionally changes minimums. I spend about 45 minutes every Monday morning refreshing the Blanks and Shipping tabs. If I let it slide for two weeks, quotes go out wrong and I eat the difference or lose the customer. There's no fully hands-off version of this that stays accurate — anyone who tells you otherwise is selling a course
