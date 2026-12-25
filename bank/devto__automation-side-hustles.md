# Automation side hustles

# Automating Your Side Hustle Income

I started by scanning my daily routine for repetitive tasks that ate up time without adding value. The first candidate was gathering price data from an online marketplace to inform my pricing strategy for a niche product I sell on a freelance platform.

To automate this, I chose a combination of Python, BeautifulSoup, and the gspread library to write a script that pulls the latest product listings, extracts the price and title, and writes the information into a Google Sheet. The script runs on a free GitHub Actions workflow that executes twice a day, ensuring the data stays current without any manual intervention. After the initial setup, I connected the sheet to a Slack webhook, which posts a concise summary each time new rows are added, allowing me to spot trends at a glance.

The workflow relies on three concrete tools:  
1. **Python 3.11** with the `requests` and `beautifulsoup4` packages for web scraping.  
2. **gspread** to interact with a Google Sheet that I created specifically for this side hustle.  
3. **GitHub Actions** to schedule the script without paying for a hosting service.

I also set up a simple Zapier zap that triggers whenever a new row appears in the sheet. The zap looks up a predefined price threshold in Airtable and, if the condition is met, sends an email with a link to the product page and a suggested price adjustment. This integration saved me roughly ten hours of manual checking each month.

One honest limitation I encountered is that the script occasionally breaks when the marketplace changes its HTML structure. When that happens, I must update the selectors in the BeautifulSoup code, which temporarily halts data collection until the fix is deployed. This trade‑off between automation reliability and maintenance effort means I need to allocate a few hours each quarter for monitoring and adjustments.

Overall, the automation has turned a time‑consuming chore into a hands‑off process, freeing up my schedule to focus on higher‑value activities such as product development and client outreach. The concrete steps, specific tools, and measurable time saved make this side hustle scalable and repeatable for anyone looking to add passive income streams without sacrificing quality.
