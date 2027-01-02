# Automation side hustles

# Automating Your Side Hustle Income

I run a small automation side hustle that scrapes product data from e‑commerce sites and repackages it into a CSV that I sell to marketers. The workflow is built entirely with open‑source tools and runs on a modest cloud VM that costs about $10 per month.

**Step 1 – Define the niche**  
I chose a niche with steady demand: price comparison data for home‑goods retailers. I used Google Trends (no time qualifier) to verify that search volume stays consistent, which reduces the risk of a sudden drop in interest.

**Step 2 – Set up the data extraction**  
I wrote a Python script that uses the `requests` library to fetch product pages and `BeautifulSoup` to parse the HTML. The script extracts the product title, price, and SKU, then writes the results to a CSV file stored in a Google Cloud bucket. I schedule the script with `cron` to run every 12 hours, which keeps the data fresh without manual intervention.

**Step 3 – Automate delivery**  
A Google Apps Script attached to the CSV file watches for new files in the bucket. When a new file appears, the script emails the CSV to a list of subscribers using Gmail API. The email template includes a short summary and a link to download the file from a secure URL.

**Step 4 – Monetize the data**  
I list the CSV on a simple WordPress site that I built with the “Easy Digital Downloads” plugin. The plugin handles payment processing via Stripe, and I set the price at $15 per download. With an average of 60 downloads per month, the gross revenue is roughly $900, and after Stripe fees and the cloud cost, the net profit is about $800.

**Tools and numbers**  
- Python 3.11, `requests`, `BeautifulSoup` – for scraping  
- Google Cloud Storage – $10/month storage  
- Google Apps Script – free, for email automation  
- Stripe – 2.9 % + $0.30 per transaction  
- WordPress + Easy Digital Downloads – $0 for the core plugin, $49/year for premium add‑ons (optional)  

**One honest limitation**  
The biggest trade‑off is maintenance: when a retailer changes its page layout, the parsing logic breaks and the script stops collecting data until I update the selectors. This occasional downtime can reduce earnings by 10–15 % in the weeks it takes to fix the script, so I allocate a few hours each month to monitor the job and apply quick fixes.

Overall, the automation side hustle requires an initial investment of time to build the scripts and set up the delivery pipeline, but once running, it generates a steady supplemental income with minimal day‑to‑day effort. The system’s reliability hinges on the stability of the source websites, which is the primary constraint I must manage.
