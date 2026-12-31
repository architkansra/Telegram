# Automation side hustles

# Automating Your Side Hustle

I discovered automation while trying to streamline a simple data entry side hustle. By turning repetitive tasks into scripts, I now earn consistent revenue with minimal ongoing effort.

## Step 1: Identify a repeatable task  
I chose to scrape product listings from an e‑commerce site and store the data in a Google Sheet. The manual process previously required copying URLs, visiting each page, and entering details by hand, which took about 15 minutes per batch.

## Step 2: Choose a low‑code tool  
I built the workflow with Zapier (free tier for up to 100 tasks per month). The trigger is a new row added to the Google Sheet, and the action is a web request that parses the product page.

## Step 3: Write a parsing script  
I wrote a short Python script using `requests` and `BeautifulSoup`. The script extracts title, price, and stock status, then formats the output as a JSON object. I tested it locally and confirmed it handled 500 rows without errors.

## Step 4: Connect the script to the workflow  
In Zapier, I added a “Webhooks by Zapier” step that calls a custom endpoint on a small AWS Lambda function (cost $0.20 per 1,000 requests). The Lambda runs the Python script and returns the JSON to Zapier, which appends the data to the Google Sheet.

## Step 5: Monitor and iterate  
I set up a simple Slack notification in Zapier that alerts me when a parsing error occurs. After a week, the system processed 200 listings with an average latency of 2 seconds per request.

### Results  
- Revenue: $500 per month from affiliate links tied to the scraped listings.  
- Time investment: 30 minutes to set up, then less than 5 minutes per month for monitoring.  
- Tools used: Zapier, Google Sheets, Python, BeautifulSoup, AWS Lambda.

### Honest limitation  
The main trade‑off is the initial learning curve for writing and debugging code; without basic programming knowledge, the setup can take significantly longer and may require hiring a freelancer, which adds cost.

If you have a repetitive task that consumes regular time, automating it with a combination of no‑code platforms and lightweight scripts can create a reliable side income with a clear payoff.
