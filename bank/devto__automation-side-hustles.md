# Automation side hustles

# Automating a Side Hustle: A Practical Guide

I launched a small automation side hustle that extracts product data from e‑commerce sites and delivers a CSV file to busy sellers. Below is a step‑by‑step account of how I built it, the tools I used, the numbers that matter, and the honest trade‑off I’ve learned to live with.

## 1. Define the Service

- **Target client**: independent sellers on platforms such as Shopify, WooCommerce, and Amazon Marketplace who need fresh product listings for ads or inventory checks.
- **Deliverable**: a CSV file updated daily with product title, price, current stock level, and a direct link to the product page.
- **Pricing**: $15 per client per month, invoiced via Stripe.

## 2. Choose the Stack

- **Programming language**: Python 3.11 (stable, extensive libraries).
- **Web‑scraping libraries**: `requests` for HTTP, `BeautifulSoup` for HTML parsing, `pandas` for CSV generation.
- **Hosting**: a $5/month DigitalOcean droplet running Ubuntu 22.04.
- **Task scheduler**: the droplet’s built‑in cron job (runs once every 24 hours).
- **Frontend for clients**: a minimal Streamlit app hosted on the same droplet, protected by a simple password.
- **Payment processing**: Stripe Checkout integrated through a Flask endpoint.

## 3. Build the Scraper (Concrete Steps)

1. **Create a new virtual environment**  
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install requests beautifulsoup4 pandas flask stripe
   ```

2. **Write the core extraction function**  
   ```python
   import requests
   from bs4 import BeautifulSoup
   import pandas as pd

   def scrape_product(url):
       try:
           resp = requests.get(url, timeout=10)
           resp.raise_for_status()
       except requests.RequestException:
           return None

       soup = BeautifulSoup(resp.text, "html.parser")
       title = soup.find("title").text.strip().split("|")[0].strip()
       price_element = soup.find("span", {"class": "price"})
       price = price_element.text.strip() if price_element else "N/A"
       stock_element = soup.find("div", {"class": "stock"})
       stock = stock_element.text.strip() if stock_element else "N/A"
       return {"title": title, "price": price, "stock": stock, "url": url}
   ```

3. **Batch process a list of URLs**  
   - I maintain a plain‑text file `urls.txt` with one product link per line (≈500 URLs).
   - The script reads the file, calls `scrape_product` for each line, collects successful results, and writes a CSV:  
     ```python
     results = [scrape_product(u) for u in open("urls.txt")]
     df = pd.DataFrame([r for r in results if r])
     df.to_csv("products.csv", index=False)
     ```

4. **Schedule the script**  
   - Add a cron entry on the droplet: `0 2 * * * /home/automation/venv/bin/python /home/automation/scrape.py`.  
   - The script runs after the host’s nightly maintenance window, ensuring the server is lightly loaded.

## 4. Set Up the Client Interface

- **Deploy Streamlit**:  
  ```bash
  pip install streamlit
  streamlit run app.py
  ```
- **App flow**:  
  1. Client logs in with the password I share.
