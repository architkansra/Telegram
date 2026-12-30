# Automation side hustles

# Automation Side Hustles: Building Passive Income with Code

I have turned repetitive tasks into revenue streams by automating everything from data scraping to email outreach. The core idea is simple: identify a manual process that small businesses or individuals perform regularly, build a lightweight script or workflow to handle it, and charge a recurring fee for the service.

## 1. Web‑Scraping Market Reports  

I built a Python script using **Scrapy** that pulls pricing tables from three niche e‑commerce sites every day. The scraper extracts product name, price, and stock status, then pushes the data into a **Google Sheet** via the **gspread** library. I package the sheet as a downloadable CSV and sell it to market‑research freelancers for **$250 per month**.  

- **Setup time:** ~10 hours (install Scrapy, configure proxies, test the crawl).  
- **Maintenance:** ~2 hours each week (adjust selectors when a site layout changes, monitor for blocks).  
- **Limitation:** The service depends on the target sites remaining static; any major redesign forces a quick rewrite, which temporarily halts revenue.

## 2. Social‑Media Scheduling for Niche Communities  

Using **Make.com** (formerly Integromat) I created a scenario that logs new blog posts from a WordPress site, fetches a pre‑written caption from a Google Doc, and posts to **Twitter**, **LinkedIn**, and **Facebook** via their APIs. I charge a flat **$150 per month** for unlimited posts up to 30 per week.  

- **Setup time:** ~6 hours (connect accounts, design the scenario, test each platform).  
- **Maintenance:** ~1 hour weekly (review post performance, update captions).  
- **Trade‑off:** The platform limits the number of API calls per month; exceeding the quota requires an upgrade, which reduces profit margin.

## 3. Automated Cold‑Email Outreach  

I wrote a Python script that reads a CSV of target contacts, personalizes each email with a template stored in **Jinja2**, and sends via the **Mailgun** API. The script runs on a cheap **DigitalOcean** droplet and logs delivery stats in a **PostgreSQL** table. I bill clients **$0.10 per verified lead**, with typical monthly earnings of **$400**.  

- **Setup time:** ~8 hours (design template, verify email deliverability, set up bounce handling).  
- **Maintenance:** ~1.5 hours weekly (clean the CSV, tweak subject lines, monitor spam complaints).  
- **Limitation:** Email providers impose sending limits; scaling beyond a few hundred emails per day requires additional infrastructure, increasing cost.

## 4. Custom Data‑Entry Bots  

For e‑commerce sellers I built a **Selenium** bot that logs into a supplier portal, extracts order details, and fills a **Shopify** order import CSV. The bot runs on a schedule and emails the completed file to the seller. I charge **$75 per order batch** (up to 50 orders).  

- **Setup time:** ~5 hours (configure login flow, map fields, test with sample data).  
- **Maintenance:** ~1 hour weekly (handle CAPTCHA updates, adjust for UI changes).  
- **Trade‑off:** The bot can break when the supplier changes their login page; each fix may take 30 minutes to an hour, temporarily pausing income.

## 5. Simple API Wrappers  

I created a lightweight **Node.js** wrapper around a third‑party weather API, exposing a JSON endpoint
