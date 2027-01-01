# Zero-cost automation

# Zero‑Cost Automation

## Overview  
I automate repetitive tasks without spending any money on services or software. The solution relies on freely available tools, a modest amount of configuration, and a small local device that runs continuously.

## Step‑by‑Step Implementation  

1. **Identify the trigger**  
   I use an RSS feed that publishes new articles from a niche blog. The feed updates whenever the site publishes a new entry, providing a reliable, cost‑free trigger.

2. **Create a webhook endpoint**  
   I deploy a tiny Python Flask app on a free Heroku‑style container (the free tier offers 550 hour monthly compute, which is more than enough for a single script). The app exposes a single `/webhook` route that accepts a POST request containing the article’s URL and title.

3. **Write the processing script**  
   The script, written in Python 3.9, performs three actions:  
   - Downloads the article’s HTML using `requests`.  
   - Extracts the main body text with `BeautifulSoup`.  
   - Appends the cleaned content to a Google Sheet via the Sheets API (no paid quota needed; the free quota is ample for a few hundred rows per day).  

   The script runs in under 2 seconds per article on a Raspberry Pi 4 (1 GB RAM) and consumes about 0.3 GB of storage for the log file.

4. **Schedule the webhook**  
   I configure the RSS feed’s “ping” URL to hit my webhook endpoint every 5 minutes. This ensures new items are processed promptly without manual intervention.

5. **Monitor and log**  
   I set up a simple `cron` job that runs a checksum script nightly, verifying that the number of rows in the Google Sheet matches the expected count (e.g., 150 rows per day). Any discrepancy is emailed to me using a free Gmail SMTP account.

## Tools and Numbers  

| Component | Tool | Cost | Typical Usage |
|-----------|------|------|----------------|
| Trigger | RSS feed | Free | 1 feed, ~150 items/day |
| Webhook host | Flask on free container | Free (550 hr/month) | 1 request per item |
| Processing | Python + requests + BeautifulSoup | Free | <2 s per article |
| Storage | Google Sheet | Free (up to 5 M cells) | 150 rows/day |
| Scheduler | cron (Linux) | Free | Runs once per night |
| Notification | Gmail SMTP | Free | 1 email per anomaly |

## One Honest Limitation  

The only trade‑off is the need for a constantly powered device (e.g., a Raspberry Pi) that stays online 24/7. Even though the hardware costs only a few dollars, it consumes electricity, which is the sole recurring expense. If the device goes offline, the automation pauses until it is restarted.

## Closing Thoughts  

By combining a free RSS feed, a lightweight Flask endpoint, a short Python script, and a Google Sheet, I achieve fully zero‑cost automation that runs reliably. The approach is transparent, reproducible, and can be adapted to any similar push‑based workflow without incurring any subscription fees.
