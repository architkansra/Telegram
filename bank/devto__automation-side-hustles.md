# Automation side hustles

# Automating Your Side Hustle Income

I discovered that a simple Python script can turn a repetitive task into a steady stream of extra cash. By automating data collection and analysis, I now earn a reliable side income without spending more than a few hours each week on upkeep.

## Choosing the Right Task

The first step is to find a task that consumes time but requires little creativity. In my case, I monitor a freelance marketplace for new project postings, extract the title, budget, and deadline, and store the information in a spreadsheet. This job used to take me about 2 hours each day.

## Building the Automation Pipeline

1. **Trigger** – I use Zapier’s free plan to watch the marketplace’s RSS feed. Whenever a new post appears, Zapier creates a row in a Google Sheet.
2. **Extraction** – A Python script, scheduled with GitHub Actions, runs daily. It pulls the new rows via the Google Sheets API, uses BeautifulSoup to scrape the relevant fields, and appends them to a CSV file stored in an AWS S3 bucket.
3. **Processing** – The same script runs a Pandas analysis to calculate the average budget per category and flags posts with a budget under $500 that have a high demand score. The results are written back to the Google Sheet.
4. **Monetization** – I have set up a simple landing page that offers a “Market Insights Report” for a monthly fee. The script automatically emails the latest report to subscribers on the first of each month.

## Numbers and Tools

- **Zapier**: free tier, 100 tasks per month, sufficient for the RSS feed.
- **Make.com** (formerly Integromat) – used for a more complex workflow that merges data from two sources; I spend about 5 hours setting it up initially.
- **Python 3.11** with libraries **requests**, **beautifulsoup4**, **pandas**, **boto3**.
- **AWS Lambda** (free tier) runs the script; cost is roughly $0.10 per month.
- **Google Sheets**: stores the raw data and the final report; I share read‑only links with paying customers.
- **GitHub Actions**: provides the daily trigger; no additional cost beyond the free tier.

The entire pipeline costs less than $5 per month in cloud fees and about 3 hours of initial setup. Ongoing maintenance is limited to a quick check each week to ensure no broken links.

## One Honest Limitation

The biggest trade‑off is the need for occasional upkeep. When the marketplace changes its HTML structure, the BeautifulSoup selectors stop working, and the script fails to extract new rows. Fixing this typically takes 1–2 hours of debugging, which eats into the “low‑time” promise. If you rely on a single external API, you must be prepared for periodic updates.

## Why It Works

Because the automation runs in the background, I can focus on creating the report template and handling customer communication, activities that directly generate revenue. The data pipeline itself is cheap, reliable, and scalable; adding more categories or expanding to another marketplace only requires a few extra lines of code.

If you have a repetitive task that you can automate with a few tools, the same framework can be adapted to many niches — keyword research for SEO, price monitoring for e‑commerce, or even daily crypto price alerts. The key is to start small, measure the time you save, and reinvest the saved hours into higher‑value work.
