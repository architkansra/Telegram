# Automation tips

# Automation Tips for Sustainable Online Earnings

I have built a system that runs automatically to generate online income, and I share the specific steps that keep it reliable.

**1. Centralize data with Google Sheets**  
I keep all lead information, payment status, and content ideas in a single Google Sheet. The sheet contains three tabs: Leads, Payments, and Content Ideas. I use the `=UNIQUE()` function to remove duplicate entries and the `=FILTER()` function to pull only active leads into a separate view.

**2. Connect to email autoresponders via Zapier**  
I created three Zapier Zaps:  
- **Zap A**: When a new row appears in the Leads tab, Zapier adds the contact to ConvertKit.  
- **Zap B**: When a payment row is marked “Completed,” Zapier updates the subscriber’s tag to “Paid.”  
- **Zap C**: When a content idea row receives a “Published” flag, Zapier posts the title to a scheduled Notion page.  

Each Zap uses the built‑in “New Spreadsheet Row” trigger and the “Create Contact” action. I set the filter step to only fire when the “Status” column equals “Active” for Zap A, and “Completed” for Zap B.

**3. Automate content publishing with Make (Integromat)**  
I built a Make scenario that pulls unpublished ideas from the Content Ideas tab, formats them into a Markdown file, and pushes the file to a GitHub repository. The scenario runs every 15 minutes, checks for new rows, and creates a pull request. A GitHub Action then builds the static site and deploys it to Netlify.

**4. Track earnings with a simple Python script**  
I run a daily cron job that reads the Payments tab via the Google Sheets API, sums the “Amount” column, and writes the total to a local CSV file. The script also appends a line to a Google Sheet called “Earnings Log” for historical reference.

**5. Schedule posts with Buffer**  
I connect Buffer to the Netlify site’s RSS feed. Whenever a new article is published, Buffer automatically queues it for posting on Twitter, LinkedIn, and Facebook at predetermined times. The queue updates in real time, so I never need to log in manually.

**Concrete numbers and tools**  
- Google Sheets: 1,200 rows, 3 tabs  
- Zapier: 3 Zaps, 1,500 actions per month  
- Make: 1 scenario, 300 executions per month  
- Python script: processes 1,200 payment rows daily  
- Buffer: 3 social accounts, 2 posts per day  

**One honest limitation**  
The main trade‑off is the upfront configuration time; setting up the three Zaps, the Make scenario, and the Python script required roughly 8–10 hours of focused work. After that, the system runs without manual intervention, but any change to the spreadsheet layout can break a Zap, requiring a quick review and adjustment. This initial investment is the only downside I have encountered.
