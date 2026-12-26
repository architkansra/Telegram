# Automation side hustles

:

# Automation Side Hustles

I run an automation side hustle that extracts product listings from niche marketplaces and republishes them on a curated newsletter. The workflow is built with Python, uses the BeautifulSoup library for parsing HTML, and a headless Chrome instance via Playwright for sites that require JavaScript. The script is scheduled with cron on a $5 per month DigitalOcean droplet, and the newsletter is delivered through Mailchimp's API. I track revenue in a Google Sheet that logs each sale, and over time the side hustle consistently brings in roughly $300 per month.

## Step‑by‑step setup

1. **Choose a niche** – I selected a vertical with high‑value, low‑competition products (e.g., specialty gardening tools). This focus keeps the data extraction simple and the audience engaged.

2. **Write the scraper** – Using Python 3.11, I create a script that:
   - Sends HTTP requests with `requests` for static pages.
   - For dynamic pages, launches a headless Chrome instance with Playwright, waits for the product grid to load, then extracts title, price, and link.
   - Parses the HTML with BeautifulSoup and stores the data as JSON.

3. **Store the data** – The JSON output is appended to a Google Sheet via the Google Sheets API. The sheet also contains a “last_updated” timestamp so I can spot stale listings.

4. **Schedule the run** – A cron job on the droplet runs the script daily at 02:00 UTC. The job logs stdout and stderr to separate files for troubleshooting.

5. **Automate the newsletter** – A second script reads new rows added since the last run, formats a simple HTML email with Mailchimp’s API, and sends it to a subscriber list of about 500 people. The API key is stored in a GitHub secret.

6. **Monetize** – The newsletter includes affiliate links for each product. When a subscriber clicks and makes a purchase, the affiliate network records the commission. I set a threshold of $10 in the affiliate dashboard before requesting a payout.

## Tools and services I use

- **Programming language**: Python 3.11
- **HTML parsing**: BeautifulSoup 4
- **Browser automation**: Playwright (headless Chromium)
- **Scheduling**: cron on a $5 DigitalOcean droplet
- **Data storage**: Google Sheets API (free tier)
- **Email delivery**: Mailchimp API (up to 2,000 contacts on the free plan)
- **Version control**: GitHub (private repository)
- **CI/CD**: GitHub Actions to run a smoke test on each push

## Honest limitation

The biggest trade‑off is maintenance. Whenever a marketplace changes its page layout, the selectors in the scraper break, causing the script to miss new listings until I update the parsing logic. This means I must spend several hours each month debugging and testing, which can temporarily halt earnings.

## Why it works as a side hustle

- **Low upfront cost** – The droplet and API usage stay under $10 per month.
- **Scalable** – Adding more niches only requires duplicating the script and adjusting the URL parameters.
- **Passive income** – Once the cron job is live, the system runs without daily hands‑on effort.
- **Skill building** – I sharpen web‑scraping, API integration, and basic DevOps skills that are valuable for larger freelance projects.

If you’re comfortable with a bit of Python and want a hands‑off revenue stream, this automation side hustle can be set up in a weekend and continue generating income for months ahead.

# Automation Side Hustles

I run an automation side hustle that extracts product
