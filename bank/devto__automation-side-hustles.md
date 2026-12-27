# Automation side hustles

# Automation Side Hustles

I built my first automation side hustle by connecting a Google Sheet to a webhook using Zapier, then writing a short Python script that reads the sheet and sends a Slack notification when a price drops. The workflow runs on a free-tier AWS Lambda function, and I charge $15 per month per client. I spend about three hours setting up each new client and another hour each month monitoring the script.

**Step‑by‑step workflow**

1. **Data collection** – I use the “New Row in Google Sheet” trigger in Zapier to capture product URLs from a supplier’s CSV export.  
2. **Processing** – A Python script on AWS Lambda pulls the price from the product page via the `requests` library and parses it with BeautifulSoup.  
3. **Notification** – The script posts a message to a Slack channel using a webhook, and Zapier forwards that message to the client’s email if they prefer.  
4. **Billing** – I set up a Stripe subscription in the Google Sheet; Zapier watches for the “Subscription created” event and sends an invoice via Gmail.  

**Tools I rely on**

- Zapier (free tier for up to 100 tasks per month)  
- Google Sheets (shared with clients)  
- AWS Lambda (free tier)  
- Python 3.9 with `requests` and `beautifulsoup4`  
- Slack webhook URL  
- Stripe account for recurring payments  

**Concrete numbers**

- I earn $15 per client each month.  
- With five active clients I generate $75 in recurring revenue.  
- The initial setup for a new client takes roughly three hours.  
- Ongoing maintenance is about one hour per month per client.  

**Limitations and trade‑offs**

The main limitation is the need for a modest amount of technical skill; setting up the Python script and debugging API changes can be challenging for beginners. Additionally, the free tier of the cloud service imposes usage caps that may require upgrading to a paid plan as the number of tasks grows, which adds a small recurring cost to the hustle.
