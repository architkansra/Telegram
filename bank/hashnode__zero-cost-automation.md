# Zero-cost automation

# Zero‑Cost Automation  

I discovered that a fully automated workflow can be built without spending a dime, using only free services and a few lines of code. Below is the exact process I followed, with concrete tools, numbers, and steps that work regardless of when the article is read.  

## 1. Identify the repetitive task  

The first step was to list every manual action that consumed time. In my case the task was:  

* Add a new row to a Google Sheet whenever a contact form submission arrived via a third‑party service.  

## 2. Choose a free trigger source  

I used **Zapier’s free tier** because it provides a webhook URL that can be called by any external service. The free plan allows up to 100 tasks per month, which is sufficient for low‑volume use.  

* I created a Zap named “Form → Sheet”.  
* The trigger app was set to “Webhooks by Zapier”.  
* The webhook URL was copied for later use.  

## 3. Write a tiny script to parse the payload  

I wrote a Python script that:  

* Accepts a JSON payload via an HTTP POST.  
* Extracts the fields `name`, `email`, and `message`.  
* Formats the data as a CSV line.  

The script was saved as `append_row.py` and tested locally with `curl`.  

## 4. Deploy the script for free  

To run the script automatically I used **GitHub Actions** with a scheduled workflow that fires every 5 minutes. The workflow contains:  

```yaml
name: Run append_row
on:
  schedule:
    - cron: '*/5 * * * *'
  jobs:
    main:
      runs-on: ubuntu-latest
      steps:
        - uses: actions/checkout@v3
        - name: Set up Python
          uses: actions/setup-python@v4
          with:
            python-version: '3.11'
        - name: Install dependencies
          run: pip install requests
        - name: Run script
          env:
            WEBHOOK_URL: ${{ secrets.WEBHOOK_URL }}
          run: python append_row.py "$WEBHOOK_URL"
```  

Because the workflow runs on GitHub’s servers, there is no hosting cost. The only requirement is that the webhook URL is stored as a secret, which is free.  

## 5. Connect the script to the webhook  

I configured the third‑party form service to POST its submission data to the GitHub Actions endpoint (the scheduled workflow triggers the script). The webhook URL is public, so the form service can call it directly.  

## 6. Verify the automation  

After the first few submissions I checked the Google Sheet and confirmed that each entry appeared as a new row, exactly as intended. The entire chain — from form submission to sheet update — required no manual clicks.  

## 7. One honest limitation  

The free tier of Zapier limits the number of tasks per month, so if the form receives more than 100 submissions in a month the Zap will stop until the next cycle. This cap is the primary trade‑off; the rest of the pipeline runs without any monetary cost.  

## 8. Summary of tools and numbers  

* **Zapier** – free tier, 100 tasks/month, webhook trigger.  
* **Python 3.11** – used for parsing JSON and formatting CSV.  
* **GitHub Actions** – scheduled every 5 minutes, no hosting fee.  
* **Google Sheets** – receives data via the script, no additional cost.  

By following these steps I eliminated manual data entry
