# Zero-cost automation

# Zero-Cost Automation: Build Your Own Workflow Without Paying a Cent

I built a zero‑cost automation pipeline that moves data from a Google Form to a spreadsheet, triggers a notification, and updates a dashboard. The entire setup runs on free services and requires only a few minutes to configure.

## Step 1: Capture Input with Google Forms  
I created a simple form with three fields: name, email, and a numeric rating. The form is publicly shareable and stores each response in a linked Google Sheet automatically; no code is needed for this part.

## Step 2: Store and Organize Data in Google Sheets  
The sheet I use has columns for timestamp, name, email, and rating. I set a filter view that highlights rows where the rating exceeds 4, making it easy to spot high‑value entries. The sheet currently holds around 1,500 rows and can accommodate thousands more without any cost.

## Step 3: Automate a Daily Summary with Google Apps Script  
I wrote a short Apps Script that runs once per day (the free execution limit is 90 minutes, so the script is deliberately lightweight). The script reads the filtered rows, calculates the average rating, and sends an email to my personal address using the free Gmail API. Each run uses fewer than 1000 characters of code and consumes less than 5 minutes of execution time, well within the free quota.

## Step 4: Notify a Slack Channel via IFTTT  
When the average rating surpasses 4.5, I want a quick alert in my Slack workspace. I set up an IFTTT applet that listens for a webhook from Google Sheets (triggered by the script’s “send email” step). The webhook payload includes the rating value, and IFTTT posts the message to a designated Slack channel. This integration uses the free tier of IFTTT, which allows up to 5 applets and 100 webhooks per month — more than enough for my needs.

## Step 5: Visual Dashboard in Google Data Studio  
I connected the same Google Sheet to Data Studio (formerly Looker Studio) and built a one‑page dashboard that displays the average rating, total responses, and a trend line over time. The dashboard updates automatically whenever the sheet changes, and it is completely free to use.

## Concrete Numbers and Tools  
- Google Forms: free, unlimited responses  
- Google Sheets: free, up to 5 million cells (far beyond my 1,500 rows)  
- Google Apps Script: free, 90 minutes/day execution, 20 GB storage  
- Gmail: free, 500 emails/day limit (my script sends <10)  
- IFTTT: free tier, 5 applets, 100 webhooks/month (I use 1)  
- Data Studio: free, unlimited data sources  

Overall, I save roughly 8 hours each week that would otherwise be spent manually compiling reports.

## Honest Limitation  
The free Google Apps Script quota caps execution time at 90 minutes per day, so I must keep the script short and run it only once daily. If my data volume grows dramatically, I may need to split the processing across multiple triggers, which adds complexity.

---

This guide shows that a fully functional automation workflow can be assembled without any monetary cost, using only freely available tools and a clear set of steps. The trade‑off is the need to respect the free quotas, but with careful design the system remains reliable and scalable.
