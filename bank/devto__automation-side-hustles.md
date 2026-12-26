# Automation side hustles

# Automating Side Income: A Step‑by‑Step Playbook

I start by picking a repetitive task that can be turned into a paid service. One niche I’ve explored is price monitoring for e‑commerce products. Sellers need up‑to‑date pricing data to stay competitive, and they’re willing to pay for an automated feed.

**Step 1 – Define the workflow**  
I set up a Google Sheet that pulls the product URL, current price, and timestamp from a supplier’s site. The sheet is the central data hub.

**Step 2 – Choose the automation tool**  
I use Zapier (free tier) to connect the sheet to a Python script hosted on a cheap VPS (DigitalOcean droplet, $5/month). The script runs a headless Chrome instance with Selenium to scrape the price, then writes the result back to the sheet via the Google Sheets API.

**Step 3 – Build the script**  
```python
import gspread
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Google Sheets auth
gc = gspread.service_account(filename='service_account.json')
sh = gc.open_by_key('YOUR_SHEET_ID')
worksheet = sh.sheet1

# Selenium setup
options = Options()
options.add_argument('--headless')
driver = webdriver.Chrome(options=options)

def get_price(url):
    driver.get(url)
    # simple CSS selector – adjust per site
    price_elem = driver.find_element('css selector', '.price')
    return price_elem.text.strip()

# Process rows
for row in range(2, worksheet.row_count + 1):
    url = worksheet.cell(row, 1).value
    price = get_price(url)
    worksheet.update_cell(row, 2, price)

driver.quit()
```
The script runs once a day (cron job) and returns the updated price in column 2.

**Step 4 – Monetize**  
I offer a subscription of $10 per month for access to the live sheet. Payment is handled through Stripe; the webhook confirms receipt and adds the subscriber’s email to a Google Group.

**Step 5 – Maintain**  
I spend about 4 hours each month updating site‑specific selectors when a supplier changes its HTML layout. The ongoing effort is low because the script runs automatically.

**Limitation**  
The biggest trade‑off is the initial setup time. Building the first version took roughly 8 hours of coding and debugging, which delayed the first payment by a week. Once running, the automation requires only occasional tweaks.

**Tools Summary**  
- Google Sheets (data storage)  
- Zapier (trigger‑action bridge)  
- DigitalOcean droplet (hosting)  
- Python 3 + Selenium (scraping)  
- Stripe (payment processing)

By following these concrete steps, you can create an automation side hustle that generates recurring income with minimal daily oversight. The upfront investment is the main hurdle, but the scalability and low maintenance make it a viable long‑term option.
