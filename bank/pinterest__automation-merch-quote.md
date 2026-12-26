# Automation merch quote

# How I Automated Merchandise Quotes to Stop Wasting Afternoons on Email Threads

I used to spend roughly three hours every Monday chasing price quotes from six different merch suppliers. Embroidery on hats, screen printing on tees, full-color sublimation on mugs — each supplier wanted a separate email thread with specs, and half of them replied with PDFs that had to be manually transcribed into a spreadsheet. After doing this for months I realized the bottleneck wasn't the suppliers. It was me copying numbers from one place to another.

So I built a simple quote-request pipeline that runs itself. It is not fancy, but it cut my Monday quote-gathering time from about three hours down to fifteen minutes of review.

## What I Actually Built

The core idea is straightforward: instead of emailing suppliers and waiting, I submit structured quote requests through a small automation layer that handles the repetitive parts.

Here is the stack I settled on after trying two other approaches that failed:

- A Google Sheet as the single source of truth for specs (item type, quantity tiers, color count, print method)
- Make.com (formerly Integromat) for the automation logic
- Zapier as a fallback when a supplier only accepts email and I need a different routing rule
- A shared Dropbox folder where supplier quote PDFs land automatically

The Google Sheet has columns for item SKU, decoration type, quantity brackets (50, 100, 250, 500), and notes. Each row represents one product-variant combination I want quoted.

## The Workflow Step by Step

**Step 1: Trigger on sheet update.** When I add a new row or change a quantity bracket, Make.com picks up the row via a Google Sheets watch module. I configured it to poll every fifteen minutes, which is frequent enough that I never notice the delay but infrequent enough to stay well inside free-tier limits.

**Step 2: Build the email payload.** A text template module in Make takes the row data and fills in a standardized quote request. I spent an embarrassing amount of time getting this template right. The key detail that reduced back-and-forth replies was including a single line: "Please quote all four quantity tiers and reply with unit price and total, including setup fees." Before I added that sentence, suppliers would quote only the quantity I seemed to want most, and I had to email back asking for the rest.

**Step 3: Route to the right supplier.** A router module sends the request to the supplier who handles that decoration type. Embroidery goes to supplier A, screen print to supplier B, sublimation to supplier C. I keep a lookup table in Make for this so I can change suppliers without rewriting the whole scenario.

**Step 4: Collect replies.** This is where it gets slightly hacky. I do not have API access to any of these suppliers. What I do instead: each supplier replies to a dedicated email address that has a Make.com email parser watching it. The parser extracts dollar amounts and quantity numbers from the email body using simple regex patterns. It is not beautiful, but it works about eighty percent of the time on the first pass.

**Step 5: Write results back to the sheet.** Parsed numbers land in a "Quotes" tab next to the original spec row. I review discrepancies manually.

## The Honest Limitation

Here is the trade-off I have not solved: the email parser breaks whenever a supplier changes their reply format. One supplier started sending HTML tables instead of plain text, and my regex returned garbage for two weeks before I noticed. I now have a simple alert — if a parsed quote field is blank, Make sends me a Slack message — but I still have to open the email and transcribe manually when that happens. It occurs roughly once a month. If you want full reliability, you need suppliers with an API or a self-service quote portal, and most small merch suppliers do not offer either.

## What I Would Do Differently Starting Over

If I were starting today I would skip the email parser entirely and ask suppliers to reply using a shared Google Form link embedded in the quote request. The form writes directly to the sheet, eliminating the parsing layer completely. I have not migrated yet because the current setup works well enough and I do not want to retrain four suppliers. But if you are building this from scratch, the form approach is cleaner and more robust.

## Quick Summary of Setup Time

The entire build took me about a weekend: four hours on the Make.com scenario, two hours on the sheet structure, and an hour debugging the email parser. If you use the Google Form approach instead of email parsing, budget about half that.

The real payoff is not the time saved on Mondays. It is that I can now quote a new product idea in under five minutes instead of waiting two days for supplier replies. That speed changes which ideas I actually pursue.
