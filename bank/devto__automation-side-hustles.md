# Automation side hustles

# Automation Side Hustles

I have built several small automated side hustles that generate steady extra income without requiring a full‑time commitment. The core idea is to identify a repeatable data need, automate the collection or processing, and then sell the result to a niche audience.

**Step 1 – Pick a niche with a clear data gap**  
I focused on local real‑estate investors who need up‑to‑date listings for a specific city. The gap was a weekly snapshot of new properties, price ranges, and days on market. I used a public real‑estate API that returns JSON for a given zip code; the free tier provides 500 requests per day, which is enough for my needs.

**Step 2 – Automate the data pull**  
I wrote a Python script that runs daily via a GitHub Action workflow. The script uses the `requests` library to call the API, parses the JSON with list comprehensions, and writes the results to a Google Sheet using the `gspread` library. The script takes about 2 minutes to execute and costs $5 per month for the GitHub runner minutes.

**Step 3 – Package the output for sale**  
Every morning the Google Sheet is updated, and a Zapier zap watches for new rows. When a new row appears, Zapier sends a formatted email to my subscriber list (hosted on Mailchimp) that includes a summary table and a link to the full sheet. Subscribers pay $15 per month for the email, and I currently have 30 active subscribers, which brings in $450 per month.

**Step 4 – Scale with minimal overhead**  
I duplicated the workflow for a second niche — small‑business owners tracking competitor ad spend. The second script runs on a $10 DigitalOcean droplet, uses the Facebook Ads API, and follows the same email delivery pipeline. Combined, the two hustles generate roughly $650 per month with a total monthly operating cost of about $15.

**Honest limitation**  
The main trade‑off is ongoing maintenance: whenever the source website changes its HTML structure or API endpoint, the script breaks and requires a few hours of debugging. This means I must allocate time each month to keep the automation running, which reduces the “set‑and‑forget” appeal.

Overall, the process is straightforward: find a repeatable data demand, automate collection with a language or service you already know, store the results in a tool that can be easily accessed, and deliver the value through a subscription or one‑off payment. The simplicity of the tools — Python, Google Sheets, Zapier, and a modest cloud instance — keeps the barrier low, while the recurring revenue model provides a reliable side income.
