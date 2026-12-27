# Automation side hustles

# Automation Side Hustles: A Practical Guide

I started my first automation side hustle by targeting price‑monitoring for a niche e‑commerce market. The goal was simple: scrape product listings, detect drops of more than 10 %, and notify interested buyers via SMS. Below is the exact workflow I followed, the tools I used, and the numbers that showed it was viable.

## 1. Choose a concrete niche
I selected a set of 12 niche online stores that sold handmade accessories. Each store displayed product titles and prices on a static HTML page, which made scraping straightforward. This specificity kept the scope manageable and reduced the risk of encountering constantly changing layouts.

## 2. Write the scraper
I used Python 3.9 with the following libraries:
- **requests** – to fetch the page content.
- **BeautifulSoup** – to parse the HTML and extract the price element (class `price-value`).
- **pandas** – to store the results in a CSV file on the local filesystem.

The core function looked like this:

```python
import requests
from bs4 import BeautifulSoup
import pandas as pd

def get_price(url):
    resp = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
    soup = BeautifulSoup(resp.text, 'html.parser')
    price_tag = soup.find('span', class_='price-value')
    return float(price_tag.text.replace('$', '').strip())
```

I wrapped the function in a loop that iterated over a list of 12 URLs, appending each result to a DataFrame, then saved the file as `prices.csv`.

## 3. Host the script on a low‑cost VPS
I rented a $5 per month DigitalOcean droplet (1 vCPU, 1 GB RAM). The droplet ran Ubuntu 20.04 and had Python pre‑installed. I transferred the script via `scp` and set up a cron job to execute it at 02:00 UTC every day:

```
0 2 * * * /usr/bin/python3 /home/automation/monitor.py >> /home/automation/log.txt 2>&1
```

## 4. Detect significant drops and send alerts
After the script saved the new CSV, a second Python function compared the current price with the previous day's price (read from a separate file `prices_prev.csv`). If the difference exceeded 10 %, I used Twilio's free tier to send an SMS:

```python
from twilio.rest import Client

def send_alert(product, old_price, new_price):
    client = Client('YOUR_SID', 'YOUR_TOKEN')
    message = client.messages.create(
        body=f'📉 {product} dropped from ${old_price:.2f} to ${new_price:.2f}',
        from_='+1234567890',
        to='+1987654321'
    )
```

I charged $5 per alert to a small list of 8 interested buyers. Each month, the average number of alerts was 6, generating $30 in revenue.

## 5. Calculate profit
- **Revenue:** 6 alerts × $5 = $30 per month.
- **Costs:** $5 VPS + $0 Twilio (free tier) = $5 per month.
- **Net profit:** $25 per month.

Even after a modest 15‑hour initial setup (writing the script, testing, configuring the VPS, and wiring the Twilio integration), the ongoing maintenance required only a few minutes each week to verify that the price element class hadn’t changed.

## 6. Honest limitation / trade‑off
The
