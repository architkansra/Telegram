# Automation merch quote

# How I Automated Merch Quote Generation to 40 Seconds Flat

I run a small print-on-demand shop that sells to local sports teams and event organizers. For the first two years, every quote was a manual spreadsheet dance: measuring print areas, looking up tiered pricing, adding rush fees, typing up a PDF, emailing it. Each one took 12 to 18 minutes. Multiply by 15 quotes a week and that's four hours gone.

Last year I finally automated the quoting pipeline. Here's the exact system.

## What the automation actually does

A Google Form collects the variables: item type (t-shirt, hoodie, cap), quantity, number of print locations, print method (DTG, screen print, embroidery), and turnaround (standard or rush). On submit, a Make.com scenario fires.

Make pulls tiered unit pricing from a Google Sheet lookup table, applies a quantity discount ladder, adds a rush multiplier (1.25x for under-7-day turnaround), calculates shipping from a flat-rate table by zone, and generates a formatted PDF quote via PandaDoc. The PDF lands in my inbox and the customer's email within 40 seconds.

## The stack and costs

- Google Forms + Sheets: free
- Make.com: $9/month for 10,000 operations
- PandaDoc: $19/month for 100 documents
- Custom domain email: $6/month

Total: $34/month. At 60 quotes monthly, that's 57 cents per quote versus roughly $4 in labor at $15/hour.

## The part that took longest to get right

The pricing lookup. Screen printing has a setup fee that's amortized across quantity, so the per-unit cost drops nonlinearly. I built a tier table with breakpoints at 12, 24, 48, 72, 144, and 288 units, then used Make's formula module to interpolate between breakpoints. The first version just used IF statements and produced wildly wrong quotes at 36 units. The interpolation took a weekend to debug.

## One honest limitation

The system cannot handle custom artwork complexity. A quote for a 6-color full-front print with metallic ink still needs me to price it manually because the variable isn't just colors — it's registration difficulty and ink coverage. I flag those in the form with a checkbox that routes to a manual review queue. About 15% of quotes fall through to me.

## What I'd do differently

Start with a simpler tier structure. I over-engineered the interpolation when a stepped lookup would have covered 90% of cases. Also, I'd add a "quote accepted" webhook to auto-create a draft order in my fulfillment system — right now that's still a manual copy-paste.
