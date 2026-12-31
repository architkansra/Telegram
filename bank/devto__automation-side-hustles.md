# Automation side hustles

# Automating Side Income: A Practical Guide

I built a side hustle that generates passive cash flow through automated tasks, using a combination of no‑code platforms and simple scripts. The model relies on three core actions: extracting data, converting it into a product, and delivering value without manual intervention each cycle.

**Step 1 – Choose a niche with recurring demand**  
I selected a niche where professionals need up‑to‑date information: job titles and salary ranges for remote positions. The market is large, and the data is publicly available on multiple job boards.

**Step 2 – Set up data collection**  
I used a Python script with the `requests` and `BeautifulSoup` libraries to pull the latest listings from three major boards. The script runs on a free-tier AWS Lambda function, which triggers every 24 hours via a scheduled event. The output is a JSON file stored in an S3 bucket.

**Step 3 – Transform and enrich**  
The JSON is processed by a Make (formerly Integromat) scenario. It normalizes the data, removes duplicates, and adds a column for “average salary.” The enriched dataset is then written to a Google Sheet using the Google Sheets API. I set up the scenario with 150 operations, each handling a single row, and the whole process completes in under two minutes.

**Step 4 – Create a monetizable product**  
I exported the Google Sheet as a CSV and imported it into a simple Shopify store that sells a downloadable spreadsheet bundle. The store is linked to the Google Sheet via a Zapier workflow: when a new row is added, Zapier creates a draft order, applies a discount code, and sends an email with the download link. This automation handles the entire sales cycle without manual order entry.

**Step 5 – Monitor and maintain**  
I check the Google Sheet daily to verify that new listings appear and that the CSV export succeeds. If a board changes its HTML structure, I update the Python selectors, which takes about 30 minutes per change. The Lambda function logs any errors to a Slack channel, allowing quick response.

**Tools and numbers**  
- Python 3.9, `requests`, `BeautifulSoup`  
- AWS Lambda (free tier), S3 storage  
- Make (Integromat) – 150 operations, 2‑minute runtime  
- Google Sheets API – 10 k reads per month (well within free quota)  
- Zapier – 5 zaps, 1 hour of monthly task limits  
- Shopify Basic plan – $29 per month  
- Total monthly cost: ≈ $45  
- Average monthly revenue: $300  

**Limitation**  
The main trade‑off is the initial setup time: configuring the scraper, the Make scenario, and the Zapier‑Shopify integration required roughly 12 hours of work and a basic comfort level with coding and web‑automation tools. Once operational, the system runs with minimal ongoing effort.

This side hustle demonstrates how automation can turn publicly available data into a sellable product, delivering a steady income stream while requiring only occasional oversight.
