# Automation merch quote

# Automating Merch Quotes Without Losing the Personal Touch

I run a small custom-merch shop, and for a long time quoting was the part of the job I dreaded most. A customer would DM asking for 36 screen-printed hoodies in two colors, and I'd spend twenty minutes cross-referencing blank costs, print locations, and shipping tiers before replying. Multiply that by fifteen inquiries a week and quoting alone ate half a day.

The fix wasn't a fancy app. It was a lightweight automation built from tools I already had.

## What I Actually Automated

I kept the quote *decision* human but automated everything around it: intake, pricing math, and delivery.

- **Intake form**: A Tally form embedded in my bio link collects item type, quantity, colors, print method, and deadline. Required fields only—no open-ended "tell me about your project" boxes.
- **Pricing sheet**: A Google Sheet with cost columns for blanks, decoration, and freight, plus a margin multiplier I can adjust per job (1.6x standard, 1.35x for nonprofits, 2.0x rush).
- **Automation glue**: Zapier watches new form submissions, writes a row to the sheet, calculates a suggested quote, and drafts an email reply in Gmail with the numbers pre-filled.
- **Delivery**: I review the draft, tweak if needed, and hit send. Total time per quote: under two minutes.

## The Numbers That Made It Worth It

Before automation: ~14 quotes/week, ~18 minutes each, ~4.2 hours weekly.
After: same volume, ~2 minutes each, ~28 minutes weekly.

That's roughly 3.7 hours returned every week. Over a year that's close to 190 hours—almost five full work weeks—reinvested into design work and actual production.

## Setup Steps (About 3 Hours One Time)

1. Build the Tally form with dropdowns for item type, quantity bands (1–24, 25–74, 75–149, 150+), and print method. Quantity bands matter more than exact counts; they map to tiered pricing.
2. Create the pricing sheet with one tab per decoration method (screen print, embroidery, DTF, sublimation). Each tab has columns: blank SKU, blank cost, setup fee, per-unit decoration, freight estimate, margin.
3. Write the Zap: Tally submission → Google Sheets row → Formatter to calculate suggested total → Gmail draft. I use a template email that includes line-item breakdown, turnaround, and a "reply to confirm" call to action.
4. Test with five fake submissions. I deliberately broke one quantity to confirm the error path routes to me instead of sending a bad draft.
5. Add a Slack notification so I see submissions the moment they arrive—useful when a buyer needs a fast turnaround.

## One Honest Trade-Off

Automation made quoting faster but slightly less flexible. Edge cases—unusual placements, specialty blanks, mixed print methods—don't fit the sheet's columns cleanly, and the draft email can feel generic if I'm not careful. My rule: if the job doesn't match a standard tier in under thirty seconds of reading, I skip the draft and write the quote manually. The automation handles the eighty percent; the twenty percent still needs a human brain.

If you try this, start with the form and the sheet only. Add the automation layer only after you've quoted manually from the spreadsheet for at least two weeks—you'll catch pricing errors before they reach customers.
