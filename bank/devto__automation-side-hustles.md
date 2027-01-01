# Automation side hustles

# Automation Side Hustles

I started my automation side hustle after realizing that copying data between spreadsheets ate up a large chunk of my workday. Below is the exact workflow I use, the tools I rely on, and the trade‑off I’ve learned to accept.

## 1. Spot a repetitive task
The first concrete step was to list every manual activity that took more than ten minutes and produced no billable output. For me, that was gathering product prices from three supplier websites and updating a master Google Sheet.

## 2. Choose the automation stack
I selected a lightweight Python script for data extraction and Google Apps Script for the sheet update. The script uses:
- **pandas** for data manipulation
- **requests** to call the supplier APIs
- **google‑apis‑python** client to write directly to the sheet

## 3. Build the core script
The script runs in under two minutes and writes the new price rows to a designated tab. Because the sheet is shared, the data is instantly visible to anyone I collaborate with.

## 4. Add a trigger for monitoring
I set up a simple **Zapier** zap that watches the Google Sheet for new rows. When a new row appears, the zap sends an email notification and posts a message to a Slack channel I use for client updates.

## 5. Monetize the solution
I charge a one‑time setup fee of $75 for the script and the initial Zapier configuration. After that, I bill $10 per month for ongoing monitoring and occasional tweaks. Over the past six months, this has generated $450 in recurring revenue while the initial work required roughly eight hours of development time.

## 6. Honest limitation
The main trade‑off is the upfront time investment. While the automation pays off quickly once it’s running, the initial eight‑hour setup period means I’m not earning during that window. If a client needs an immediate fix, I must balance the fast‑track manual approach with the longer‑term time saved later.
