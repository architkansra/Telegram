# Automation side hustles

# Automating Your Side Hustle Income

I started a side hustle that runs mostly on its own, using a handful of tools and a short script. The goal was to generate extra cash without adding hours to my week.

## The Hustle

I built a “price‑drop alert” service for a niche product category — vintage vinyl records. When a record’s price falls below a threshold I set, subscribers get an email with an affiliate link. If they buy, I earn a commission.

## Concrete Steps

1. **Pick a niche and affiliate program** – I chose vintage vinyl and signed up for Amazon Associates. The program pays a fixed percentage per sale, and the market is small enough to rank quickly.

2. **Set up a cheap compute host** – I use a $5‑per‑month DigitalOcean droplet. It runs a Linux VM that can execute a script on a schedule.

3. **Write the scraper** – A Python script using `requests` and `BeautifulSoup` pulls the current price from the retailer’s product page. The script extracts the price, compares it to the user‑defined threshold, and flags a drop of more than 10 %.

4. **Schedule the run** – A cron job on the droplet runs the script at 02:00 UTC each day. The job is lightweight; it finishes in under a minute.

5. **Send the alert** – When a drop is detected, the script calls the SendGrid API (free tier) to email the subscriber list. The email includes the product link with my affiliate tag.

6. **Collect leads** – I created a one‑page site on Carrd, which captures email addresses via a simple form that posts to Google Sheets. The sheet is the source for the email list.

7. **Drive traffic** – I post a short, value‑focused comment in a relevant subreddit once a week, linking to the landing page. No paid ads are used; the community provides steady, organic traffic.

## Tools and Numbers

- **Python 3.11** – the language for the scraper.  
- **BeautifulSoup 4** – HTML parsing.  
- **SendGrid** – email delivery (free up to 100 emails/day).  
- **DigitalOcean Droplet** – $5/month, 1 CPU, 1 GB RAM.  
- **Google Sheets** – free spreadsheet for subscriber data.  
- **Carrd** – free plan for the landing page.  

The hustle requires about 5 hours of initial setup and roughly 2 hours per month for maintenance (updating the script if the retailer changes its page layout). It currently generates around $250‑$300 in affiliate revenue each month, with a profit margin of roughly 70 % after hosting costs.

## Honest Limitation

The biggest trade‑off is the need for occasional manual updates. When the retailer changes its HTML structure, the scraper breaks and I must rewrite the selectors. This means the side hustle is not fully “set‑and‑forget”; it demands a modest amount of ongoing attention.

## Why It Works

Because the work is automated, the time I spend on it is limited to the initial build and the occasional fix. The revenue stream scales with the size of the subscriber list, not with the hours I can devote each week. It demonstrates that a small, well‑targeted automation can turn a niche interest into a steady supplemental income.
