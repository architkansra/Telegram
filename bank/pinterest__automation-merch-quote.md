# Automation merch quote

# How I Automated Merchandise Quote Requests (And Cut My Sourcing Time to Under Four Hours)

I sell custom merchandise in small batches—t-shirts, tote bags, mugs—and for years the worst part of every new product was the quoting. I'd email fifteen suppliers, wait, compare PDFs with mismatched line items, and still miss the one vendor who could hit my target price. So I rebuilt the whole process around a simple rule: every quote request should be identical, trackable, and auto-organized.

Here is the exact system I use.

## The stack

- **Google Sheets** as the single source of truth for every SKU
- **Make (Integromat)** for the automation glue
- **Gmail + a dedicated "quotes@" address** for all inbound supplier replies
- **Loom** for a 90-second video walkthrough I attach to first-time suppliers
- **A standard RFQ PDF template** (built in Canva) with fixed fields: quantity tiers, fabric/print method, packaging, ship-to zip, target lead time

## Step 1 — Build one master sheet per campaign

Columns, in this order: `SKU`, `Product`, `Qty Tiers (100 / 500 / 1000)`, `Spec`, `Target Cost`, `Supplier`, `Date Sent`, `Quoted Unit Cost`, `MOQ`, `Lead Time`, `Status`.

Every row is one supplier–product pair. If I'm quoting three products across twelve suppliers, that's thirty-six rows. It looks tedious, but it's the only way the automation stays clean.

## Step 2 — One RFQ, three quantity tiers

I never ask for a single price. I ask for 100 / 500 / 1,000 units in the same email, because the price breaks are where suppliers actually compete. My target-cost column is usually set at 40% below retail, which forces me to reject quotes that look "fine" but eat margin.

## Step 3 — Automate the send with Make

My scenario triggers when a row's `Status` column changes to `Ready to Send`. Make then:

1. Reads the row (SKU, spec, quantities, ship-to zip)
2. Generates the RFQ PDF from my Canva template via the Canva API
3. Sends it from my `quotes@` Gmail with a subject line locked to `RFQ – [SKU] – [Qty] units – [Supplier Name]`
4. Logs the send timestamp back into the sheet
5. Creates a Gmail label per supplier so replies auto-sort

Total hands-on time per campaign: about twelve minutes of data entry. The rest is machine work.

## Step 4 — Capture replies without manual copy-paste

I use a Gmail filter: any reply to a thread whose subject contains `RFQ` gets forwarded to a Make webhook. Make parses the email body for numbers following the words "unit" or "per piece," writes them into the `Quoted Unit Cost` column, and flags the row `Needs Review`. I still open every quote myself—parsing isn't reliable on scanned PDFs—but I'm reviewing, not transcribing.

## Step 5 — The comparison view

A second tab groups rows by SKU and sorts by quoted unit cost, then MOQ, then lead time. I highlight the best landed cost (quote + estimated freight, which I calculate at $0.18/unit for domestic ground) and mark one winner per SKU. Decision time for a twelve-supplier, three-SKU campaign: roughly forty minutes instead of two full days.

## The numbers

- 36 RFQs sent in under 15 minutes
- Reply rate climbs from ~35% (cold, generic email) to ~60% when the RFQ arrives as a clean PDF with my Loom link
- Average sourcing cycle: 3.5 days, down from 9
- Cost of the stack: ~$14/month (Make Core + Canva Pro, already owned)

## The honest limitation

Automation buys speed, not negotiation. The system gets me comparable numbers fast, but the real margin is won in the follow-up call where I ask a supplier to drop MOQ by 20% or waive setup fees. No zap does that. I also learned the hard way to never let Make auto-accept a quote: one supplier's "per dozen" price got written into a "per unit" column and I almost ordered 1,000 shirts at 12× the real cost. Every parsed number gets a human eyeball before anything is approved.

If you run more than two merchandise campaigns a quarter, build this once and reuse the sheet forever. The template cost is sunk; the time savings compound.
