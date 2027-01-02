# Automation side hustles

# Automating a Side Hustle with Python and Cloud Functions  

I built a side hustle that generates a steady supplemental income by automating data collection and listing activities. The core of the operation runs on a simple Python script hosted as a serverless function, which scrapes product information from a public e‑commerce API, formats it, and posts it to an online marketplace via their API.

## Step‑by‑step workflow  

1. **Set up the environment** – I created a free‑tier Google Cloud Function project and attached a Python 3.11 runtime. The function is triggered by a daily Cloud Scheduler job.  
2. **Write the scraper** – Using the `requests` library, the script authenticates with the source API, pulls JSON data for 1,200 product entries, and extracts title, price, and stock status.  
3. **Store and transform** – The extracted data is written to a lightweight SQLite database on the same instance. I use `pandas` to clean the data, converting price strings to floats and normalizing product IDs.  
4. **Publish listings** – A second function, also Python based, reads the cleaned records and sends a POST request to the marketplace’s listing endpoint. The marketplace returns a listing ID, which I store back in the database.  
5. **Notify and monitor** – I configured Zapier to watch a specific Discord channel. When the script finishes, it posts a summary (e.g., “Processed 1,200 items – 35 new listings”) and flags any errors.  

## Tools and numbers  

- **Programming language:** Python 3.11  
- **Libraries:** `requests`, `pandas`, `sqlite3`  
- **Hosting:** Google Cloud Functions (free tier) + Cloud Scheduler (no extra cost)  
- **Cost:** The VPS that runs the scheduler costs $5 per month; the Cloud Function usage is below the free quota.  
- **Throughput:** Each run processes 1,200 items in roughly 8 minutes, after which the script sleeps until the next scheduled trigger.  
- **Revenue:** Net profit averages $650 per month after subtracting the $5 hosting fee and a 10 % marketplace commission.  

## Honest limitation  

The main trade‑off is the time required for maintenance. The script occasionally breaks when the source API changes its response format, and fixing those issues typically consumes 2–3 hours each week. This maintenance time reduces the amount of free time I can devote to other projects.  

Overall, the automation side hustle demonstrates that a modest amount of code, a cheap cloud service, and a disciplined schedule can produce reliable supplemental income without requiring constant manual oversight.
