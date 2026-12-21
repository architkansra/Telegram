# Automation side hustles

# Automating Your Side Hustle Income

I have built several side hustles that run largely on automation, and I want to share what works for me. The goal is to free up time while still earning a steady stream of income.

## The Core Workflow

1. **Data Collection** – I keep a Google Sheet that lists product SKUs, target margins, and supplier URLs.  
2. **Trigger** – A Zapier zap watches the sheet for any new row added.  
3. **Processing** – The zap calls a Python script hosted on GitHub Actions. The script uses the `requests` library and `BeautifulSoup` to scrape pricing and stock information from the supplier’s public page.  
4. **Storage** – The script writes the scraped data back to the same Google Sheet and appends a row to an Airtable base that feeds a Shopify store via the Storefront API.  
5. **Payment** – When a customer places an order on Shopify, Stripe processes the payment automatically, and the order details are logged back into the Google Sheet for bookkeeping.

## Concrete Tools and Numbers

- **Zapier**: Free plan supports up to 100 tasks per month; I stay within this limit by batching updates once per hour.  
- **GitHub Actions**: I allocate a single `ubuntu-latest` runner, which costs nothing beyond the free tier.  
- **Python**: Version 3.11 with `requests`, `beautifulsoup4`, and `gspread` libraries.  
- **Shopify**: I use the “Buy Button” embed to keep the storefront lightweight; no custom theme development is required.  
- **Stripe**: I set a fixed 2.9 % + 30¢ fee structure, which I factor into my margin calculations.

With this setup, I generate $300 in net profit each cycle. The automation handles data pulls, inventory updates, and payment logging without my daily intervention.

## Honest Limitation

The main trade‑off is the reliance on the supplier’s public page being stable. When the HTML structure changes, the BeautifulSoup selectors break, and the script stops collecting data until I adjust the selectors. This occasional manual fix means I must allocate a few hours each month to maintain the scraper, which reduces the overall “set‑and‑forget” appeal.

## Why It Works

Because the workflow is built around simple, well‑documented tools, anyone with basic programming knowledge can replicate it. The cost is low — mostly free tier usage — and the time investment after the initial configuration is minimal. The only ongoing effort is the periodic check for site changes, which I consider an acceptable trade‑off for the consistent earnings.
