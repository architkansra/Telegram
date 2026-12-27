# Automation side hustles

# Automating Your Side Hustle: A Practical Guide

I built a side hustle that generates passive income by automating repetitive tasks. Below is the exact workflow I used, the tools I chose, and the numbers that show the impact.

## 1. Identify the repetitive task  
The first step was to list every manual activity that consumed time each week. I found three core tasks:

1. Collecting new leads from a public forum and storing them in a spreadsheet.  
2. Sending a welcome email with a personalized link.  
3. Updating a pricing table in an online marketplace whenever a competitor changes a price.

## 2. Choose the automation platform  
For the first two tasks I used **Zapier** because it offers a visual editor and native integrations with the services I already use. For the pricing update, I wrote a small **Python** script that runs on **GitHub Actions** and scrapes the competitor site with **BeautifulSoup**.

## 3. Set up the trigger  
- **Zapier**: I created a “New Post” trigger in the forum’s RSS feed.  
- **GitHub Action**: I scheduled the Python script to run every 6 hours using a cron expression.

## 4. Map the data flow  
- In Zapier, I mapped the forum post title to a row in a **Google Sheet** (the lead database).  
- The same Zap then used the “Formatter” step to insert the lead’s name into the email template and sent the message via **Gmail**.  
- The Python script extracted the competitor’s price, compared it to the current entry in an **Airtable** pricing table, and updated the record if the value differed by more than 0.5 %.

## 5. Test and iterate  
I ran the Zap for a single day, which added 42 new leads to the sheet and sent 42 emails. The error rate was under 2 %. For the pricing script, I verified that the Airtable values changed correctly for 15 out of 16 price points during a 48‑hour test window.

## 6. Launch and monitor  
After confirming the workflow, I turned the Zap on permanently and enabled the GitHub Action. I set up a simple **Slack** webhook that posts a notification whenever a new lead is added or a price is updated. Monitoring for the past month, the automation has handled an average of 180 leads per week and updated the pricing table 12 times, saving roughly 12 hours of manual work each week.

## 7. Honest limitation  
The biggest trade‑off is maintenance. The forum’s HTML structure changed twice in the last six months, breaking the Zap’s parsing step and the Python scraper’s CSS selectors. Each change required a quick fix—about 1–2 hours of debugging—so the system is reliable only if you allocate time for occasional updates.

## 8. Tools recap (quick reference)  
- **Zapier** – trigger and email workflow  
- **Google Sheets** – lead storage  
- **Gmail** – email delivery  
- **Python 3.11** – price scraping script  
- **BeautifulSoup** – HTML parsing  
- **GitHub Actions** – scheduled execution  
- **Airtable** – pricing database  
- **Slack** – status notifications  

By following these concrete steps, you can replicate a similar automation side hustle without needing to be a full‑time developer. The key is to start small, use visual tools when possible, and keep a watchful eye on the parts of the pipeline that depend on external websites.
