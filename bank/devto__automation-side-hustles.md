# Automation side hustles

# Automating Side Hustles: A Practical Guide

I have turned a handful of automation projects into reliable side income. The common thread is identifying a repetitive manual task, selecting the right tool, and delivering a finished solution that saves time for a client or generates recurring revenue for me.

## 1. Web‑Scraping Data for Small Retailers  

I built a Python script that scrapes product listings from a niche e‑commerce site and writes the data to a CSV file. The script runs nightly via a simple cron job on a low‑cost VPS.  

- **Tools**: Python 3.11, pandas, requests, BeautifulSoup, Google Sheet API for automatic upload.  
- **Steps**:  
  1. Identify the target site and its pagination pattern.  
  2. Write a loop that requests each page, parses product name, price, and URL with BeautifulSoup.  
  3. Append each record to a pandas DataFrame.  
  4. Export the DataFrame to CSV and push it to a Google Sheet using the API.  
  5. Schedule the script to run after midnight.  

The retailer’s manual data‑entry time dropped from 8 hours per week to under 30 minutes, and I charge $15 per hour of setup plus $5 for ongoing maintenance.

## 2. No‑Code Workflow Automation  

Using Make.com (formerly Integromat), I created a workflow that moves new Typeform submissions into an Airtable base and triggers a Gmail email with a personalized PDF quote.  

- **Tools**: Make.com free tier, Typeform, Airtable, Gmail.  
- **Steps**:  
  1. Add a Typeform trigger module.  
  2. Add an Airtable “Create Record” module that maps form fields.  
  3. Add a Gmail “Send Email” module with merge tags for the PDF link.  
  4. Set a filter to only act on submissions marked “new lead.”  
  5. Turn the scenario on and monitor the run history.  

The workflow processes roughly 200 submissions each week, and I bill a flat $25 for the initial setup plus $10 per month for monitoring.

## 3. Simple Chatbots for Local Services  

I deployed a Dialogflow chatbot for a plumber who wants to answer common questions and book appointments.  

- **Tools**: Dialogflow CX, Google Cloud Functions, Twilio SMS.  
- **Steps**:  
  1. Define intents for “hourly rate,” “service availability,” and “book now.”  
  2. Build a webhook in Cloud Functions that checks the plumber’s calendar via an API and returns a booking link.  
  3. Connect the webhook to the Dialogflow fulfillment.  
  4. Configure Twilio to forward inbound SMS to the webhook.  

The plumber reports a 40 % reduction in phone inquiries, and I charge $15 per hour of development plus $20 for ongoing intents updates.

## Honest Limitation  

The biggest trade‑off is maintenance. Automated scripts and workflows rely on the stability of the external services they consume. When a website changes its HTML structure or an API deprecates a field, the automation breaks and requires manual adjustments. This means I must allocate time each week to monitor run logs and update selectors, which can erode the time savings I initially promised.

## 4. Getting Started  

1. **Identify a repetitive task** that consumes at least 2–3 hours per week for a client or for yourself.  
2. **Choose a tool
