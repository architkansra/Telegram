# Automation side hustles

# Automating a Side Hustle: A Practical Guide

I began by identifying a repetitive task that took me several hours each week: gathering product information from an e‑commerce site for a niche market. Using Python, I wrote a scraper with **BeautifulSoup** and **Requests** that pulled 500 product listings per hour. The script saved the data to a **Google Sheet** via the **Google Sheets API**, which eliminated manual copy‑pasting.

To turn the raw data into a sellable product, I set up a simple pricing model in **Google Apps Script**. The script calculated a 30 % markup on wholesale cost and generated a CSV file that I uploaded to **Fiverr** as a “product research” gig. I priced the service at **$5 per 100 rows**, and after a few weeks I was delivering 1,000 rows per day, netting roughly **$250 per month** after platform fees.

The workflow looked like this:

1. **Scraper** (Python 3.9) – runs on a free **Render.com** instance, scheduled with **cron** to execute every 6 hours.  
2. **Data storage** – Google Sheet updated automatically; the script pulls the latest row count via the Sheets API.  
3. **Processing** – Google Apps Script adds the markup and creates the CSV.  
4. **Delivery** – a small **Zapier** zap watches the folder where the CSV lands and posts a notification to my Fiverr inbox, prompting me to send the file to the client.

I used the free tier of **Make (formerly Integromat)** for the Zapier‑like automation, which kept costs at zero while handling up to 1,000 operations per month. All tools mentioned have generous free limits that are sufficient for a modest side hustle.

**Limitation and trade‑off**  
The biggest drawback is maintenance: whenever the target website changes its HTML structure, the selector in the scraper breaks, requiring me to spend a few hours updating the code. This means the side hustle is not fully hands‑off; occasional manual adjustments are inevitable.
