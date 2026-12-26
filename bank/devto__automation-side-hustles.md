# Automation side hustles

# Automating Side Hustles for Consistent Income

I’ve built several automation side hustles that generate a reliable stream of income without requiring my constant presence. Below is the exact workflow I follow, the tools I use, the numbers I track, and the single limitation I’ve learned to live with.

## 1. Choose a High‑Value, Low‑Maintenance Niche  

I look for data or services that are in demand but are labor‑intensive to collect manually. A niche that works well is **job‑title salary data** from public job boards. The information is structured, the source sites allow crawling, and buyers (recruiters, analysts) are willing to pay a recurring fee for up‑to‑date numbers.

## 2. Build the Scraper  

**Tools:** Python 3, `requests`, `BeautifulSoup`, `pandas`, and a small `Docker` container for isolation.  

**Steps:**  

1. **Write the script** – fetch each job‑listing page, parse the title, location, and salary range, and append the rows to a `pandas.DataFrame`.  
2. **Schedule execution** – I use GitHub Actions to run the script nightly; the workflow costs $0 because it leverages the free tier.  
3. **Store the data** – the DataFrame is written to a CSV file, which is then uploaded to an Airtable base via its API. Airtable costs $10/month for the plan I use.

## 3. Create a Subscription Product  

**Tools:** Stripe for payments, a simple webhook endpoint on Render (the free tier covers it), and a Stripe‑linked email list in MailerLite.  

**Steps:**  

1. **Set up a Stripe product** – price it at $30 per month.  
2. **Connect Stripe to Render** – when a payment succeeds, Stripe fires a webhook that triggers a Render function to add the subscriber’s email to MailerLite.  
3. **Send a monthly CSV** – MailerLite automation emails the latest CSV file to each subscriber.  

**Numbers I track:**  

- **Subscribers:** 20 (stable over the last six months)  
- **Monthly revenue:** $600  
- **Operating cost:** $15 (Airtable + Render)  
- **Net profit:** ~$585 per month  

## 4. Automate Delivery & Monitoring  

I use a small Python script that runs on a schedule (via GitHub Actions) to:  

- Pull the newest CSV from Airtable  
- Verify row count and schema integrity  
- Email the file to all subscribers  

If the script fails, I receive a Slack notification, which lets me address the issue within hours.

## 5. Honest Limitation  

The biggest trade‑off is **maintenance**: when a job board changes its HTML structure, the scraper breaks. Fixing it can take a few hours of manual debugging, and during that window the service is down, which temporarily reduces revenue. I mitigate this by keeping the scraper modular and version‑controlling it in a private GitHub repo, so I can roll back quickly.

---

By following these concrete steps — selecting a niche, building a Python scraper, storing data in Airtable, handling payments with Stripe, and automating delivery — I run a side hustle that consistently brings in several hundred dollars each month while requiring only a few hours of weekly oversight. The process is repeatable, and the only real constraint is the occasional need to update the scraper when source sites change.
