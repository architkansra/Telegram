# Automation merch quote

# How I Automated Merch Quotes So I Stop Losing Orders to Slow Replies

I used to quote custom merch orders by hand. A customer would ask for 50 hoodies with a front print and back print, and I'd sit there calculating unit cost, decoration fees, shipping, and a margin. By the time I replied, they'd already gone to a competitor who answered in ten minutes.

That frustration is what pushed me to build a quote automation. Here's exactly what I did, what it cost, and where it still breaks.

## The Setup

My stack is boring on purpose:

- **Google Sheets** as the pricing database (unit costs by garment, size tier, print location, quantity breaks)
- **Zapier** connecting the form to the sheet
- **Typeform** as the intake form customers actually fill out
- **PandaDoc** to send the final quote as a branded PDF

Total monthly cost: about $47. Typeform $25, Zapier $19.99, PandaDoc free tier. Sheets is free.

## The Pricing Sheet Logic

I built one tab called `Pricing_Matrix` with these columns:

| Garment | Base Unit Cost | Print Front | Print Back | Size XL+ Surcharge | Qty Tier |

Quantity tiers are: 1–24, 25–49, 50–99, 100+. Each tier has its own unit price baked in from my supplier's actual rate card. I update the supplier column quarterly by hand — that part I kept manual on purpose.

A second tab, `Quote_Calculator`, uses `SUMPRODUCT` and `VLOOKUP` to take inputs (garment, quantity, print locations, sizes) and output a final number with my margin applied. Margin is a single cell I can change globally. I set it at 2.4x cost, which after testing landed me at roughly 38% gross margin on average orders.

## The Automation Flow

1. Customer fills out the Typeform. Questions are dropdowns only — no free text for garment type or quantity. This is critical. Free text breaks everything downstream.
2. Zapier catches the submission and creates a new row in `Quote_Calculator` with the inputs mapped to the right cells.
3. A Google Sheets formula calculates the total instantly.
4. Zapier reads the calculated total and passes it to PandaDoc along with customer name, email, garment, and quantity.
5. PandaDoc generates the quote PDF using a template I designed once, and emails it automatically.

From form submission to quote in inbox: about 90 seconds.

## The Honest Limitation

Here's the trade-off I still live with. The system cannot handle "what if" questions well. A customer who emails "can we do 30 hoodies but 10 in black and 20 in navy, with different print sizes on each?" breaks the form logic entirely. I still answer those manually, and they take me about 15 minutes each. I accept that because complex orders like that are maybe 8% of my volume and they're usually higher value, so the manual touch is worth it.

I also learned the hard way that I need to cap order size in the form at 500 units. Above that, my supplier pricing changes and the sheet gives wrong numbers. I added a form rule: anything over 500 triggers a "we'll get back to you within one business day" message instead of an auto-quote.

## Results

Before automation: average quote turnaround was 4–6 hours, and I was losing about 30% of inbound inquiries to slow response.

After: 90 seconds, and my close rate on quoted orders went from roughly 22% to 41%. I'm not claiming automation caused all of that — I also tightened my pricing around the same time — but the speed change alone made a visible difference in replies like "wow, fast quote."

## What I'd Do Differently

I'd start with a simpler tool. I built the Zapier flow first and only later realized I could have done most of this with **Make** (formerly Integromat) for about half the cost. If I were starting over today, I'd price out Make before defaulting to Zapier. The learning curve is steeper but the savings matter at volume.

Also: I'd add a "request revision" button in the quote email from day one. Customers always want to tweak quantity, and having them re-fill the entire form creates friction. PandaDoc's revision workflow handles this, but I only enabled it after three months of customers replying "can I change this to 60?"

## Bottom Line

If you're quoting merch by hand and losing orders to speed, a sheet-plus-form-plus-doc automation gets you 90% of the way there for under $50 a month. The remaining 10% — complex multi-variant orders — you'll still do by hand. That's a fine trade. Just don't pretend the automation handles everything, because it doesn't, and customers will notice when it gives them a wrong number.
