# Automation side hustles

# Automating Your Side Hustle Income

I began my first automation side hustle by building a simple Python script that scraped product prices from a popular marketplace and posted them to a Discord channel. The script runs on a $5‑per‑month AWS Lambda function, triggered every 12 hours by the service’s built‑in scheduler. When the Lambda executes, it uses BeautifulSoup to parse the HTML, extracts the price and title, and writes the data to a Google Sheet via the gspread library. A webhook then pushes a formatted message to the Discord channel, where subscribers can view the live price feed.

**Steps I followed**

1. **Pick a repeatable niche** – I chose price monitoring for niche products because the data changes often enough to be valuable but not so volatile that it requires constant re‑coding.  
2. **Write the scraper** – Using Python 3.9, I created a function that requests the product page, parses the relevant class names, and returns a dictionary with `title`, `price`, and `url`.  
3. **Set up the compute** – I deployed the function to AWS Lambda, which provides 1 million free requests per month. The Lambda runs on a 12‑hour CloudWatch Events rule, so it executes twice a day without any server management.  
4. **Store results** – The Lambda writes each result to a Google Sheet using the gspread API. I share the sheet with a small group of paying members.  
5. **Monetize** – I charge $10 per month for access to the sheet. In the first month, 15 members signed up, generating $150 in revenue. After accounting for the $5 Lambda cost, the net profit was $145.  

**Tools and numbers I rely on**

- **Python 3.9** – for the scraper logic.  
- **BeautifulSoup 4.12** – to parse HTML.  
- **AWS Lambda** – serverless compute at $0.00 per request within the free tier.  
- **Google Sheets API (gspread)** – for data storage and sharing.  
- **Discord webhook** – for real‑time notifications to subscribers.  

**Honest limitation**

The biggest trade‑off is maintenance. The target marketplace occasionally changes its HTML structure, causing the scraper to miss the price field. When that happens, I must update the class names in the script, test locally, and redeploy the Lambda. Updating can take 2–4 hours of debugging, which temporarily halts revenue until the fix is live. This maintenance overhead is the primary constraint of the side hustle.

Overall, automation lets me generate a steady supplemental income with minimal day‑to‑day effort. By focusing on a niche that updates frequently, using low‑cost serverless compute, and charging a modest subscription fee, I’ve created a scalable side hustle that continues to run as long as the underlying data source remains stable. The key is to keep the code simple, monitor for breaking changes, and allocate a small buffer of time each week for updates.
