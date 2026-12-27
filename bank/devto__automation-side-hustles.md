# Automation side hustles

# Automation Side Hustles

I have turned repetitive manual tasks into a steady stream of income by building automated workflows for small businesses and solopreneurs. Here’s how I do it, step by step, with the exact tools and numbers I use.

## Identify the repetitive task

I start by asking a client what eats up their time each week. Common examples are:

- Exporting data from a form to a spreadsheet  
- Sending follow‑up emails after a purchase  
- Posting content to multiple social platforms  

I quantify the time spent: a typical client may spend 4–6 hours per week on each task.

## Choose the automation platform

I rely on two main platforms that balance ease of use with power:

- **Make.com** (formerly Integromat) – visual flow builder, supports unlimited scenarios on the free tier and scales to 1,000 operations per month on the paid plan.  
- **Zapier** – simpler trigger‑action model, 100 tasks per month on the free tier, 2,000 tasks on the Starter plan.

I usually start with Make.com because its router lets me combine multiple steps in a single scenario, which reduces the number of paid operations I need.

## Map the workflow

I sketch the process on paper first:

1. Trigger – new form entry (Google Forms, Typeform, or a webhook).  
2. Action – look up or create a record in Airtable.  
3. Action – add a row to Google Sheets for reporting.  
4. Action – send an email via Gmail or Outlook.  
5. Optional – post to Slack or a Facebook page using a webhook.

I then build the scenario in Make.com, using the pre‑made modules for each service. For example, the “Google Forms” module captures the payload, the “Airtable” module finds or creates a record, and the “Send an Email” module uses a template that pulls the client’s name and order details.

## Test and iterate

I run the scenario with a handful of dummy entries. I check:

- Data integrity (does the Airtable record match the spreadsheet row?)  
- Email deliverability (spam score, correct placeholders)  
- Error handling (use the “Error handler” module to log failures to a separate sheet).

If a step fails, I add a “filter” or “router” to branch the flow, ensuring the automation never breaks the client’s existing processes.

## Deploy and bill

Once the scenario works flawlessly, I give the client a short video walkthrough and a one‑page cheat sheet. My standard rate for a basic end‑to‑end workflow is $250, which covers up to 10 hours of my time (including setup, testing, and documentation). For more complex integrations — such as adding API calls with Python scripts — I charge $400.

In the past six months I have delivered 34 workflows, netting approximately $9,100 in revenue while spending an average of 6 hours per project.

## Tools and numbers I use daily

- **Make.com** – visual scenario builder, 1,000 operations/month on the paid plan.  
- **Airtable** – database backend, 5,000 records per base on the free tier, unlimited on the paid plan.  
- **Google Sheets** – reporting layer, used for audit logs and client dashboards.  
- **Python (pandas, schedule)** – for custom data cleaning or cron‑style tasks that Make.com cannot handle natively.  
- **Zapier** – for simple trigger‑action needs when Make.com is overkill, e.g., “New Stripe payment → Add row to Air
