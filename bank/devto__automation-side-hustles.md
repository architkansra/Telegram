# Automation side hustles

# Automation Side Hustles

When I first looked for a side hustle that could run on its own, I ended up building a small Python scraper that pulls product prices from an e‑commerce site and pushes the data into a Google Sheet via Zapier. The whole pipeline now processes roughly 500 price checks each day and generates about $300 in monthly revenue after deducting the $15 fee for the cloud function that hosts the script.

## Step‑by‑step workflow

1. **Identify a repetitive task** – I chose price monitoring because the data changes frequently and buyers are willing to pay for up‑to‑date information.  
2. **Select a toolset** – I used Python 3.9, BeautifulSoup for HTML parsing, Google Sheets API for storage, and Zapier to trigger a webhook whenever a new price is recorded.  
3. **Write the script** – The script runs on AWS Lambda (free tier) and writes a row to the sheet for each product. It includes error handling for rate‑limit responses and skips items that return a 404.  
4. **Automate the schedule** – A CloudWatch Event triggers the Lambda every 24 hours, so the data refresh happens without manual intervention.  
5. **Monetize the output** – I offer a simple subscription to a small group of resellers who need the price feed. They pay $10 per month per seat, and I currently have 30 active subscribers.

## Tools and numbers that matter

- **Python** – the language I used for the scraper; it’s free and has a huge ecosystem.  
- **BeautifulSoup** – parses the HTML and extracts the price element in under a second for each page.  
- **Zapier** – connects the Lambda webhook to the Google Sheet; the free plan supports up to 100 tasks per month, which is enough for my volume.  
- **AWS Lambda** – runs the code without managing servers; my monthly bill stays under $5 after the free tier.  
- **Google Sheets API** – stores the data in a familiar spreadsheet that I can share with subscribers via a view‑only link.  
- **Stripe** – handles the recurring payments; I set up a $10 subscription product and let Stripe manage the invoicing.  

The total time I invest in maintenance is roughly 8 hours each week. That includes updating the selector logic when the site changes, testing the Lambda, and responding to subscriber queries.

## Honest limitation

The biggest trade‑off is the upfront time investment. Setting up the scraper, configuring the API keys, and debugging the first few runs can take dozens of hours before any revenue appears. For someone who needs cash flow immediately, this model may feel too slow to justify the effort.

## Why it works long‑term

Because the core logic is decoupled from any specific platform, the same script can be adapted to other sites with only a few lines of code changed. The data lives in a spreadsheet that anyone can access, so the side hustle can be scaled by adding more seats or by expanding to additional product categories. The automation removes the need for daily manual checks, freeing up time for other projects or a full‑time job.
