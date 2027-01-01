# Automation merch quote

# How I Automate Merch Quote Generation for My Pinterest Design Pins

I run a small print‑on‑demand shop that feeds designs straight from Pinterest into a fulfillment pipeline. The bottleneck used to be the quote step — every new pin meant manually pulling product specs, calculating base cost, adding markup, and sending the number back to the design board. After a few weeks of copy‑pasting spreadsheets I built a hands‑off flow that now spits out a ready‑to‑publish quote in under 30 seconds.

## The Tool Stack

| Tool | Role | Why I Chose It |
|------|------|----------------|
| **Airtable** | Master database for designs, product variants, and pricing rules | Grid view lets me see 200+ active pins at a glance; linked records keep SKU‑to‑design mapping tidy |
| **Make (formerly Integromat)** | Orchestration engine | Visual scenario builder handles conditional logic (e.g., “if garment type = hoodie then add $3.50”) without writing code |
| **Printful API** | Real‑time base‑cost lookup | Returns current fabric, size, and print‑area pricing for every variant I sell |
| **Google Sheets** | Temporary staging for the final quote sheet | Easy to share with my VA for a quick sanity check before publishing |
| **Zapier** (fallback) | Simple one‑off pushes when Make hits rate limits | 5‑step Zap covers the same path; kept as a safety net |

All of these services have free tiers that cover my volume (≈ 200 quotes/month). The only paid piece is the Printful “Partner” plan for unlimited API calls.

## End‑to‑End Workflow (5 Steps)

1. **Pin → Airtable**  
   A Pinterest “Save” trigger (via Make’s Pinterest module) creates a new record in the *Designs* table. Fields captured: Pin URL, image hash, board name, and a default product tag (e.g., “tee‑black‑M”).

2. **Variant Resolution**  
   A lookup in the *Products* table matches the tag to a Printful variant ID. If the tag is ambiguous, the scenario flags the record for manual review (≈ 2 % of runs).

3. **Cost Pull**  
   Make calls `GET /catalog/variant/{variant_id}` on Printful. The response includes `base_price`, `currency`, and `shipping_estimate`. I store these three numbers back on the Airtable record.

4. **Markup Calculation**  
   A formula field in Airtable applies my pricing rule:  
   `quote = base_price * 1.45 + shipping_estimate`  
   The 45 % markup covers platform fees, ad spend buffer, and profit. The result rounds to the nearest $0.25.

5. **Publish‑Ready Sheet**  
   The final record is pushed to a Google Sheet tab called *Quotes‑Ready*. Columns: Design ID, Pin URL, Product Title, Variant, Quote, Status. My VA filters on “Status = Ready” and copies the numbers into the Pinterest pin description template.

The whole scenario runs in ~ 12 seconds per record. On a busy day I see 30–40 pins land in Airtable, and the sheet updates automatically while I’m still editing the next batch of graphics.

## Numbers That Matter

- **Average time saved:** 14 minutes per quote (manual vs. automated)  
- **Monthly volume:** 180–220 quotes processed without human touch  
- **Error rate:** 1.8 % (mostly mismatched variant tags)  
- **API cost:** $0.00 on Printful free tier; Make runs on the free plan (10 k operations/month)  
- **Revenue impact:** 12 % lift in pin‑to‑sale conversion after quotes became instantly visible

## One Honest Trade‑off

The automation assumes a static markup rule. When I run a limited‑time promotion (e.g., “15 % off all hoodies”), I have to pause the scenario, adjust the formula in Airtable, and restart it. That manual toggle adds ~ 5 minutes of overhead per campaign. I’ve considered moving the markup into a separate *Promotions* table with start/end flags, but the extra complexity hasn’t justified the effort for my current volume.

## Closing Thoughts

Automating the quote step turned a repetitive spreadsheet chore into a reliable data pipe. The stack is modest, the learning curve is low, and the payoff shows up every time a new pin goes live with a price already baked in. If you’re pushing more than a handful of designs a week, the same pattern — trigger → lookup → API → formula → publish — will scale without adding headcount.
