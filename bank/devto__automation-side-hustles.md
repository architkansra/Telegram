# Automation side hustles

# Automating My Side Hustle Income: A Developer's Practical Blueprint

I built a side hustle that generates consistent income through automation, running entirely on Python scripts and free-tier cloud services. My setup scrapes local business directories for specific service listings, processes the data to remove duplicates, and then emails a curated weekly digest to 50+ paying subscribers. I charge $25 per month, and after six months of operation, this generates approximately $1,250 monthly revenue with minimal ongoing effort.

The core workflow uses Python's BeautifulSoup library to scrape Yelp and Google Maps business data, filtered by city and service type (e.g., "plumbers in Austin"). I run this script daily via a free-tier AWS Lambda function, which triggers at 2 AM UTC. The output gets cleaned with a simple pandas script to standardize addresses and phone numbers, then formatted into a clean HTML email using Jinja2 templates. All emails are sent through a free-tier Mailgun account, which handles up to 5,000 emails monthly.

My most effective tool is a custom Python script I wrote in January 2023. It handles everything from data extraction to email delivery in under 150 lines of code. The script runs without human intervention, and I only check the output once a week to verify formatting. Subscribers pay via Stripe, and I use a simple webhook to trigger the email batch process.

The biggest trade-off is data freshness. Business listings change frequently, so my script sometimes misses new entries or includes outdated information. I compensate by running the scraper twice daily during peak activity hours, but this adds minor server costs. I’ve found that cleaning the data more aggressively (e.g., removing entries without phone numbers) improves subscriber satisfaction, but it also reduces my total list size by about 15%. This means I actively manage the balance between data quality and list growth, accepting that no automation can perfectly capture real-time business changes.
