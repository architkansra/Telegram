# Automation side hustles

# Automating Your Side Hustle: A Practical Guide

I launched my first automation side hustle by writing a Python script that scraped product prices from a niche e‑commerce site and delivered the data to a small retailer on a weekly basis. The client paid $150 per month, and after three months the recurring revenue covered the $200 I spent on a low‑tier VPS and the $10 monthly domain fee. Below is the step‑by‑step workflow I followed, the tools I used, and the concrete numbers that kept the business viable.

## 1. Spot a repeatable task that can be packaged

- Look for a manual, time‑consuming activity that multiple small businesses or individuals perform weekly (e.g., pulling social‑media metrics, aggregating price lists, syncing spreadsheets).
- Validate demand by offering a free sample to a potential client and asking if they would pay for regular delivery.

## 2. Choose the automation method

| Method | When it fits | Typical tools |
|--------|--------------|---------------|
| No‑code workflow | You want a quick MVP without writing code | Zapier, Make (formerly Integromat), n8n |
| Lightweight script | You need fine‑grained control or want to scrape data | Python (requests, BeautifulSoup, Selenium), Node.js (Puppeteer) |
| Hybrid | Combine a script for data extraction with a no‑code connector for delivery | Python + Google Sheets API + Make |

I used Python for data extraction because the target site required handling JavaScript rendering, and Make for sending the results to a Google Sheet that the client could access.

## 3. Build the MVP in under 10 hours

1. **Set up a development environment** – a $5‑per‑month DigitalOcean droplet with Ubuntu, Python 3.11, and a virtual environment.
2. **Write the scraper** – used `requests` for static pages and `Selenium` with ChromeDriver for dynamic content; stored results in a CSV file.
3. **Create a delivery channel** – connected the script to a Google Sheet via the Google Sheets API; the sheet automatically timestamps each row.
4. **Add a payment link** – generated a Stripe Checkout link for $150/month; the webhook confirmed payment before the script ran.
5. **Test end‑to‑end** – ran the script manually, verified the sheet updated, and confirmed the client received the CSV via email.

## 4. Set up recurring execution

- Used `cron` on the droplet to schedule the script every Monday at 09:00 UTC.
- Implemented error handling: if the script fails, it sends a Slack notification and retries once before alerting me.

## 5. Market to a narrow audience

- Joined two niche Discord communities where small e‑commerce owners discussed data needs.
- Posted a short demo video (screen‑recorded) showing the sheet updating automatically.
- Offered a 7‑day trial at $0; after the trial, the client signed up for the full plan.

## 6. Financial snapshot

- **Initial outlay:** $200 (VPS) + $10 (domain) = $210
- **Monthly operating cost:** $10 (VPS) + $5 (Stripe fees) ≈ $15
- **Revenue after 3 months:** 3 clients × $150 = $450
- **Net profit after 3 months:** $450 – (3 × $15) – $210 = $165
- **Hourly earnings:** ~5 hours/week × 4 weeks × 3 months = 60 hours → $
