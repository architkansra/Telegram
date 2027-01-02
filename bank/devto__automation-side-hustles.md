# Automation side hustles

# Automating Your Side Hustle

I have built a small automation side hustle that runs on a handful of tools and scripts. The core idea is to take repetitive tasks that you already perform and let a computer handle them for you.

**Step 1 – Identify the repetitive work**  
I look for tasks that take at least 15 minutes each time and happen more than twice a week. Examples include posting to multiple social platforms, updating a spreadsheet, or pulling data from an API.

**Step 2 – Choose a connector**  
I use Zapier’s free tier for simple “if‑this‑then‑that” flows, and Make (formerly Integromat) for more complex branching logic. For custom logic I write a short Python script that runs on a free Heroku instance.

**Step 3 – Build the workflow**  
In Zapier I create a “Zap” that triggers when a new row is added to a Google Sheet, then calls the Twitter API to post the content, and finally adds a confirmation row back to the sheet. In Make I set up a scenario that watches a Discord channel, extracts the message text, and pushes it to a Notion page. My Python script reads a CSV, formats the rows, and posts them to a Reddit community via the Python‑Reddit API.

**Step 4 – Automate the trigger**  
I schedule the Google Sheet update with a simple Google Apps Script that runs every morning at 7 am. The Python script is triggered by a webhook from the Google Sheet, so no manual click is needed.

**Step 5 – Monitor and adjust**  
I check the Zapier dashboard once a week for any “Task History” errors. If a connector changes its API, I update the script and redeploy to Heroku. The whole system runs with less than 5 hours of my time each month.

**Results**  
I earn about $400 per month from the side hustle, and I spend roughly 6 hours setting it up initially. The automation frees up time that I can allocate to higher‑value activities like creating content or offering consulting.

**Limitation**  
The biggest trade‑off is the initial learning curve; mastering the integration platforms and writing reliable scripts takes time before the hustle becomes truly hands‑off. Once the system is stable, maintenance is minimal, but any API change can cause a temporary outage that requires quick fixes.
