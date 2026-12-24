# Automation side hustles

# Automating Side Hustles: A Practical Guide

I have built a side hustle that uses automation to earn extra income while reducing manual effort. Below is a step‑by‑step outline of the workflow I run, the tools I use, the numbers I track, and the single limitation I accept.

## 1. Identify a repetitive task
I looked for a task that consumes at least 5 hours each week and can be performed by a script or a web service. In my case, collecting leads from public directories and appending them to a Google Sheet was the target.

## 2. Choose the automation platform
- **Python** for data extraction and transformation (runs on a $5 DigitalOcean droplet).
- **Google Apps Script** to write directly into a Google Sheet via its API.
- **Zapier** (free tier) to trigger the Python script when a new item appears in a Trello card.

## 3. Set up the data source
I created a Trello board with a list called “New Leads.” Each time I find a prospect, I add a card with the name, email, and website. The board has a webhook URL that Zapier watches.

## 4. Build the Python script
The script does the following:
1. Calls the website’s public API (or scrapes the page) to retrieve the contact details.
2. Normalizes the data (removes duplicates, formats phone numbers).
3. Sends a POST request to a Google Apps Script endpoint with a JSON payload containing the new lead.

I wrote the script in a single file (`lead_collector.py`) and scheduled it to run every 15 minutes using a cron job on the droplet.

## 5. Connect to Google Sheets
The Google Apps Script receives the payload, validates the fields, and appends a new row to a sheet named “Leads.” The sheet has columns: Name, Email, Website, Date Added. The script also logs any errors to a separate log sheet.

## 6. Automate the trigger
In Zapier, I created a “Zap”:
- **Trigger:** New card in Trello list “New Leads.”
- **Action:** Call the droplet’s public URL (via a simple Flask endpoint) which runs the Python script.

The Zap runs without any manual intervention; each new card instantly starts the data pull.

## 7. Measure results
Since I launched the system, I have processed an average of 200 leads per week. The manual effort dropped from roughly 5 hours to less than 30 minutes of oversight per week. The extra time translates into about $250 of additional billable work each month.

## 8. Honest limitation
The biggest trade‑off is maintenance. If the website changes its HTML structure or blocks the scraper, the Python script breaks and I must update the selectors manually. This occasional upkeep consumes a few hours each month, which is a cost I accept for the overall time saved.

## 9. Quick recap of steps
1. Find a repetitive task that takes measurable time.
2. Pick a low‑cost server (e.g., $5 droplet) and a scripting language you know.
3. Build a script that pulls data and sends it to a web endpoint.
4. Use a spreadsheet script or API to store the data.
5. Set up a no‑code connector (Zapier, Make, IFTTT) to launch the script automatically.
6. Track the volume of data processed and the time saved.
7. Plan for periodic updates when the source changes.

This workflow shows that a modest investment of a few hours to set up can create a reliable side income stream that runs continuously, with the only downside being the need to monitor and adjust the script when the source evolves.
