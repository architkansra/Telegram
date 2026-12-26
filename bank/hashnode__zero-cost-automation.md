# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint  

I have built a series of automated workflows that run without any recurring expense, using only free services and open‑source tools. The following steps show how you can replicate the setup.  

## 1. Define the task and pick a trigger  

The first step is to decide what you want to automate. In my case, I needed a nightly summary of new GitHub issues that included a label. I chose a **cron‑based trigger** because it requires no paid scheduler.  

- **Trigger**: a GitHub Actions workflow with a `cron` schedule (`*/5 * * * *`).  
- **Why it works**: GitHub Actions provides 2,000 free minutes per month for public repositories; the schedule runs on a lightweight Ubuntu runner.  

## 2. Write the processing script  

I wrote a short Python 3.11 script that:  

1. Calls the GitHub Issues API (`https://api.github.com/repos/<owner>/<repo>/issues?state=open&labels=summary`).  
2. Parses the JSON response.  
3. Writes each issue title and URL to a Google Sheet using the `gspread` library and a service‑account token.  

**Key details**  

- **Library versions**: `requests==2.31.0`, `gspread==6.2.0`.  
- **Authentication**: a service‑account JSON file stored as a secret named `GSHEET_CREDS` in the repository.  
- **Execution time**: the script runs in under 10 seconds, well within the free minute quota.  

## 3. Store the data  

The Google Sheet I use has a capacity of 5 million cells, far exceeding the few hundred rows I need each month. No cost is incurred as long as the sheet remains within the free quota.  

## 4. Set up monitoring  

To ensure the workflow stays alive, I added a free **UptimeRobot** monitor that pings a tiny Flask endpoint after each run. The endpoint simply returns “OK”.  

- **UptimeRobot plan**: free tier (up to 50 monitors, 5‑minute check interval).  
- **Result**: I receive an email if the script fails to complete, giving me early warning without any monetary cost.  

## 5. Optional: self‑hosted n8n for more complex flows  

If you need branching logic or want to avoid GitHub‑only tooling, I run a **self‑hosted n8n** instance on a free‑tier VPS (the provider includes 1 GB RAM and 25 GB SSD at no charge).  

- **Workflow**: a HTTP request node triggers the script, a Google Sheets node writes the data, and a “Webhook” node notifies UptimeRobot.  
- **Cost**: zero, because the VPS is covered by the free tier and n8n is open source.  

## 6. One honest limitation  

The free tier of GitHub Actions imposes a **monthly minute cap** (2,000 minutes for public repos). If your cron schedule is too frequent or the script runs longer than expected, you may hit the limit and the workflow will stop until the next month.  

**Trade‑off**: you gain zero‑cost automation, but you must keep the script lightweight and monitor usage to avoid unexpected pauses.  

---  

By following these concrete steps—choosing a free trigger, writing a concise script, storing results in a free Google Sheet, monitoring with a no‑cost service, and optionally leveraging a self‑hosted n8n
