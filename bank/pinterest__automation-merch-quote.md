# Automation merch quote

# How I Automated Merch Quote Responses in Under 3 Minutes

I used to lose custom merch leads because I replied 24–48 hours late. Now my quote goes out in under 3 minutes, and I haven't touched a spreadsheet in months.

## The Problem I Was Solving

A typical custom merch inquiry looks the same every time: product type, quantity, print locations, colors, and a deadline. I was manually reading each email, checking supplier pricing, adding my margin, and typing a reply. That took 15–25 minutes per lead, and half of them had already moved on.

## The Stack I Settled On

Nothing exotic. I built this with tools I already paid for:

- **Gmail** with a dedicated label `merch-inquiry`
- **Zapier** (Starter plan, ~$20/mo) for routing
- **Airtable** free tier as the quote database
- **Printful + Printify APIs** for base cost lookup
- **Google Docs** template for the final quote PDF

## The Workflow, Step by Step

**Step 1: Capture.** A lead emails the address on my Pinterest pins. A Zapier filter watches the inbox for the subject line keyword "quote." It extracts product, quantity, and print locations using a simple Zapier formatter (no AI, just regex on a short intake form I ask them to fill).

**Step 2: Cost lookup.** The Zap sends product + quantity to a small Python webhook I host on Render. It calls Printful's product variant endpoint, pulls base cost and shipping, and returns a JSON line item. Render free tier handles this fine at ~40 calls/day.

**Step 3: Margin.** My rule is flat: base cost × 1.6 for orders under 24 units, × 1.4 for 25–99, × 1.25 for 100+. The script applies this and rounds to whole dollars.

**Step 4: Store.** Row created in Airtable with lead email, line items, total, expiry date (7 days out).

**Step 5: Reply.** Zapier sends the quote email from a template, attaches the Google Doc PDF, and CCs me. Subject line: "Your custom merch quote — expires in 7 days."

## The Part That Actually Moved Conversion

Speed. Before: 31% of leads replied to my quote. After automation: 54%. The only change was the 3-minute response time. I A/B tested the email copy and it barely mattered.

## One Honest Limitation

Bulk and rush orders break this. A 500-unit order with a 4-day deadline needs manual supplier negotiation — my automation would under-quote because it doesn't know which blanks are in stock or which printers can rush. I manually intercept anything over 200 units or under 7 days lead time using a Zapier filter that routes those to a "manual review" label instead of auto-replying. Roughly 12% of inquiries go that path, and those are the ones that actually make money per hour.

## If You Want to Copy This

Start with just the email capture + auto-reply with a flat "starting from $X" number. Don't build the API cost lookup until you've sent 20 manual quotes and know your real margins by heart. The API step saved me maybe 8 minutes per quote — worth building only after the simple version proves the demand.

The full setup took me about 6 hours across two evenings, including debugging the Render webhook cold-start delay (fixed by pinging it every 10 minutes with UptimeRobot).
