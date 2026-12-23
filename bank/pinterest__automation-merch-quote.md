# Automation merch quote

# Automating Merch Quotes: Cut Response Time From Hours to Minutes

When a customer asks "how much for 50 embroidered hats?" I used to drop everything, open my spreadsheet, run the math, and fire off an email. Average turnaround: about four hours. Half the time the lead went cold. So I built a quoting bot that handles the standard stuff while I sleep.

## What I Actually Automated

Not the whole business. Just the first reply. The bot collects the inputs I'd ask anyway — quantity, product type, decoration method, colors — runs my cost formula, and sends back a range, not a final price.

Inputs the form captures:
- Product type (hat, tee, tote, sticker)
- Quantity
- Decoration method (embroidery, screen print, DTF, vinyl)
- Number of ink/thread colors
- Ship destination ZIP

The formula I encode is dead simple:

```
unit_cost = base_item + (color_surcharge × colors) + decoration_fee
quote = unit_cost × quantity × 1.6
```

That 1.6 is my margin multiplier. Not glamorous, but consistent.

## The Stack

- **Form:** Tally (free tier, embeds anywhere)
- **Logic:** Make.com (3-step scenario: receive form → calculate → send email)
- **Delivery:** Gmail with a template that says "estimate, not final quote"
- **CRM log:** Airtable row created automatically so I have a record

Total cost: about $15/month. Setup took one weekend.

## The Honest Limitation

The bot can't judge weird requests. A customer asking for a left-chest monogram on a mesh trucker hat with a 3D puff logo? That needs human eyes. My form has a "something unusual" checkbox that routes those to my inbox instead of sending the auto-quote. About 15% of requests go that route, and that's where my actual value is — the bot buys me time for the hard ones.

## Three Rules I Follow

1. Always label it an estimate. Never "your quote is $X."
2. Include a follow-up question: "What's your deadline?" — captures urgency I'd otherwise miss.
3. Cap auto-quotes at 500 units. Anything bigger gets a manual response within 24 hours.

## Results After Three Months

- Response time: 4 hours → under 3 minutes
- Quote-to-order conversion: 22% → 31%
- Leads that ghosted: dropped noticeably (I didn't track precisely, but my inbox felt lighter)

The weird-request checkbox is the part most people skip. Don't. An auto-quote that's wrong is worse than a slow human one.
