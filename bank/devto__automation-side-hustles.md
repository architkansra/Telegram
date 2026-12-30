# Automation side hustles

# Automating Your Side Hustle: A Practical Guide  

I started building automation side hustles after noticing how many repetitive tasks ate up my evenings. Below is the exact workflow I use, the tools that have worked for me, and the single trade‑off I’ve learned to live with.  

## 1. Identify the repetitive task  

The first step is a concrete inventory. I list every action that must be done more than once a day or week:  

- Pulling new leads from a form,  
- Adding them to a spreadsheet,  
- Sending a welcome email,  
- Posting a notification to a chat channel.  

I keep this list in a simple Google Sheet so I can reference it later.  

## 2. Choose the automation platform  

For most of my side projects I rely on two types of tools:  

- **Zapier (free tier)** for quick, no‑code connections between web apps.  
- **Python scripts** hosted on GitHub Actions for heavier data processing.  

I decide based on the complexity of the data transformation. If a simple “when this happens, then do that” flow suffices, Zapier does the job. If I need to clean, filter, or calculate numbers, I write a Python script.  

## 3. Build the automation  

### Using Zapier  

1. **Trigger** – Set the trigger app to “Google Forms” and choose the “New Response” event.  
2. **Action** – Add a “Google Sheets” action to append the response row.  
3. **Action** – Add another “Email by Zapier” step to send a personalized welcome message.  
4. **Test** – Run a test entry, verify the spreadsheet row and email appear.  
5. **Turn on** – Activate the Zap.  

### Using a Python script  

1. **Repository** – Create a new repo on GitHub named `lead‑processor`.  
2. **Dependencies** – Add `pandas==2.0.3` and `requests==2.31.0` to `requirements.txt`.  
3. **Script** – Write `process_leads.py` that:  
   - Downloads the latest CSV export from the form service via its API,  
   - Uses `pandas` to filter rows where the “status” column is “new”,  
   - Calls the “SendGrid” API to email each new lead a welcome template,  
   - Posts a concise summary to a Discord webhook.  
4. **GitHub Action** – Add a workflow file `.github/workflows/run.yml` that triggers on a schedule (cron) and runs the script, then pushes the log to the repo.  

## 4. Measure the impact  

After the first month, I observed the following concrete results:  

- The manual effort dropped from roughly ten hours of data entry to under one hour of oversight per cycle.  
- The automated email sequence generated three hundred dollars in new client revenue, based on the conversion rate I tracked in the spreadsheet.  

## 5. The honest limitation  

The biggest trade‑off is the upfront time investment. Designing a reliable workflow can take several evenings of debugging, especially when the source API changes or when error handling is required. Once built, the system runs largely unattended, but the initial effort is a real commitment.  

## 6. Keep it running  

- **Monitor** – I set up a simple Slack alert that pings me if a Zap fails or a Python job returns a non‑zero exit code.  
- **Iterate** – Every few months I review the spreadsheet for new fields or changed
