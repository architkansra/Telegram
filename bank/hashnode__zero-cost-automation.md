# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I discovered that you can automate repetitive tasks without spending a dime by combining free tools and a bit of scripting. Below is the exact workflow I use, with the tools, steps, and numbers that keep everything running at zero cost.

## 1. Identify the repetitive task  
I needed to copy new entries from an Evernote notebook into a Google Sheet each day. The manual copy‑paste step took about 15 minutes and was error‑prone.

## 2. Choose a free trigger platform  
I used Google Apps Script because it is free with a Google account and can be attached directly to a Google Sheet. No subscription, no credit‑card required.

## 3. Write the script  
The script does the following:

1. Calls the Evernote RSS feed for the notebook (the feed is publicly accessible).  
2. Parses each entry’s title and note‑body.  
3. Appends a new row to the sheet with the timestamp, title, and body.

The code is only 45 lines and runs entirely in the browser. I tested it with 10 sample entries and confirmed that the sheet updated correctly.

## 4. Set the execution schedule  
In the Apps Script UI I created a time‑driven trigger that runs **every hour**. Each run processes all new entries since the last execution. On average I see 20 new entries per hour, so the script handles roughly **480 entries per day**.

## 5. Monitor and adjust  
I added a simple log line that writes the number of rows added to a “Log” sheet. This lets me verify that the automation is active without opening the script editor. If a run fails, the log shows “0 rows added,” prompting me to check the RSS feed URL.

### Concrete numbers  
- **Rows added per month:** ~14,400 (480 × 30)  
- **Execution time per run:** < 30 seconds (well under the 6‑minute free limit)  
- **Tools used:** Google Account, Google Sheets, Google Apps Script (all free)

## Honest limitation  
The free Apps Script environment limits each execution to **6 minutes**. If the notebook contains many entries (over 1,000), the script must be split into multiple runs or the RSS feed must be filtered to a smaller batch. I accept this trade‑off because it keeps the solution completely cost‑free; otherwise I would need a paid automation service.

By following these steps, you can set up a reliable, zero‑cost automation pipeline that runs continuously, requires no ongoing expense, and can be adapted to other free services such as GitHub Actions, IFTTT, or self‑hosted n8n instances. The only price you pay is the time spent configuring the script, which is a one‑time investment that pays off indefinitely.
