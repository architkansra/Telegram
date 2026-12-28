# Automation side hustles

# Automation Side Hustles

I have turned repetitive digital tasks into steady side income by building small automated services. One of my most reliable streams comes from a Python script that extracts contact information from publicly listed business directories and writes the data to a Google Sheet. The script runs on a free-tier AWS Lambda function that is triggered by a daily CloudWatch event, so it executes without any manual intervention.

**Tools and numbers**  
- Python 3.11 with the `requests` and `beautifulsoup4` libraries  
- AWS Lambda (free tier) for compute, CloudWatch Events for scheduling  
- Google Sheets API (quota‑free for low‑volume use) for storage  
- A modest Stripe account to collect $5 per successful scrape, which translates to roughly $150 per month after a few weeks of consistent runs  

**Step‑by‑step workflow**  
1. I identified a task that required copying data from three different directory pages each day – a manual process that took about 15 minutes per directory.  
2. I wrote a Python script that logs into each site using Selenium, extracts the relevant rows, and formats them into a JSON array.  
3. The script is packaged as a Lambda deployment package and uploaded to the AWS console.  
4. A CloudWatch rule is set to invoke the function at 02:00 UTC, which avoids peak traffic and keeps the Lambda execution time under the 15‑minute limit.  
5. After the script finishes, a second Lambda function calls the Google Sheets API to append the new rows, updating the master sheet in real time.  
6. I created a simple landing page on Carrd that explains the service, lists the $5 fee, and includes a Stripe payment link.  

**Monetization model**  
Clients pay a flat fee for each directory they want scraped. I charge $5 per directory, which covers the minimal cloud cost (approximately $0.10 per month) and leaves a profit margin of about 98 %. The service is advertised through a single LinkedIn post and a brief thread on a niche forum, generating an average of two new clients per week.  

**Limitation / trade‑off**  
The main drawback is that the script relies on the HTML structure of the target directories; when a site updates its layout, the Selenium selectors break and the script stops collecting data until I manually adjust the code. This occasional maintenance reduces the “set‑and‑forget” appeal, but it also keeps the operation low‑cost and under my control.  

Another side hustle I run involves generating short, SEO‑optimized blog posts using the OpenAI API. I feed a keyword list into a prompt that instructs the model to produce a 600‑word article, then publish the content on Medium through the Partner Program. The payout is $0.02 per view, and with an average of 5,000 views per article I earn roughly $100 monthly. The trade‑off here is the reliance on a third‑party API; pricing changes can affect profitability, so I keep a backup plan to write posts manually when API costs rise.  

Both side hustles demonstrate that automation can create recurring revenue with modest upfront effort, provided you choose tools that integrate cleanly and accept the occasional manual tweak when underlying services change. The key is to focus on tasks that are repetitive, have clear value to a niche audience, and can be monetized with a simple pricing model. By keeping the technical stack lightweight and the payment flow straightforward, you can scale the operation without needing a large team or heavy infrastructure.
