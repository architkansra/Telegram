# Automation side hustles

# Automating Your Side Hustle Income

I started by looking for a task that required a few hours of repetitive work and could be done without my constant presence. The task I chose was pulling pricing data from an e‑commerce site and updating a master spreadsheet.

## Step 1: Map the workflow  
I listed every manual action: open the site, copy the price, paste into Google Sheets, and send a notification to my phone. This gave me a clear sequence to automate.

## Step 2: Choose the right tool  
I used **Zapier** to connect the e‑commerce site’s RSS feed to **Google Sheets**, then added a **Telegram bot** to deliver the notification. The Zap runs every 15 minutes and updates the sheet automatically.

## Step 3: Build the script  
I wrote a short **Python** script (30 lines) that reads the new rows from the sheet, formats the data, and posts it to a **Discord** channel using a webhook. The script runs on a free **Render** instance and costs nothing.

## Step 4: Set up monitoring  
I added a simple **cron** job on the Render instance that pings a **UptimeRobot** endpoint every hour. If the ping fails, I receive an email alert.

## Step 5: Scale the side hustle  
With the automation in place, I can now process 200 price updates per day without lifting a finger. The spreadsheet feeds a **Notion** database that I use to track profit margins, and a **QuickBooks** integration updates invoices automatically.

### Concrete numbers  
- Initial setup time: 4 hours  
- Monthly cost: $0 (all services have free tiers)  
- Time saved per week: about 6 hours  
- Revenue generated from the side hustle: roughly $500 per month  

## Honest limitation  
The main trade‑off is the upfront maintenance required when the e‑commerce site changes its HTML structure; the script must be updated weekly to continue pulling accurate data. This occasional manual tweak is the only downside to an otherwise hands‑off system.
