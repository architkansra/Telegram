# Automation side hustles

# Automation Side Hustles

I built a side hustle by automating a repetitive data‑gathering task for a niche e‑commerce audience. The whole workflow runs on a cheap virtual machine and a handful of free tools, and it generates a steady stream of passive income without requiring daily manual effort.

## The setup

1. **Data source** – I used the public product feed of a popular marketplace. The feed is a CSV file updated twice daily.
2. **Scraper** – I wrote a Python script with **BeautifulSoup** that parses the CSV, extracts the product title, price, and URL, and writes the results to a **Google Sheet** via the **gspread** library. The script processes 500 rows in under 30 seconds.
3. **Trigger** – A **GitHub Actions** workflow runs the script automatically at 02:00 UTC each day. The workflow is defined in a single YAML file and costs nothing beyond the free tier of the repository.
4. **Transformation** – After the data lands in the sheet, a simple **Google Apps Script** cleans the price field (removes currency symbols) and adds a calculated “profit margin” column using a static cost value of $15 per item.
5. **Distribution** – I connected the sheet to **Zapier** (free plan) which watches for new rows. When a row is added, Zapier creates a tweet on my account with the product title, price, and a short affiliate link. The tweet is posted via the **Twitter API** using the **tweepy** library.
6. **Monetization** – The affiliate program pays a 5 % commission on each sale. With an average of 10 sales per week, the side hustle nets roughly $200 per cycle.

## Concrete steps I followed

- **Step 1:** Open a new GitHub repository, add a `requirements.txt` containing `beautifulsoup4`, `gspread`, `oauth2client`, `tweepy`, and `requests`.
- **Step 2:** Create a Google Cloud project, enable the Google Sheets API, and generate OAuth credentials. Store the JSON key as a secret in GitHub.
- **Step 3:** Write `scrape.py` to read the CSV URL, parse rows, and push data to the sheet using the service account.
- **Step 4:** Add a `workflow.yml` file in `.github/workflows/` that runs `python scrape.py` on the scheduled trigger.
- **Step 5:** In the Google Sheet, open **Extensions → Apps Script** and paste a script that formats the price and calculates margin.
- **Step 6:** In Zapier, create a “New Row in Google Sheet” trigger, then add a “Create Tweet” action. Map the fields and test the flow.
- **Step 7:** Apply for the affiliate program, generate a short link for each product, and store the link in a separate column of the sheet.
- **Step 8:** Verify that each new row triggers a tweet; check the affiliate dashboard weekly to confirm commissions.

## Tools and costs

| Tool | Purpose | Monthly cost |
|------|---------|--------------|
| GitHub (free tier) | Host code and schedule jobs | $0 |
| Google Cloud (free tier) | OAuth credentials for Sheets API | $0 |
| Google Sheets | Data storage and simple calculations | $0 |
| Zapier (Free plan) | Connect sheet to Twitter | $0 |
| Virtual machine (e.g., DigitalOcean droplet) | Run the script if not using GitHub Actions | $5 |

The only recurring expense is the $5 virtual machine, which keeps the script running even when GitHub Actions limits are reached.

##
