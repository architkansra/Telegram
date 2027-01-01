# Automation tips

# The Automation Setup That Runs While I Sleep

I built my first online-earning automation because I was tired of copying form entries into a spreadsheet by hand. Now I use Make to watch a specific Gmail label, parse the incoming order details with an email parser module, and push them into a Google Sheet that calculates commission splits. The whole thing cost me $9 a month at the start, and it handles about 120 transactions per cycle without me touching it.

Here is the exact flow: First, a customer fills out a Typeform. Second, Typeform sends the data to Make via webhook. Third, Make checks the email address against a master list in Airtable. Fourth, if the address exists, it creates a row in Google Sheets and sends a confirmation email through Gmail. If it does not exist, it flags the row for manual review. I check the flagged rows once daily, which takes under ten minutes.

The honest limitation is that every API connection is a potential failure point. When a service changes its authentication or webhook format, the automation breaks silently, and I do not always notice until a customer complains. I now keep a backup manual process for the top three revenue steps so I am not fully dependent on the automation working perfectly.
