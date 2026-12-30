# Automation side hustles

# Automating Your Side Hustle

I run a small consulting side hustle that helps local businesses streamline their marketing. Over the past year I have built a handful of automations that shave hours off repetitive chores, letting me focus on billable work. Below is a step‑by‑step outline of what I did, the tools I used, and the concrete results I saw.

## 1. Identify the repetitive tasks  
I listed every manual activity that took more than 15 minutes each week:  
- Exporting new leads from a Typeform form into a spreadsheet  
- Updating product inventory numbers from three supplier CSV files  
- Posting daily social‑media snippets to three platforms  

## 2. Choose the automation platform  
For the first two tasks I used **Zapier** because its visual editor lets me connect Typeform, Google Sheets, and Airtable without writing code. For the inventory sync I wrote a **Python** script that runs on a free **Heroku** dyno and pulls the CSVs via the suppliers’ APIs. For the social‑media posting I set up a **Make (Integromat)** scenario that reads a Google Sheet and triggers posts to Twitter, LinkedIn, and Facebook via their respective APIs.

## 3. Build the trigger  
In Zapier I created a “New Form Submission” trigger that fires whenever a Typeform entry is recorded. In the Python script I scheduled a daily cron job that runs at 02:00 UTC and checks for new CSV files in a shared folder. In Make I used a “Watch Records” module that monitors the Google Sheet for rows marked “Ready to post”.

## 4. Build the action  
Zapier’s action step writes the submission data to an Airtable record, which instantly updates my CRM. The Python script parses each CSV, validates the data, and pushes the rows into a central Airtable base using the Airtable API. Make’s action step formats the content and calls the social‑media APIs to publish the post, then marks the row as “Posted”.

## 5. Test and iterate  
I ran each workflow in “sandbox” mode for two days, comparing the automated output with my manual process. I discovered a mismatch in date formats, so I added a “Formatter” step in Zapier to standardize dates. In the Python script I added error‑handling that retries failed API calls three times before logging the failure to a Slack channel.

## 6. Monitor and refine  
I set up a simple dashboard in **Google Data Studio** that pulls metrics from Zapier’s task history, the Python script’s log file, and Make’s operation count. The dashboard shows:  
- 5 hours saved per week on lead entry  
- 150 product records processed daily with zero manual errors  
- 3 social‑media posts scheduled automatically each day  

## 7. Scale  
When the task volume grew, I upgraded the Zapier plan from the free tier (100 tasks/month) to the Starter plan ($20/month) to increase the task limit. The Python script now runs on a modest **AWS Lambda** function, costing roughly $5 per month, and handles up to 500 records per day without performance issues.

## Honest limitation / trade‑off  
The biggest trade‑off is the initial setup time. Building the Python inventory sync required learning the suppliers’ API conventions and debugging network timeouts, which took roughly 8 hours of focused work. While the automation pays off in saved labor, anyone without basic programming experience may find the learning curve steep.  

## Quick recap of tools and numbers  
- **Zapier** – connects Typeform → Airtable (5 hours/
