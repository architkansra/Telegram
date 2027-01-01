# Content automation

## Automating WordPress Content Creation

I build automated workflows that turn structured data into published WordPress posts without manual typing. The system I use includes a Google Sheet, Zapier, the WordPress REST API, and a small Python script.

**Data source** – I keep a Google Sheet with four columns: title, slug, body content, and category IDs. Each row represents a single post ready for publishing.

**Trigger** – In Zapier, I create a “New Spreadsheet Row” trigger that fires the moment a new row is added to the sheet.

**Action** – The Zap’s next step is a “Webhooks by Zapier” action. I configure it to send a POST request to the WordPress REST API endpoint `https://example.com/wp-json/wp/v2/posts`. The request includes the following headers:
- `Authorization: Bearer <my‑token>`
- `Content-Type: application/json`

The JSON payload maps the sheet columns to the API fields:
- `title` → `title`
- `slug` → `slug`
- `body content` → `content`
- `category IDs` → `categories` (as an array)

**Script** – A lightweight Python script runs on a server with cron. It polls the Google Sheet via the Google Sheets API, retrieves any rows that have not yet been processed, and loops through them. For each row, the script:
1. Builds the JSON payload.
2. Sends a POST request to the WordPress REST API using the `requests` library.
3. Checks the response status code; if it is 201, the script marks the row as “processed” by writing a timestamp into a new “published” column.

**Volume** – The script processes up to 10 rows per execution, which translates to roughly 10 posts per run. The Zapier workflow handles any additional rows that are added while the script is idle.

**Toolset** – I rely on the following specific tools:
- Google Sheets (data storage)
- Zapier (no‑code trigger and webhook)
- Python 3.9 (scripting)
- Requests library (HTTP client)
- WordPress REST API (publishing endpoint)

**Limitation / trade‑off** – The automation skips a manual review step, so occasional formatting or category mismatches slip through. I accept this trade‑off to save time, but I must periodically scan the “published” column for errors and correct them manually. This is the only downside I have encountered; otherwise the workflow runs continuously without human intervention.
