# Automation side hustles

# Automating Your Side Hustle Income

I have built a side hustle that runs largely without my daily involvement. The core of the business is a small Python script that pulls product information from an e‑commerce API, formats it into a CSV file, and pushes the data into a Google Sheet via the Sheets API. From there, a Zapier workflow triggers a Stripe payment link when a new row appears, and the customer receives an automated email with the download link.

**Step‑by‑step workflow**

1. **Identify the repetitive task** – I noticed that manually copying product listings from a marketplace into a spreadsheet took about five hours each cycle.  
2. **Write the data‑extraction script** – Using Python 3, I employed the `requests` library to call the marketplace endpoint, `BeautifulSoup` to parse HTML, and `pandas` to clean and export the data as CSV.  
3. **Set up the cloud host** – The script runs on a free tier of AWS Lambda, which invokes on a schedule defined in the Lambda console. No server management is required.  
4. **Connect to Google Sheets** – The script authenticates with a service account, reads the spreadsheet ID, and appends the new rows using the `gspread` library.  
5. **Trigger payment automation** – Zapier monitors the Google Sheet for new rows. When a row is added, Zapier creates a Stripe Checkout session and sends the customer an email containing the secure link.  
6. **Collect revenue** – Stripe deposits the payment directly to my bank account; the Zapier workflow logs the transaction ID in the same sheet for bookkeeping.

**Tools and numbers**

- Python 3.11, `requests`, `BeautifulSoup`, `pandas`, `gspread`  
- AWS Lambda (free tier)  
- Google Sheets API (quota‑based, no cost for low volume)  
- Zapier (free plan covers up to 100 tasks per month)  
- Stripe (2.9 % + 30¢ per transaction)

In a typical month, the automation handles roughly 200 product listings, which translates to about three hundred dollars in revenue. The time I spend on the venture after the initial setup is under five hours total, mostly for monitoring logs and updating the script when the marketplace changes its API.

**Honest limitation**

The main trade‑off is the upfront development effort. Building the script, configuring the Lambda schedule, and wiring the Zapier workflow required an initial investment of about ten hours. Once live, the system runs with minimal oversight, but any change in the source API can break the scraper and demand immediate attention, turning a seemingly passive income stream into a maintenance task.

Despite this, the automation provides a reliable supplemental stream that frees up my schedule for higher‑value activities, making it a worthwhile side hustle for anyone willing to invest the initial time.
