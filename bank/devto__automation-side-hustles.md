# Automation side hustles

# Automation Side Hustles

I run a side hustle that turns repetitive digital tasks into a steady stream of passive income. The core of my setup is a small Python script that pulls product data from a public API, formats it into markdown, and pushes the content to a WordPress site via the WP REST API. A Zapier workflow then notifies me on Slack when a new post is live, and an Airtable base tracks earnings from affiliate links.

## How I built it

1. **Choose a niche with recurring demand** – I focused on home office ergonomics because the market is broad and the products have high affiliate commissions.  
2. **Find a data source** – The “Product Hunt” API provides JSON feeds of newly launched tools. It’s free, requires an API key, and returns a consistent structure.  
3. **Write a Python scraper** – Using Python 3.11, I imported `requests` and `beautifulsoup4`. The script runs on a cheap DigitalOcean droplet (1 vCPU, 1 GB RAM) and fetches the API every 6 hours. It extracts title, description, and a link, then writes a markdown file with a front‑matter block for Jekyll.  
4. **Automate publishing** – A Zapier “Zap” watches the folder on the droplet via a webhook. When a new markdown file appears, the Zap triggers a `curl` request to the WP REST endpoint, posting the article with the “draft” status. I set the status to “publish” after a quick manual review, which takes less than a minute.  
5. **Monetize with affiliate links** – Each product entry includes my affiliate ID (Amazon, ShareASale). I use a simple Python function to insert the link after the description. Click‑through data is stored in an Airtable base via its API, giving me a real‑time view of earnings.  
6. **Track performance** – Google Analytics shows pageviews, while the Airtable base aggregates affiliate clicks and revenue. I check the dashboard once a week to adjust topics that perform best.

## Concrete numbers

- **Setup cost**: $10 per month for the droplet, $0 for the API and Zapier free tier (up to 100 tasks).  
- **Time investment**: Initial script development took 8 hours; ongoing maintenance is about 2 hours per week.  
- **Revenue**: After three months, the site generated an average of $350 per month from affiliate commissions, with a 2 % conversion rate on traffic.  
- **Traffic**: Approximately 2,000 unique visitors per month, mostly organic search from long‑tail keywords.

## One honest limitation

The biggest trade‑off is the upfront time required to create the scraper and configure the Zapier workflow. While the day‑to‑day upkeep is minimal, the initial effort means the income isn’t truly “passive” until the system is fully automated. If you’re looking for a completely hands‑off model, you’ll need to invest in learning the involved tools first.

## Alternative approach for lower technical barriers

If you prefer a no‑code route, I also run a “list‑building” side hustle using Make.com. The scenario pulls a CSV of leads from a Google Sheet, enriches each email with a Clearbit lookup, and adds the contact to a Mailchimp list. A weekly email campaign promotes a digital product I sell on Gumroad. This setup costs $0 – $5 per month and requires only a few clicks to configure, but the profit margin is lower because the product price is $10 – $15 and the conversion rate hovers around
