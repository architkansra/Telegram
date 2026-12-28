# Automation side hustles

# Automating Your Side Hustle Income

I run a small automation side hustle that brings in a steady $350 in additional income, and I’ll walk you through exactly how I set it up.

## 1. Pick a niche with repeatable data

I focus on price‑comparison alerts for niche e‑commerce products. The market is small enough that a handful of alerts can attract paying users, and the data is publicly available on product listing pages.

## 2. Build a scraper

I wrote a Python script using **BeautifulSoup** that runs on a $5‑per‑month DigitalOcean droplet. The script:

- Requests the target product page with **requests**.
- Parses the HTML to extract the product title, price, and timestamp.
- Writes the data as a new row in a Google Sheet via the **Google Sheets API** (service‑account key).

The script runs once every 6 hours via a simple **cron** job, costing virtually nothing beyond the droplet fee.

## 3. Store and monitor the data

All rows land in a Google Sheet titled “Price Alerts”. I set up a **Google Apps Script** that watches for new rows and posts a formatted message to a private **Discord** channel using a webhook URL. The script also adds a column that flags rows where the price has moved more than 5 % since the last check, which triggers an extra notification.

## 4. Create the subscription service

I use **Zapier** to connect the Discord webhook to a **Stripe** payment link. When a user clicks the link and completes a $5 payment, Zapier adds the user’s Discord ID to a “Subscribers” sheet. The Zap then tags the user’s rows in the price‑alert sheet so the script knows which alerts they are entitled to receive.

## 5. Deliver value

Every time a flagged row appears, the Discord bot posts a concise alert:

```
🔔 Price alert: Widget X – $23.45 (↑5 %)
```

Subscribers get these alerts instantly on their phones, which justifies the $5 fee.

## 6. Numbers and tools recap

- **VPS**: DigitalOcean droplet, $5/month
- **Scripting language**: Python 3.11
- **HTML parsing**: BeautifulSoup 4.12
- **Data storage**: Google Sheets (API v4)
- **Automation platform**: Zapier (Free tier + Stripe integration)
- **Notification channel**: Discord webhook
- **Payment processor**: Stripe (2.9 % + 30¢ per transaction)
- **Subscribers**: 70 active users
- **Monthly revenue**: $350 (70 × $5)

## 7. Honest limitation

The biggest trade‑off is maintenance. Whenever the target site changes its HTML structure, the BeautifulSoup selectors break, and I must spend several hours updating the script. To keep the workload manageable, I limit the automation to niches where the page layout is stable, and I allocate no more than 4 hours per month to monitoring and fixing breakages.

---

By following these concrete steps and using the specific tools listed, you can replicate a reliable automation side hustle that generates recurring income without needing to be online at any particular moment.
