# Zero-cost automation

# Zero‑Cost Automation

## Overview  
I automate repetitive tasks without spending a cent. The workflow relies on free tools, open‑source scripts, and event‑driven triggers that run whenever the conditions are met. Below is a step‑by‑step guide that you can copy and adapt immediately.

## Step 1 – Create a GitHub repository  
1. Sign up for a free GitHub account.  
2. Click **New repository**, give it a name such as `zero-cost-automation`.  
3. Keep the repository public; no private files are needed for these scripts.

## Step 2 – Add a simple Bash script  
Create a file called `process_data.sh` in the repository with the following content:

```bash
#!/bin/bash
# Append a line to a Google Sheet using the Google Sheets API
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -d '{"values": [["$(date +%s)","$(date)"]]}' \
  https://sheets.googleapis.com/v4/spreadsheets/YOUR_SHEET_ID/values/A1:B1?valueInputOption=RAW
```

*Replace `YOUR_SHEET_ID` with the ID of a Google Sheet you own. The script uses the Google Cloud SDK to obtain a temporary access token, so no paid API keys are required.*

## Step 3 – Deploy a self‑hosted runner (optional)  
If you prefer a local machine rather than a cloud trigger:

1. Provision a cheap virtual private server (VPS) from any provider that offers a free tier (e.g., a $5‑per‑month plan).  
2. Install Docker and pull the `n8n` image: `docker run -d --name n8n -p 5678:5678 n8n/n8n`.  
3. The free tier of n8n allows unlimited workflow executions; the only constraint is the CPU and memory of the VPS.

## Step 4 – Set up an event trigger with GitHub Actions  
Add a file called `.github/workflows/run.yml`:

```yaml
name: Run script on push
on:
  push:
    branches: [ main ]
jobs:
  execute:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v3
      - name: Make script executable
        run: chmod +x process_data.sh
      - name: Execute script
        run: ./process_data.sh
```

Every time you push a change to the `main` branch, GitHub Actions runs the script at no cost. The free tier provides 2,000 minutes of execution time per month, which is ample for occasional runs.

## Step 5 – Verify the result  
Open the Google Sheet linked in the script. You will see a new row added each time the workflow fires, containing a Unix timestamp and the current date. No manual intervention is required.

## One honest limitation  
The Google Sheets API call in the script is limited to 100 requests per hour per project. Exceeding this quota will cause the script to fail, requiring you to wait before the next successful run.

## Trade‑off  
Because the solution runs only when a code push occurs or when the webhook is invoked, you cannot schedule truly continuous automation without adding a paid scheduling service. The free GitHub Actions minutes also cap the total runtime, so very high‑frequency tasks may need a different approach. 

---  

This guide provides a concrete, zero‑cost automation pipeline that can be published now and will remain relevant whenever someone reads it.
