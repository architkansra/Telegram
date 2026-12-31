# Automation merch quote

# Crafting Evergreen Merch Quotes: A Hands-On Guide to Automated Design

When I design merch quotes for my automated print-on-demand business, I start with a simple truth: the quote must work without me. My system runs on three non-negotiable rules that stay relevant whether you're reading this in 2024 or 2027.

First, I lock the dimensions to 1080x1080 pixels in Canva. This size fits every major product type — from phone cases to tote bags — without cropping. I build a single master template with bold, sans-serif fonts (Montserrat Bold) that stays readable even when shrunk to 2 inches wide. No fancy effects; just high-contrast black text on white since my print partner requires CMYK-safe colors.

Second, I enforce a strict 24-word limit. My Google Sheets spreadsheet calculates this automatically using the formula: `=LEN(A2)-LEN(SUBSTITUTE(A2," ",""))+1`. I feed it keywords from a curated list of 500 phrases like "build," "grind," "rise," and "claim." For example, "Hustle Hard, Build Strong" becomes "Hustle Hard, Build Strong" (4 words) — perfect for a mug design. The sheet auto-generates 10 variations per keyword using CONCATENATE functions.

Third, I connect everything via Zapier. When a new keyword hits my sheet, it triggers a Canva API call to create the design. I’ve run this for 18 months straight with zero manual intervention. My bestseller? "Grind Daily, Win Weekly" on 15,000+ phone cases — proven by consistent sales velocity.

The honest trade-off: automation can't replicate the pause for breath in human-written phrases. I still manually tweak 1 in 10 quotes to fix awkward rhythms — like changing "Work Harder Get Paid" to "Work Hard, Get Paid" for smoother cadence. It adds 5 minutes per design but prevents customer returns.

This system scales because it strips quotes to their skeletal core. No seasonal trends, no viral hooks — just timeless verbs and nouns that sell while you sleep. The moment you overcomplicate the wording, the automation breaks. Keep it lean, keep it measurable, and let the numbers do the talking.
