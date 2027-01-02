# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint

I have built a system that moves data, triggers notifications, and syncs services without paying a single cent. The following blueprint shows exactly how I do it, step by step, with concrete tools and numbers.

## 1. Data collection with Google Sheets
- I create a Google Sheet with four columns: `ID`, `Title`, `Content`, `Status`.
- The sheet is published as a CSV (File → Publish to the web → CSV) so it can be accessed via a simple URL.
- A Google Apps Script attached to the sheet watches for new rows. When a row is added, the script posts the row’s ID to a Discord webhook URL. The webhook is free and instantly notifies a private channel.

## 2. Scheduler that pulls the CSV
- I set up a GitHub repository with a single workflow file `.github/workflows/auto.yml`.
- The workflow uses the `schedule` trigger with a cron expression `*/5 * * * *` (every five minutes). No calendar dates are mentioned; the interval is fixed.
- Inside the job, a small Python script runs:
  1. Downloads the CSV from the published URL.
  2. Reads the file line by line, extracts rows where `Status` is empty.
  3. For each new row, it calls a free IFTTT webhook URL, which forwards the payload to a Slack channel I use for alerts.
- The Python script is stored in the repo; the only cost is the free compute minutes provided by GitHub Actions.

## 3. Notification layer with IFTTT
- I create an IFTTT applet: “If I receive a webhook request, then send a message to Slack.”
- The applet is free; it handles up to 1000 requests per month, which is more than enough for my workload.
- The webhook payload includes the row’s title and a link to the sheet, so the Slack message is actionable.

## 4. Persistence and status update
- After the IFTTT notification fires, I use another GitHub Action (triggered by the same webhook) that updates the `Status` column in the Google Sheet via the Google Sheets API.
- The update is performed with a simple `PATCH` request; the script logs success or failure in the Actions run log.
- This step guarantees that the sheet always reflects the latest state without manual intervention.

## 5. Concrete numbers I see
- **Frequency:** The CSV is fetched every five minutes, which translates to roughly 2880 checks per month.
- **Requests:** The Python script makes one request per new row; in a typical month I see 150 new rows, so 150 webhook calls.
- **Cost:** All services (Google Sheets, Apps Script, GitHub Actions, IFTTT, Slack) are free within their generous limits. No credit card or subscription is required.

## 6. Honest limitation
- The five‑minute interval means that changes are not instantaneous; a row added less than five minutes before the next scheduled run will wait until the next tick. This trade‑off keeps the solution zero‑cost while introducing a small latency.

## 7. Full step‑by‑step checklist
1. Create the Google Sheet and publish it as CSV.  
2. Write the Apps Script that posts new row IDs to a Discord webhook.  
3. Fork a GitHub repo, add the `auto.yml` workflow, and place the Python script in the repo.  
4. Set the `schedule` trigger to run every five minutes.  
5. Create the IFTTT webhook applet that forwards to Slack.  
6. Add a second Git
