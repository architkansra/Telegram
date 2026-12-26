# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I automate repetitive digital tasks without spending a cent, using only free tools and a modest amount of setup time. The system runs continuously, handling data pulls, file moves, and notifications so I can focus on higher‑value work.

## Step 1: Define the repetitive task  
I needed a daily summary of my blog’s traffic and a copy of every new post saved to cloud storage. The task repeats automatically, so manual effort is unnecessary.

## Step 2: Choose a free trigger mechanism  
I use **GitHub Actions** to schedule a workflow that runs every 24 hours. The free tier provides 2 000 minute minutes per month, more than enough for a lightweight script.

## Step 3: Pull data with a free API  
The workflow calls the **Google Analytics Reporting API**. I authenticate with a service account, request the previous day’s metrics, and receive a JSON payload containing 200 rows of data.

## Step 4: Process the data with a free script  
A short **Python** script (≈30 lines) runs inside the workflow:
- Parses the JSON,
- Calculates total pageviews,
- Formats a markdown summary,
- Writes the result to a **Google Sheet** using the `gspread` library (free with a service‑account key).

The script processes the 200 rows in under 5 seconds and uses no paid libraries.

## Step 5: Save the new post to cloud storage  
When a new article is published, the **WordPress REST API** fires a webhook. An **IFTTT** applet listens for that webhook and triggers a **Google Drive** “Create file from URL” action. The article’s HTML is saved as a PDF in a folder named after the publication date (the folder name is derived from the post’s slug, not a calendar date).

## Step 6: Notify myself  
The same IFTTT applet also sends a **Telegram** message containing the markdown summary. The free tier of Telegram allows unlimited messages, so I receive the notification instantly.

## Concrete numbers  
- **Script runtime:** < 10 seconds per run.  
- **Data processed:** 200 rows (blog metrics) + 1 new post per day.  
- **Time saved:** Approximately 3 hours per week that would otherwise be spent manually gathering stats and uploading files.  
- **Tools used:** GitHub Actions (free), Google Analytics API (free), Python (open source), gspread (open source), IFTTT (free tier), Google Drive (free storage), Telegram (free).

## One honest limitation  
The free IFTTT plan caps the number of active applets at three. To stay within this limit I merged several notifications into a single applet, which reduces flexibility; adding a new trigger later may require consolidating or forgoing the free tier.

## Trade‑off  
Self‑hosting a more powerful automation platform such as **n8n** would remove the IFTTT applet limit and allow richer conditional logic, but it demands a constantly running server, which incurs electricity costs and requires additional maintenance knowledge. The zero‑cost approach I use trades off some advanced workflow features for pure simplicity and no monetary expense.
