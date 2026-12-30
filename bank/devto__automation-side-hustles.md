# Automation side hustles

# Automation Side Hustles

I discovered that small automation scripts can turn a few hours of development into a steady side income. Below is the exact workflow I used to launch a price‑monitoring side hustle that now generates a reliable supplemental cash flow.

## The Core Idea
Create a lightweight bot that watches a product’s price on an e‑commerce site and notifies potential buyers when the price falls below a threshold they set. The bot runs on a cheap cloud VM, costs almost nothing to maintain, and can be scaled to multiple products with minimal extra effort.

## Step‑by‑Step Implementation

1. **Select a niche with frequent price changes**  
   I chose a handful of niche Amazon items (e.g., specialty kitchen gadgets) because their prices fluctuate daily, increasing the chance of a profitable alert.

2. **Write the scraping script**  
   - Language: Python 3.9  
   - Libraries: `requests`, `beautifulsoup4`, `lxml`  
   - The script fetches the product page, parses the price element (identified by a unique CSS selector), and extracts the numeric value.

3. **Store the price**  
   - Use the Google Sheets API to append a row with the timestamp and price.  
   - This provides a simple historical log without needing a separate database.

4. **Set the alert threshold**  
   - Store the user‑defined drop percentage (e.g., 10%) in a small JSON file.  
   - The script compares the current price with the previous price and calculates the percentage change.

5. **Send the notification**  
   - Sign up for a free Twilio trial to obtain a temporary phone number.  
   - Each alert is a single SMS; the cost is $0.0075 per message.  
   - I typically send about 20 alerts per month, keeping the SMS expense under $0.20.

6. **Host the script**  
   - Deploy on a $5‑per‑month DigitalOcean droplet (or any comparable low‑cost VPS).  
   - Use `cron` to schedule the script to run every 6 hours, ensuring near‑real‑time monitoring without draining resources.

## Numbers that Matter
- **Monthly hosting cost:** $5  
- **SMS expense:** <$0.20  
- **Average net profit:** ~$38 per month after subtracting costs (based on a $2 commission per alert and ~20 alerts).

## One Honest Limitation
The biggest trade‑off is maintenance: when the e‑commerce site updates its HTML structure, the CSS selector used to locate the price breaks, requiring a quick manual tweak. This occasional interruption can shave a few hours from the otherwise hands‑off operation.

## Tools Summary
- **Python** – core scripting language  
- **BeautifulSoup** – HTML parsing  
- **Google Sheets API** – simple data storage  
- **Twilio** – SMS notification service  
- **DigitalOcean** – low‑cost VM hosting  
- **Cron** – scheduling on the VM  

By following these concrete steps and keeping the infrastructure lightweight, you can create an automation side hustle that scales across multiple products with minimal ongoing effort. The only recurring task is occasional updates to the scraper when the target site changes, a small price to pay for a largely passive income stream.
