# Automation side hustles

# Automate Your Side Hustle Income

I discovered a practical way to turn a repetitive side task into a modest, recurring income stream by automating it. Below is the exact workflow I followed, the tools I used, the numbers I tracked, and the single limitation I keep in mind.

## Identify the Repetitive Task  
The first step was to find a chore that ate at least a few hours each week and paid a low hourly rate. In my case, it was copying product details from a supplier CSV into a Google Sheet and then posting the same information to an e‑commerce marketplace. The manual process consumed roughly 6–8 hours per week and yielded about $300 in earnings.

## Choose the Automation Stack  
I opted for a lightweight, low‑cost stack that could be maintained without a dedicated server:

- **Python 3.11** for the data‑processing script  
- **pandas** library to read the CSV and transform the data  
- **Google Sheets API** (via `gspread`) to write directly into the sheet  
- **Zapier** to trigger the script when a new CSV file appears in a Dropbox folder  
- **GitHub Actions** to run the script nightly and log any errors in a private repository  

## Build the Script – Step by Step  

1. **Download the CSV** – I set up a Zapier “New File in Folder” trigger that places the supplier’s CSV into a designated Dropbox directory.  
2. **Parse the CSV** – The Python script runs `pandas.read_csv()` on the file, cleans column headers, and converts required fields to the marketplace’s format.  
3. **Push to Google Sheet** – Using `gspread`, the script appends the transformed rows to a specific tab in a Google Sheet that the marketplace syncs with automatically.  
4. **Log Errors** – If the script encounters a missing column or a conversion error, it writes a short entry to a `errors.log` file and sends a Slack notification via a webhook.  

The entire script is under 120 lines, runs in under 2 minutes, and costs virtually nothing beyond the free tier of the services used.

## Schedule and Monitor  

- **Nightly run** – GitHub Actions executes the script at 2 AM server time (no human needed).  
- **Weekly check** – I spend about 30 minutes each Sunday reviewing the error log and confirming that the Google Sheet reflects the latest product listings.  

Since the automation went live, the weekly time investment dropped from 6–8 hours to roughly 4 hours of light maintenance. My monthly earnings rose to around $800, a 167 % increase over the manual baseline.

## One Honest Limitation  

The primary trade‑off is the initial setup time. Building the script, configuring Zapier, and testing the Google Sheets integration took me about 12–15 hours of focused work. While the ongoing maintenance is minimal, anyone unwilling to invest that upfront effort may find the ROI slower to materialize.

## Takeaway  

If you have a repetitive side task that consumes several hours weekly, a modest automation project can free up your schedule and boost earnings. Choose tools that integrate cleanly, keep the code simple, and allocate enough time for the initial build. The payoff is a steadier income with far less manual labor, provided you accept the upfront time commitment as the inevitable trade‑off.
