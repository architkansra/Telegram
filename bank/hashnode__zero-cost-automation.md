# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I have built a reliable zero‑cost automation system that runs without any subscription fees. The setup uses only free tools and a few concrete steps, and it can be reproduced by anyone who wants to save time on repetitive tasks.

## Choose the right platform

I started with **n8n**, an open‑source workflow engine that can be run on a cheap virtual machine or even on a free tier of a cloud provider. The community Docker image lets me launch the service in under five minutes, and there are no usage fees as long as I stay within the self‑hosted limits.

If a self‑hosted option feels heavy, I also use **Zapier’s free plan**. The free tier allows up to 100 tasks per month, which is enough for simple personal workflows such as syncing email attachments to a cloud folder.

## Define the trigger and action

For my first automation, the trigger is a new row added to a **Google Sheet**. I created a sheet with three columns: *Date*, *Task*, *Status*. Whenever a colleague adds a row, the sheet fires a webhook that n8n listens to.

The action I selected is to **send an email** via Gmail. I configured the Gmail module in n8n, mapped the *Task* column to the email body, and set the *Status* column to “Pending”. The email is sent instantly when the row appears, eliminating the need for manual follow‑up.

## Add a data store

To keep a history of completed tasks, I linked the same Google Sheet to a second tab called *Log*. After the email is sent, n8n appends a new row to *Log* with the same data plus a *Completed* flag set to “Yes”. This simple spreadsheet acts as a lightweight database with no extra cost.

## Write a small script for extra logic

When I needed to pull data from an external API, I wrote a short **Python script** that runs inside n8n’s “Execute JavaScript” node. The script uses the `requests` library (available in the n8n environment) to fetch JSON, extracts the needed field, and returns it to the workflow. The script runs in under a second and costs nothing beyond the free compute minutes provided by n8n.

## Test and iterate

I ran the workflow three times with sample rows to verify that the email arrives correctly and that the *Log* tab updates. Each test confirmed that the end‑to‑end process works without any manual intervention.

## One honest limitation

The free tier of Zapier caps the number of tasks at 100 per month, which forces me to keep the workflow lightweight. If my usage spikes, I must either split the automation into multiple Zaps or accept the delay in task execution. This trade‑off between simplicity and scalability is the main limitation of a zero‑cost approach.

## Summary of steps

1. Deploy n8n (or use Zapier free plan).  
2. Create a Google Sheet with a trigger column.  
3. Set up a webhook node in n8n to listen for new rows.  
4. Add an email action and map fields from the sheet.  
5. Append completed tasks to a log tab in the same sheet.  
6. (Optional) Add a Python script node for API calls.  
7. Test the workflow with sample data and refine as needed.

By following these concrete steps, I have a fully functional automation pipeline that costs nothing beyond the free resources already available. The system is easy to maintain, requires only basic technical skills, and can be adapted to many other repetitive tasks.
