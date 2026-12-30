# Automation side hustles

# Automating Side Hustles for Consistent Income

I have built several automation side hustles that generate steady extra income, and I’ll walk you through the process I use.

First, I pick a niche with repeatable demand, such as extracting product prices from e‑commerce sites. I use Python with the requests library and BeautifulSoup to pull the data, then store it in an Airtable base. Next, I set up a cloud function on Google Cloud Run that runs the scraper every 12 hours via a scheduled trigger. The function writes the new rows to the Airtable base and sends a Slack notification when the price change exceeds 5%.

To monetize, I join the affiliate program of the product and embed a link in a simple WordPress blog that displays the live price table. Each time a visitor clicks the link and makes a purchase, I earn a commission. In the past month, the blog attracted about 2,000 visitors and generated $480 in affiliate revenue, while the cloud function costs roughly $15 per month in compute fees.

I also run a small service that automates Instagram post scheduling for niche influencers. I use a Python script with the Instagram Graph API, a PostgreSQL database to keep track of post IDs, and a cron job on a DigitalOcean droplet that publishes posts at preset times. The service charges $75 per client per month, and after setting up the initial workflow I spend about 3 hours per week monitoring the job queue.

A key limitation is that the initial development phase can take 20‑30 hours of focused work, which may be a barrier for beginners. The trade‑off is that once the pipeline is live, maintenance is minimal, but any API policy change can break the scraper and require a quick fix.
