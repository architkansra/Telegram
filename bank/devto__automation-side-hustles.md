# Automation side hustles

# Automating Your Side Hustle: A Practical Guide

I have built a modest automation side hustle that runs in the background while I focus on other projects. The core idea is simple: identify a repetitive task, connect it to a reliable tool, and let the system handle the work for you. Below is the step‑by‑step workflow I follow, the specific tools I use, and a realistic limitation you should expect.

## 1. Spot the Repetitive Workflow  

The first step is to list every manual action you perform more than once a week. In my case, the biggest time sink was:

- Pulling product prices from three e‑commerce sites every morning.  
- Updating a spreadsheet with the latest numbers.  
- Sending a notification to a Slack channel when a price drops more than 10 %.

Each of these steps takes about 5–10 minutes, which adds up to roughly 2 hours each week if done manually.

## 2. Choose the Right Stack  

I rely on a combination of lightweight scripts and no‑code automation platforms. Here’s the exact stack I use:

| Task | Tool | Why I chose it |
|------|------|----------------|
| Web scraping | **Python 3.11** + **BeautifulSoup** + **Requests** | Simple syntax, large community, and easy to schedule. |
| Data storage | **Airtable** (base with a “Products” table) | Spreadsheet‑like UI, API‑first, free tier sufficient for <5 k records. |
| Notification | **Discord webhook** (via **requests**) | Instant push to a private channel, no extra cost. |
| Scheduling | **GitHub Actions** (cron workflow) | Runs on a free GitHub account, no server to maintain. |

If you prefer a no‑code route, **Zapier** or **Make.com** can replace the Python script and Airtable integration, but the code approach gives you full control and lower ongoing fees.

## 3. Build the Script  

Below is a trimmed‑down version of the script I run daily. It fetches the three pages, extracts the price element, and pushes the data to Airtable.

```python
import requests
from bs4 import BeautifulSoup
import json

AIRTABLE_API_KEY = "YOUR_KEY"
BASE_ID = "appXXXXXXX"
TABLE_NAME = "Products"

def fetch_price(url):
    resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(resp.text, "html.parser")
    # Adjust selector per site
    return soup.select_one(".price").get_text(strip=True)

def push_to_airtable(product, price):
    payload = {
        "fields": {
            "Product": product,
            "Price": float(price.replace("$", "")),
            "LastChecked": "now()"
        }
    }
    url = f"https://api.airtable.com/v0/{BASE_ID}/{TABLE_NAME}"
    headers = {
        "Authorization": f"Bearer {AIRTABLE_API_KEY}",
        "Content-Type": "application/json"
    }
    requests.post(url, headers=headers, data=json.dumps(payload))

for site in ["https://siteA.com", "https://siteB.com", "https://siteC.com"]:
    product_name = site.split("/")[-1].replace(".com", "")
    price = fetch_price(site)
    push_to_airtable(product_name, price)
```

The script runs **once every 6 hours** via a GitHub Actions cron entry, which translates to **4 runs per day**. Each run takes under **30 seconds** on my modest VM, leaving plenty of headroom.

## 4. Monitor
