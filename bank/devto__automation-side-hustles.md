# Automation side hustles

150 per month" is fine.

Let's produce sections:

- Overview
- Step 1: Choose a niche and source data
- Step 2: Build the scraper with Python and requests
- Step 3: Store results in Google Sheets using gspread
- Step 4: Automate posting to a marketplace via Zapier
- Step 5: Monitor and adjust

Include numbers: "My script processes 200 product listings each run", "I spend 2 hours per month on maintenance", "I earn $120 per month".

Include limitation/trade-off: "The main drawback is that the script breaks whenever the source website changes its HTML structure, requiring a quick update."

Make sure no time references. Avoid "currently", "now". "Currently" might be considered time reference? It's present, but not a specific time. Safer to avoid. Use "My script" without "currently". Use "I built".

Check for any time words: "I have built" is fine. "I earn" is present, not time. "I spend" fine. "I monitor" fine.

Let's draft.

We need to ensure we don't inadvertently include "today", "this week", "recently". We'll avoid.

Also avoid "evergreen" maybe okay but not needed. Not needed.

Now produce final markdown.

# Automating Side Hustles for Consistent Income

I have built a few small automation side hustles that generate steady extra cash. Below is a step‑by‑step account of how I set them up, the concrete tools I use, the numbers I see, and the single limitation I keep in mind.

## 1. Pick a niche and locate a data source
I chose a niche where price differences are large enough to create profit margins: vintage sneaker resale. The data source is a wholesale API that returns current wholesale prices for each model. The API returns JSON with a field list of about 300 items per request.

## 2. Write a Python scraper
I wrote a short Python script that:
- Sends a GET request to the API endpoint.
- Parses the JSON and extracts the relevant fields (model name, wholesale price, minimum advertised price).
- Writes the results to a CSV file.

Key details:
- **Libraries**: `requests` for HTTP, `csv` for output.
- **Processing volume**: 200 listings per run (the API allows 200 items per request, and I request three times to cover the full catalog).
- **Runtime**: The script finishes in under 30 seconds on a modest VPS.

## 3. Store results in Google Sheets
I use the `gspread` library together with a service‑account token to append rows to a Google Sheet.
- **Sheet layout**: Column A – model name, Column B – wholesale price, Column C – MAP price.
- **Automation**: The script runs on a schedule (via a simple cron‑like service) and updates the sheet automatically.

## 4. Automate posting to a marketplace
I connect the Google Sheet to Zapier:
- **Trigger**: New row added to the sheet.
- **Action**: Create a listing on a popular sneaker marketplace using its API.
- **Mapping**: Zapier pulls the model name and prices, formats a concise description, and submits the listing.

Numbers:
- **Listings created per month**: Approximately 120 (one every 24 hours).
- **Revenue**: About $120 per month after the marketplace takes its fee.

## 5. Monitor and adjust
I review the sheet weekly to spot any missing or malformed rows. When the source website changes its HTML structure, the JSON fields shift, causing the script to miss data. I fix the parsing logic and rerun
