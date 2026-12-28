# Automation tips

# Automation Tips That Actually Pay

I run three small online products, and I only touch them when something breaks. The rest is handled by a chain of tools I set up once and rarely log into.

Here is the setup I use, with exact numbers.

**Step 1: Capture the sale.** I connect Gumroad to Make using a webhook. When a purchase completes, Make adds a row to a Google Sheet with the buyer's email, product name, and amount. Setup took me 14 minutes. I check that sheet once a week to spot failed payments.

**Step 2: Deliver the product.** The same Make scenario tags the buyer in ConvertKit. That tag starts a four-email sequence spaced two days apart. I wrote the sequence one time. It now runs for every new customer without me opening my inbox.

**Step 3: Filter the noise.** I built a Zapier step that only sends me a Slack notification when a sale exceeds $50. Before that filter, I got a ping for every $4 ebook. Now I get maybe two messages a month, and they are actually worth reading.

**Step 4: Keep the data clean.** Once a month, I export the Google Sheet to CSV and reconcile it against Stripe. It takes eight minutes. If I skip it, refunds and chargebacks pile up unnoticed.

The honest limitation: automation handles delivery, not trust. If the product disappoints, an automated email sequence just processes refunds faster. You still need something worth buying before you automate the sale.
