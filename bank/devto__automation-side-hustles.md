# Automation side hustles

# Automating Side Hustles: A Practical Blueprint

I launched my automation side hustle by targeting a repetitive task that ate up several hours each week for small business owners: pulling property listings from a public directory and delivering a clean spreadsheet.

## Choose a niche with clear, repeatable data

I focused on residential property listings because the source page displayed each entry in a predictable HTML pattern. The niche mattered: the data had to be publicly accessible, and the format had to be stable enough to parse without breaking.

## Build the extraction script

1. **Language and libraries** – I used Python 3 with `requests`, `BeautifulSoup`, and `pandas`.  
2. **Authentication** – The site required a simple login; I captured the session cookie after a manual login once, then reused it in the script.  
3. **Parsing logic** – I wrote a loop that iterated over each listing container, extracted the address, price, square footage, and listing date, and stored the results in a list of dictionaries.  
4. **Output** – The list was written to a CSV file, which I later imported into a Google Sheet via the Sheets API.

The script processed 200 listings in under 5 minutes on a modest laptop, and the resulting CSV was automatically synced to a client’s Google Sheet.

## Package the service

I created a one‑page landing site using a static HTML generator, hosted on a free tier of a cloud provider. The site listed the deliverables: a CSV file refreshed daily, a summary dashboard in Google Sheets, and a brief email notification.

Pricing was set at $150 per month per client, based on the average time saved (approximately 4 hours of manual data entry). I offered a three‑day trial where the first run was free, then the client opted into the monthly plan.

## Automate delivery

To keep the workflow hands‑off, I deployed the script as an AWS Lambda function. The Lambda was triggered by a CloudWatch event set to run at 02:00 UTC each day (the exact hour was chosen to avoid peak traffic). Inside the function:

* The script fetched the latest listings, generated the CSV, and wrote it to a temporary S3 bucket.  
* A separate Lambda invoked the Google Sheets API, appended the new rows, and sent a concise email via SES with a link to the updated sheet.

This architecture required no ongoing server management; the only manual step was updating the selector values when the source site changed.

## Scale and maintain

Adding a second client meant duplicating the Lambda configuration and adjusting the input URL. I used a configuration file stored in S3 to map each client to its own URL and output location, which reduced duplication and simplified updates.

Weekly maintenance consisted of:

* Reviewing the log files for parsing errors (average of 30 minutes).  
* Updating the HTML selectors when the source site layout shifted (approximately 2 hours per major change).  

Overall, the side hustle required roughly 3 hours of weekly attention after the initial setup.

## Honest limitation

The biggest trade‑off is the upfront development time versus delayed revenue. Building a reliable extraction pipeline took about 20‑30 hours of coding and testing before the first client payment was received, which postponed cash flow. Once operational, the ongoing maintenance is modest, but any change in the source website can cause downtime until the selectors are corrected.

## Key takeaways

* Target a task that is repetitive, publicly available, and has a clear output format.  
* Use a language you’re comfortable with and leverage existing APIs (Google Sheets, email services) to reduce custom code.  
* Deploy as a serverless function to eliminate hardware upkeep.  
* Price the service based on the time saved for
