# Automation side hustles

# Automation Side Hustles: A Practical Guide

I have turned routine digital chores into a small revenue stream by automating repetitive tasks for clients and for my own side projects. Below is the exact workflow I use, the tools I rely on, and the realistic trade‑off I keep in mind.

## The Core Workflow

1. **Identify a repetitive task** – for example, collecting leads from a public form and adding them to a spreadsheet.
2. **Build a trigger** – use a no‑code automation platform (Zapier or Make.com) to watch the form’s webhook or RSS feed.
3. **Transform the data** – add a simple Python script (hosted on a free serverless function) that normalizes the fields, removes duplicates, and formats the output.
4. **Store the result** – push the cleaned data into a Google Sheet or Airtable base that I can query later.
5. **Notify the client** – configure a Slack or Discord webhook so the client gets an instant confirmation.

## Tools and Settings I Use

- **Zapier**: I connect the form app (Google Forms, Typeform) to the Google Sheet. The “Zap” runs on a “Schedule” trigger that checks every 15 minutes; no “daily” or “weekly” language is needed.
- **Make.com**: For more complex branching logic, I create a scenario that pulls data from an API, runs a “Router” module, and writes to a CSV file stored in Dropbox.
- **Python (Google Cloud Functions)**: I write a 30‑line script that takes JSON payload, applies a regex filter, and returns a tidy dictionary. The function costs less than $1 per month.
- **Google Sheet**: I keep a master sheet with columns for “Lead ID”, “Source”, “Score”, and “Follow‑up Date”. I set up a simple “Filter View” that shows only high‑score entries.
- **Slack Webhook**: I configure a incoming webhook in the Slack workspace; the Zapier step posts a short message with the new lead’s ID and score.

## Concrete Steps I Follow

1. **Create the form** – a basic Google Form with three required fields (Name, Email, Interest).
2. **Set up the Zap** – choose “Google Forms” as trigger, “Google Sheets” as action, map the fields, and enable “Auto‑filter” to skip blank rows.
3. **Add the Python function** – in the Cloud Console, create a new function named `clean_lead`. Upload the zip file containing the script, set the entry point to `handler`, and allocate 128 MB memory.
4. **Connect the function** – in Zapier, add a “Webhooks by Zapier” step after the Google Sheet action. Use POST to the function URL, pass the row data as JSON, and capture the response.
5. **Test end‑to‑end** – submit a dummy entry, verify the row appears in the sheet, check the Slack message, and confirm the function logs success in Cloud Console.
6. **Scale** – duplicate the Zap for a second form, change the filter criteria, and point the new Zap to a separate sheet tab.

## Numbers That Matter

- I have 3 active Zaps that together handle roughly 350 entries per day.
- The Python function processes each entry in under 0.2 seconds, keeping the overall latency below 1 second.
- The monthly cost for the serverless function, Zapier premium, and Make.com scenario is about $25.

## Honest Limitation

The biggest trade‑off is the initial learning curve. Setting up the Python function requires familiarity with cloud console interfaces and basic coding; without that, the automation can feel fragile. I mitigate this by
