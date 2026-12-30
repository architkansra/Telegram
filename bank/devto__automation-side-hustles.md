# Automation side hustles

# Automation Side Hustles

I built a side hustle that runs a Python price‑monitoring script on a cheap cloud server, scrapes product listings, stores the data in a Google Sheet, and sends alerts to a Telegram channel. I charge a small monthly fee to subscribers who want real‑time price change notifications. Below is the exact workflow I followed, the tools I used, the numbers I tracked, and the honest limitation that comes with this model.

## The Core Idea
Create an automated service that continuously watches a list of product URLs on a marketplace, detects price changes, and notifies paying users via a messaging app. The service runs without manual intervention, so the time investment is limited to initial setup and occasional maintenance.

## Tools and Services
- **Programming language:** Python 3.9  
- **Web‑scraping library:** BeautifulSoup 4.12 (for static pages) and Scrapy 2.11 (for more complex sites)  
- **Cloud host:** DigitalOcean Droplet, $5 USD per month, 1 CPU, 1 GB RAM, Ubuntu 22.04 LTS  
- **Task scheduler:** cron (installed on the droplet) – runs the script at 02:00 UTC each day  
- **Data storage:** Google Sheets API (using gspread) – writes price rows to a dedicated sheet  
- **Notification channel:** Telegram Bot API – sends a message when a price moves more than 5 %  
- **Payment processing:** Stripe (subscription product, $10 USD per month) – linked to the Telegram channel via a webhook  
- **Version control:** GitHub repository (private) – tracks script changes and provides a simple rollback point  

## Step‑by‑Step Build Process
1. **Select a niche** – I chose “home‑goods” products on a popular e‑commerce site because the pages load quickly and the price element has a consistent class name.  
2. **Provision the server** – launched a $5 droplet, added my SSH key, and installed Python, pip, and git.  
3. **Write the scraper** – created a Python file `price_watcher.py`. The script:  
   - Loads a list of URLs from a local text file (`urls.txt`).  
   - Requests each page, parses the price with BeautifulSoup, and converts it to a float.  
   - Compares the new price with the previous value stored in a local CSV (`price_log.csv`).  
   - If the price differs by more than 5 %, it appends a new row to `price_log.csv` and triggers the Telegram webhook.  
4. **Set up Google Sheets** – enabled the Google Cloud project, downloaded the service‑account JSON, installed `gspread` and `oauth2client`, and wrote a small function that appends the new price row to a sheet named “Price Alerts”.  
5. **Configure the Telegram bot** – created a bot via BotFather, obtained the token, and added the bot to a private channel where subscribers receive alerts. The webhook function posts a concise message: “📉 {product_name} dropped from ${old_price} to ${new_price}.”  
6. **Implement Stripe subscription** – created a Stripe product “Price Alert Subscription”, set the price to $10 USD per month, and generated a webhook endpoint on the droplet (using Flask) that verifies the signature and records the subscriber’s Telegram user ID in a `subscribers.csv` file.  
7. **Schedule the daily run** – added a cron entry: `0 2 * * * /usr/bin/python3
