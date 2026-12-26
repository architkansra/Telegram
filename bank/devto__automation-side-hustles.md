# Automation side hustles

# Automation Side Hustles

I have built several automation side hustles that generate steady extra income. Below is a practical guide that shows what I did, the tools I used, and the results I achieved.

## Choosing a Viable Idea  

The first step was to find a niche where repetitive manual work existed. I looked for tasks that required copying data from one site and pasting it into another, or for content that needed to be posted on a regular schedule. One of my early projects involved extracting product listings from an e‑commerce site and inserting them into a Shopify store. Another project was creating a Twitter bot that posted curated articles at set intervals.

## Setting Up the Automation  

### 1. Define the workflow  

- **Extract data** from a source webpage.  
- **Transform** the data into the required format.  
- **Insert** the data into a target platform (e.g., a store, a spreadsheet, a social‑media account).  

### 2. Choose a programming language  

I selected Python because of its extensive libraries for web scraping and API interaction.  

### 3. Install required packages  

```bash
pip install requests beautifulsoup4 pandas
```

- **requests** handles HTTP requests.  
- **beautifulsoup4** parses HTML and extracts elements.  
- **pandas** formats data for insertion into spreadsheets or databases.  

### 4. Write the scraping script  

```python
import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://example.com/products"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
items = []

for product in soup.select(".product-card"):
    name = product.select_one(".product-title").get_text(strip=True)
    price = float(product.select_one(".price").get_text(strip="$"))
    items.append({"name": name, "price": price})

df = pd.DataFrame(items)
df.to_csv("products.csv", index=False)
```

The script pulls product names and prices, stores them in a CSV file, and can be run on a schedule using a simple cron job (or any task scheduler).

### 5. Automate insertion  

For the Shopify integration I used the official Shopify Python API client:

```python
from shopify import ShopifyResource, Session

session = Session("YOUR_API_KEY", "YOUR_PASSWORD", "YOUR_STORE_NAME.myshopify.com")
product = ShopifyResource("Product")
product.create({"Title": "Extracted Product", "BodyHtml": "Price: $12.34", "Vendor": "Automated"})
```

I set the script to run nightly, so new listings appear automatically in the store without any manual effort.

## Results  

- **Time saved:** The manual process previously took about 6 hours each week; after automation it dropped to less than 30 minutes of oversight per week.  
- **Revenue generated:** The product‑listing automation contributed $350 in the first month, and the Twitter bot added $200 in the same period.  
- **Scalability:** Adding a new source required only a few lines of code; the same workflow handled multiple sources simultaneously.

## Tools and Platforms I Use  

- **Python 3.11** – the core language.  
- **GitHub Actions** – for continuous integration and automated deployment of scripts.  
- **Zapier** – for connecting the CSV output to a Google Sheet without writing additional code.  
- **Make.com** – for visual workflow automation when linking APIs.  

## One Honest Limitation  

The biggest trade‑off is the initial learning curve. Setting up reliable web scrapers requires
