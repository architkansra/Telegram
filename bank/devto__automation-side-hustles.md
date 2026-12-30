# Automation side hustles

# Automating Your Side Hustle Income

I discovered that a handful of repetitive tasks can be automated with just a few tools, turning a modest side hustle into a reliable extra income stream. Below is the exact workflow I use, with concrete numbers, specific tools, and step‑by‑step actions that keep the process running without constant manual oversight.

## 1. Identify the repetitive tasks  
- List every manual action you perform at least three times per week.  
- Example tasks: collecting product prices from five e‑commerce sites, updating a Google Sheet with new leads from a Typeform, and sending a weekly summary email to a client.  
- I focus on tasks that consume 30 minutes to 2 hours each time they’re done.

## 2. Choose the automation platform  
- For low‑code solutions, I use **Zapier** (free tier supports up to 100 tasks per month).  
- For more complex logic, I write **Python** scripts (3.11) using **pandas** and **requests** libraries.  
- I store intermediate data in **Google Sheets** (shared with a client) and **Airtable** for relational tracking.

## 3. Build the first workflow (example: price scraper)  
1. **Set up a Python script** that logs into each site, extracts the price field, and writes a row to a Google Sheet.  
   - Script runs on a free **GitHub Actions** schedule (once daily at 02:00 UTC).  
   - Uses `pandas` to append data to the sheet via the Google Sheets API.  
2. **Test the script** with a single product from each site. Verify that the sheet shows the correct price and that no duplicate rows are created.  
3. **Deploy** the script to the scheduled job.  

*Result*: The script saves roughly 3 hours of manual browsing each week, allowing me to focus on client outreach.

## 4. Automate lead capture (example: Typeform → Airtable)  
1. Create a **Zap**: “New Typeform response → Create record in Airtable”.  
2. Map the form fields (name, email, interest) to Airtable columns.  
3. Add a **filter** step that only passes responses where the “interest” field equals “consulting”.  
4. Turn on the Zap.  

*Result*: New leads appear in Airtable within seconds, eliminating the 15‑minute manual copy‑paste step I used to do.

## 5. Schedule the weekly summary email  
- Use **Google Apps Script** attached to the Google Sheet that aggregates the data.  
- Script runs every Monday at 08:00 UTC, pulls the latest rows, formats a markdown summary, and sends it via **Gmail** using the built‑in `MailApp.sendEmail` function.  

*Result*: I receive a ready‑to‑send email each week without opening the sheet manually.

## 6. Monitor and maintain  
- Set up a **Make.com** scenario that checks the success status of the daily Python job. If a run fails, it sends a Slack notification to my phone.  
- Review the Slack channel weekly to address any site‑login changes or API rate limits.  

## Honest limitation / trade‑off  
The biggest trade‑off is the initial time investment: building the first automation can take 5–10 hours, which delays the first measurable earnings. Once the workflow is live, maintenance is light, but any change in the source website’s HTML structure requires a quick script update, adding occasional recurring effort.

---

By following these concrete steps—identifying repetitive
