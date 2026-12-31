# Zero-cost automation

# Zero-Cost Automation

## Overview  
I have built a fully automated workflow that runs without any monetary outlay. The system pulls data from public APIs, processes it, and updates a spreadsheet – all using tools that are free to use. The design is simple enough to replicate, and it works reliably regardless of when you read this article.

## Step‑by‑Step Implementation  

1. **Identify the trigger**  
   I start by picking a public source that updates regularly, such as an RSS feed, a GitHub repository commit stream, or a Google Sheet that receives new rows. In my case, I use the WordPress RSS feed for a blog I manage.

2. **Create a lightweight script**  
   I write a short Python script (≈30 lines) that:  
   - Fetches the RSS XML via `requests`.  
   - Parses each entry with `xml.etree.ElementTree`.  
   - Extracts the title, link, and publication date.  
   - Appends the data as a new row in a Google Sheet using the `gspread` library.  

   The script runs in under 2 seconds on my modest laptop and processes 50 entries per execution.

3. **Schedule the script for free**  
   I host the script on GitHub Actions, which provides 2,000 free minutes per month. I configure a workflow that triggers every 10 minutes using the `cron` syntax `*/10 * * * *`. The job runs the script in a container, writes to the sheet, and then exits.

4. **Set up the destination**  
   The Google Sheet acts as a persistent store. I share the sheet with a read‑only link for anyone who wants to view the latest entries, and I also use its API for downstream calculations (e.g., counting new posts per week).

5. **Add optional notifications**  
   If I want an instant alert, I connect the same Google Sheet to a free IFTTT applet. The applet watches for new rows and sends a push notification to my phone. This step is optional and stays within the free tier limits.

## Tools I Use  

- **Python 3.11** – the programming language for the script.  
- **requests** – HTTP client for fetching RSS.  
- **xml.etree.ElementTree** – built‑in XML parser.  
- **gspread** – Python wrapper for Google Sheets API.  
- **GitHub Actions** – free CI/CD platform for scheduling.  
- **Google Sheets** – free spreadsheet storage with API access.  
- **IFTTT** – free service for push notifications (limited to 3 applets).  

Each of these tools offers a generous free tier that covers the volume of data I handle (≈200 rows per run, ≈30 runs per month).

## One Honest Limitation  

The biggest trade‑off I accept is the **rate limit on free GitHub Actions minutes**. While 2,000 minutes per month is ample for a 10‑minute interval, a shorter schedule (e.g., every minute) would quickly exhaust the quota. To stay within the limit, I keep the workflow lightweight and avoid heavy Docker images. If higher frequency is required, I would need to consider a paid plan or self‑host the script on a low‑cost VPS, which re‑introduces cost.

## Closing Thoughts  

Zero‑cost automation is achievable by combining freely available APIs, a tiny script, and a scheduler that doesn’t charge per execution. The key is to keep the process simple, monitor the free tier limits, and accept the modest constraints that come with it. By following the steps
