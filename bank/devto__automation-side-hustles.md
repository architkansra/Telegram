# Automation side hustles

## Automation Side Hustles

I discovered automation while trying to reduce the hours I spent manually copying data between spreadsheets for a small e‑commerce side project. By writing a Python script that used BeautifulSoup to scrape product titles and prices from a supplier site, I cut the manual effort from two hours each day to under ten minutes.

**Step 1 – Identify the repetitive task**  
I listed every manual action that consumed time: extracting product data, updating a Google Sheet, sending confirmation emails. The most time‑intensive step was copying data from a CSV export into a Notion database.

**Step 2 – Choose the right tools**  
For the data extraction I used Python 3, the requests library to fetch the page, and BeautifulSoup for parsing. To push the data into Notion I employed the official Notion API via a simple Python script. For workflow automation I built a Zapier zap that watches a Google Form submission, extracts the fields with a short Python code block, and creates a new page in Notion.

**Step 3 – Build and test**  
I wrote the scraper to run locally, storing the output in a JSON file. After confirming the data matched the source, I scheduled the script with Windows Task Scheduler to run every 24 hours. The first test processed 250 rows and wrote them to Notion without errors.

**Step 4 – Scale the solution**  
When client demand grew, I moved the script to an AWS Lambda function with a free tier, allowing it to handle up to 500 rows per run. The Lambda execution time averaged 3.2 seconds, and the cost stayed well below $1 per month. The Notion pages automatically updated, giving my clients real‑time inventory visibility.

**Step 5 – Automate the automation**  
I added a simple health‑check script that pings the Lambda endpoint daily and logs any failure. If the script detects a 404 response from the supplier site, it sends an email alert to my inbox, prompting a quick fix.

**Honest limitation**  
The biggest trade‑off is maintenance: any change in the supplier’s HTML structure breaks the scraper, requiring a manual update that can take an hour or more. This means I must stay vigilant and allocate time each month for script upkeep.

Overall, the automation side hustle turned a repetitive chore into a reliable income stream, delivering consistent value to clients while freeing my schedule for higher‑margin work. The key is to start with a clear, well‑defined task, pick tools that integrate cleanly, and budget time for ongoing maintenance.
