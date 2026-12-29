# Automation side hustles

# Automating Your Side Hustle Income

I started by mapping out the repetitive tasks that ate up my limited free time. The first step was to create a simple workflow that pulls product listings from an e‑commerce API and writes the data to a Google Sheet. Using Python’s `requests` library and the `gspread` client, I wrote a script that fetches 200 items in under a minute and appends them to the sheet. The whole process runs on a $5 DigitalOcean droplet, which I access via SSH and let the script execute as a background job.

Next, I connected the sheet to a Zapier automation. When a new row appears, Zapier triggers a Slack notification and updates a Trello card. This eliminates the need to manually check the sheet several times a day. In my experience, the Zapier workflow saves roughly five hours of manual checking each month.

To add a revenue stream, I built a small Python service that monitors price changes on five competitor sites. The script uses `BeautifulSoup` to scrape the relevant HTML elements and stores the current price in the same Google Sheet. When the price drops more than 10 %, the service sends an email via SendGrid, prompting me to list the item on a marketplace. Over the past three months, this approach has generated an extra $250 in sales, with minimal ongoing effort.

A concrete limitation I’ve encountered is that any change in the API structure of the source sites can break the scraping logic, requiring me to adjust selectors and retest the script. This maintenance overhead is the trade‑off for the automation’s scalability; the system works smoothly as long as the underlying pages stay consistent.

The tools I rely on are:

- Python 3.11 with `requests`, `gspread`, `beautifulsoup4`, and `sendgrid`
- Google Sheets as the central data store
- Zapier for connecting the sheet to Slack and Trello
- A low‑cost DigitalOcean droplet for hosting the script

By breaking the workflow into discrete, automated steps and using the above tools, I’ve turned a handful of manual chores into a self‑sustaining side income. The main drawback is the need for periodic checks when a source site updates its layout, but the time saved on the core tasks far outweighs that occasional upkeep.
