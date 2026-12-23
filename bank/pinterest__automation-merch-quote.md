# Automation merch quote

# How I Automated Merch Quotes So I Stopped Losing 40 Minutes Per Inquiry

When I started selling custom merchandise, every quote request was a small ritual. I'd open a spreadsheet, find the base cost for the blank, add the print method, factor in quantity tiers, calculate setup fees, then type it all into an email. Forty minutes later, the client sometimes ghosted. I was spending my evenings doing math for people who never replied.

So I built a quoting automator. It's not glamorous, but it changed my business.

## The Problem With Manual Quotes

My blanks came from three suppliers with different tier structures. Screen printing had setup fees per color. DTG had no setup but higher per-unit cost. Embroidery priced by stitch count. Mixing these meant I was constantly recalculating, and I made mistakes—twice quoting below cost on large orders. That second error cost me about $340 in margin.

## What I Built

I created a Google Sheet with named ranges and a simple Apps Script that generates a quote PDF. Here's the structure:

**Input tab:** Client name, product type, quantity, print method, number of colors, design complexity (simple/medium/complex), rush flag.

**Pricing logic:**
- Base blank cost from a supplier lookup table
- Print cost per unit from a method table
- Setup fee = colors × $25 (screen print only)
- Volume discount: 5% off at 50 units, 10% at 100, 15% at 250
- Rush multiplier: 1.35× if needed within 7 days
- Minimum order surcharge: $15 if under 12 units

The Apps Script takes these inputs, calculates totals, and emails a branded PDF with a "valid for 14 days" note.

## The Workflow Now

1. Lead fills out a Typeform with the same fields as my input tab
2. Zapier pushes the response into the Google Sheet
3. Apps Script triggers, generates the PDF quote
4. Quote lands in the client's inbox within 90 seconds

I review every quote before it sends—I just don't write them anymore. Review takes me about two minutes. That's the honest trade-off: I saved 38 minutes per quote but added a two-minute review step. I kept the review because the script once misclassified a 6-color design as 4-color and would have undercharged by $60. Automation is only as good as your input validation.

## Numbers That Mattered

Before automation: ~12 quotes per week, 8 hours total, conversion rate around 22%.

After: same 12 quotes, 45 minutes total, conversion rate 31%. I think the faster response time helped more than anything. People impulse-buy merch; waiting a day kills the mood.

## One Limitation

The system handles standard combinations well. It struggles with "weird" requests—mixed methods on one garment, all-over prints, or specialty blanks I don't carry. For those, I still quote manually. Maybe 2-3 per month.

If you're quoting merch by hand right now, start with just the spreadsheet and a PDF template. Automate the delivery last. The math is the real time sink.
