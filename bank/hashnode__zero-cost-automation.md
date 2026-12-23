# Zero-cost automation

# Zero-Cost Automation

I have built a fully automated workflow that runs without any subscription fees. The system pulls data from a public source, transforms it, and delivers a result to a messaging channel, all without paying a cent.

## Step 1 – Set the Trigger  
I use GitHub Actions as the trigger. A simple workflow file in `.github/workflows/auto.yml` watches the `main` branch of a repository. Every push to that branch starts a run. GitHub Actions is free for public repositories and for private repositories up to the included minute quota, so no cost is incurred.

## Step 2 – Run the Script  
The workflow executes a Python script that lives in the same repository. The script pulls a CSV file from a public Google Sheet using the `gspread` library, processes each row, and formats a short message. I have configured the script to handle 200 rows per execution, which fits comfortably within the free minute allowance.

## Step 3 – Deliver the Result  
After processing, the script posts the formatted message to a Discord webhook. Discord webhook URLs are free to create, and the API allows unlimited posts, so the delivery step adds no expense.

## Step 4 – Schedule the Run (Optional)  
If you need the automation to run on a schedule rather than on every push, you can add a cron expression to the workflow file. The free tier includes support for scheduled events, so you can set the script to run daily, weekly, or monthly without paying for a separate scheduler.

## Tools and Numbers at a Glance  

- **GitHub Actions**: 2,000 free minutes per month, sufficient for dozens of 200‑row runs.  
- **Python**: Runs on the GitHub‑provided environment; no local server costs.  
- **Google Sheets**: Public CSV export is accessed via a free API key.  
- **Discord Webhook**: No charge for message delivery; rate limits are generous.  
- **Total Monthly Cost**: $0.

## One Honest Limitation  
The free minute quota means that if you dramatically increase the number of rows processed per run or add heavy computation, you may hit the limit and the workflow will pause until the next month. To stay within the quota, I batch data and keep processing lightweight, which is a trade‑off between speed and cost‑free operation.

By following these concrete steps and using the listed free tools, you can achieve full automation without any recurring fees, while being aware that heavy usage may require careful batching to stay within the free limits.
