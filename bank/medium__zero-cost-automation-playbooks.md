# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks

I keep a handful of repeatable workflows running without spending a dime. Below is the exact setup I use, the tools involved, and the numbers that make it work.

## 1. Define the repetitive task  
I look for any manual step that occurs at least three times a week. Typical examples are:  
- Gathering new leads from a form and adding them to a spreadsheet.  
- Posting a daily summary to a Slack channel.  
- Downloading a CSV from a partner site and importing it into a database.

## 2. Choose a free‑tier platform  
My go‑to options are:  

| Platform | Free tier limits | Why I pick it |
|----------|------------------|---------------|
| **GitHub Actions** | 2,000 minutes per month (free for public repos) | Runs Python or Bash scripts on a schedule or webhook |
| **IFTTT** | 3 applets, 15 minute trigger interval | Simple “if this then that” for email, Google Sheets, Twitter |
| **n8n (self‑hosted)** | Unlimited workflows, 1 CPU core | Open‑source, can be run on a cheap VPS or locally |

I usually start with GitHub Actions for data‑heavy tasks and IFTTT for quick notifications.

## 3. Build the workflow – step by step  

### a. Set up the trigger  
- **GitHub Actions**: create a file `.github/workflows/trigger.yml` with a `schedule` cron expression, e.g., `0 8 * * 1` for a Monday morning run.  
- **IFTTT**: select the “Every day at 08:00” applet or use the “Webhook” trigger if you need a custom HTTP call.

### b. Pull the data  
- For a CSV download, I add a `curl` command in the Action:  
  ```yaml
  - name: Download CSV
    run: |
      curl -L -o data.csv "https://example.com/export.csv"
  ```
- For a webhook, I use the built‑in `http` request step in n8n.

### c. Process the data  
- I write a short Python script (≤30 lines) that reads the CSV, filters rows, and writes a new file. Example snippet:  
  ```python
  import pandas as pd
  df = pd.read_csv('data.csv')
  filtered = df[df['status'] == 'new']
  filtered.to_csv('processed.csv', index=False)
  ```
- The script runs inside the Action using `actions/python` or via a Docker container in n8n.

### d. Store the result  
- **Google Sheets**: use the `gspread` library with a service‑account JSON key stored as a secret in GitHub.  
- **Slack**: post a message with a curl command:  
  ```bash
  curl -X POST -H 'Content-type: application/json' \
       --data '{"text":"Daily summary ready"}' \
       https://slack.com/api/chat.postMessage \
       -d '{"channel":"#reports","token":"YOUR_TOKEN"}'
  ```

### e. Notify yourself  
- I add a final step that sends an email via Gmail API (free tier) or triggers an IFTTT email applet.  
- The email includes a link to the processed file stored in a public GitHub repository.

## 4. Test and iterate  
I run the workflow manually once (using the “Run workflow” button) to verify each step. I check:  
- No errors in the Action logs.  
- The output file contains the expected rows.  
- The notification arrives within the expected interval.

## 5. Monitor and maintain  
- **GitHub Actions**: the free quota shows remaining minutes in the UI; I set a reminder in my calendar (not part of the automation) to review usage weekly.  
- **IFTTT**: the applet status indicator turns red if the trigger fails; I inspect the “History” tab.

## 6. Honest limitation / trade‑off  
The free tier of GitHub Actions caps execution time at 6 hours per workflow run and limits the number of concurrent jobs. For high‑frequency tasks (e.g., every hour), I batch work into a single daily run, which reduces immediacy but keeps the service free. This trade‑off means I accept a 24‑hour delay for some data rather than paying for additional minutes.

---

By following these concrete steps — choosing free tools, writing a short script, and chaining triggers — I run a fully automated pipeline without any cost. The process is reproducible, documented, and works even months after the initial setup.
