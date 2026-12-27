# Automation side hustles

# Automating Your Side Hustle Income

I built a set of automated side hustle systems that generate extra cash without daily manual work.

## Python Affiliate Scraper

I wrote a Python script that pulls data from a public API, processes it with pandas, and posts short product recommendations to a niche subreddit. The script runs on a $5 DigitalOcean droplet using a cron job that executes every 6 hours. I use the `requests` library for API calls, `pandas` for data cleaning, and `praw` for Reddit authentication. After two months, the automation consistently earns about $150 per month through affiliate links.  

**Key steps**  
1. Register for a free Reddit API client ID and secret.  
2. Write the script in a `main.py` file.  
3. Deploy the droplet, install Python 3.11, and set up a virtual environment.  
4. Create a cron entry: `0 */6 * * * /usr/bin/python3 /home/ubuntu/main.py`.  
5. Monitor logs with `journalctl -u cron` to catch errors.

## No‑Code Zapier Lead Capture

I set up a no‑code Zapier workflow that captures email addresses from a simple Carrd landing page and adds them to a MailerLite list. The Zap triggers on a new form submission, uses the “Create Subscriber” action, and then sends a welcome email with a curated product link. This system brings in roughly $200 per month from click‑through commissions.  

**Key steps**  
1. Create a free Carrd page with a Mailchimp‑style form.  
2. In Zapier, start a new Zap, choose “Carrd” as the trigger app.  
3. Connect your Carrd account and test the trigger.  
4. Add a “MailerLite – Add Subscriber” action, map the email field.  
5. Enable the Zap and turn on the “Send Email” step with your affiliate link.

## Cloud Function Ad Revenue

I deployed a small Node.js Cloud Function on AWS Lambda that serves a lightweight ad banner to a niche blog. The function runs on a free tier, and each page view generates about $0.02 in ad revenue. With steady traffic, I earn roughly $80 per month without any manual ad management.  

**Key steps**  
1. Write the function in `index.js` using the `aws-lambda` runtime.  
2. Package with `npm install` and zip the files.  
3. Upload the zip via the AWS console or use the Serverless Framework.  
4. Set up API Gateway to expose the function.  
5. Insert the ad script into the blog’s HTML.

## Honest Limitation

The main trade‑off is the need for regular monitoring; a script failure can halt earnings until I notice and fix it. I spend about an hour each week reviewing logs and updating dependencies to avoid breakage.

Overall, these automations let me earn passive income while focusing on other projects, and they can be replicated with modest technical effort and low ongoing cost.
