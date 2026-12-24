# Automation side hustles

# How I Run a $1,200/Month Automation Side Hustle Without Quitting My Job

I sell automated price monitors to small online sellers. The product is simple: a script that checks a list of competitor URLs once a day, extracts the current price and stock status, and delivers the results to a Google Sheet or an email inbox. I charge $150 per client per month for tracking up to 50 products. With eight clients, that is $1,200 in monthly recurring revenue for roughly six hours of maintenance work per month.

Here is exactly how I built it, what I charge, and where it breaks.

## The Stack

I use a boring, stable stack that I can fix at 11 p.m. without searching for a tutorial.

- **Language:** Python 3
- **HTTP requests:** `requests` with rotating user-agent headers
- **Parsing:** `BeautifulSoup4`
- **Scheduling:** `cron` on a Linux VPS
- **Delivery:** `smtplib` for email, `gspread` for Google Sheets
- **Hosting:** a $6/month virtual private server with 1 GB of RAM
- **Secrets:** environment variables for email passwords and API keys

Total monthly infrastructure cost: $6. I do not use no-code platforms for the core scraper because I need full control over request headers and retry logic. No-code tools are fine for simple workflows, but they break when a target site adds a JavaScript challenge or changes its HTML structure.

## Finding Clients

I do not advertise on freelance marketplaces. The clients who post there want a one-time script for $50 and then disappear. I look for small e-commerce stores selling physical goods in narrow niches—think specialty coffee, pet supplements, or replacement auto parts. These businesses usually have one person handling operations, and they manually check three or four competitors every morning.

My outreach is a short email with a subject line like "Competitor pricing for [store name]" and a body that says:

> I built a small tracker that pulls [Competitor A] and [Competitor B] pricing into a Google Sheet every morning. It costs $150/month and saves about five hours of manual checking per week. I can run a free sample for one week if you want to see the output.

I attach a screenshot of a sample sheet with three columns: product name, competitor price, and my client’s price. The sample uses public data from their own site and one competitor so there is no privacy issue.

If they reply, I ask for a list of URLs and a preferred delivery time. I build the scraper, test it for two days, and send an invoice for the first month plus a $100 setup fee. The setup fee covers the initial selector writing and server configuration.

## Building the Scraper

The script itself is under 100 lines. A simplified version looks like this:

```python
import requests
from bs4 import BeautifulSoup
import smtplib
from email.message import EmailMessage

URLS = [
    "https://competitor-example.com/product-a",
    "https://competitor-example.com/product-b",
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

def fetch_price(url):
    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    # Adjust this selector to
