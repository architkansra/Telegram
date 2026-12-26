# Automation side hustles

# Turning Routine Tasks into Automated Side Income

I turned a handful of repetitive chores into a small, automated side hustle that now generates a steady extra income. Below is the exact workflow I built, the tools I used, and the concrete numbers that show what’s possible.

## The Core Idea
Identify a manual process that consumes at least an hour each week, then automate the data flow so the task runs without your direct involvement. The automation should feed a revenue‑generating endpoint, such as a subscription service, a marketplace listing, or an ad‑supported content channel.

## Step‑by‑Step Build

1. **Choose the task**  
   I selected the weekly price‑check for a set of 200 niche products on Amazon. Manually copying the price from the product page took about 90 minutes each week.

2. **Set up data capture**  
   - Created a Google Sheet with columns: `Product ID`, `Current Price`, `Last Updated`.  
   - Added a script in Google Apps Script that runs every 6 hours and uses the Amazon Product Advertising API to fetch the latest price for each ID, then writes the result back to the sheet.

3. **Automate the workflow**  
   - Connected the Google Sheet to Zapier (free tier).  
   - Built a Zap: *When a new row is added or updated → Call a Python script hosted on AWS Lambda.*  
   - The Lambda function parses the price, checks if it meets a predefined threshold (e.g., > 15 % lower than the stored average), and if so, creates a new listing on a niche marketplace using its API.

4. **Revenue generation**  
   - The marketplace API automatically posts the product with the updated price and a short description I pre‑wrote.  
   - Each successful post earns a commission of $0.75. With an average of 40 qualifying price drops per week, the weekly earnings are roughly $30, which translates to about $120 per month.

5. **Monitoring and alerts**  
   - Added a second Zap that sends a Slack notification whenever the Lambda function fails or when the error rate exceeds 5 %.  
   - I review the Slack channel once a day to address any breakdowns.

## Concrete Results
- **Time saved:** 90 minutes per week → 0 minutes after automation.  
- **Monthly earnings:** approximately $120 (commission‑based).  
- **Operational cost:** $0 (all tools on free tiers; AWS Lambda free tier covers the compute).  

## Honest Limitation
The main trade‑off is reliability. The free‑tier AWS Lambda function is limited to 1 million requests per month and can throttle after a burst of calls. If the price‑drop frequency spikes, the function may start returning 429 errors, which temporarily halts new listings and reduces earnings. To mitigate this, I scheduled the Lambda to run only once per product per day instead of on every API call, which smooths demand but slightly slows the response time.

## Tools Summary
- **Google Sheets + Apps Script** – data store and scheduled API pulls.  
- **Zapier** – workflow glue between Google Sheets and AWS Lambda.  
- **AWS Lambda** – serverless execution of the price‑threshold logic.  
- **Amazon Product Advertising API** – source of product price data.  
- **Niche marketplace API** – destination for automated listings.  
- **Slack** – alerting and monitoring.

## Why It Works
The automation eliminates the manual hour‑long chore, turning a time sink into a revenue stream with minimal ongoing effort. The concrete numbers show that even a modest volume of price‑driven sales can generate a noticeable supplemental income.

If you have a repetitive task that eats up a few hours each week, mapping it onto a simple script‑plus‑Zapier pipeline can create a similar side income. The only prerequisite is a willingness to spend a few initial hours setting up the automation and to monitor it for the occasional glitch.
