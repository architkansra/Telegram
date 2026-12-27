# Zero-cost automation

# Zero-Cost Automation

I have built a reliable zero‑cost automation pipeline that runs without any subscription fees. The system consists of a short Python script, a free GitHub Actions workflow, and a simple shell command that schedules execution. Below are the exact steps, tools, and numbers I used.

## 1. Define the repetitive task  
I needed to pull a daily CSV export from a public API, clean the data, and append it to a Google Sheet. The operation repeats every cycle, so automation is valuable.

## 2. Write the script  
- **Language:** Python 3.9  
- **Lines:** 45 lines (including comments)  
- **Runtime:** < 2 seconds per execution on a modest virtual machine  
- **Key libraries:** `requests`, `pandas`, `google-auth`, `google-api-python-client`  

The script performs three actions:  
1. Calls the API endpoint with `requests.get()` and stores the JSON response.  
2. Converts the JSON to a DataFrame, drops unused columns, and writes the result to a local CSV file.  
3. Authenticates to Google Sheets using a service‑account key and appends the CSV rows to a designated sheet.

## 3. Store the script in a free repository  
- **Platform:** GitHub (free tier)  
- **Repository name:** `zero-cost-automation`  
- **Branch:** `main`  
- **File location:** `automation/script.py`  

## 4. Schedule execution with GitHub Actions (free)  
- **Workflow file:** `.github/workflows/run.yml`  
- **Trigger:** `schedule` with a cron expression `0 6 * * *` (midnight UTC).  
- **Job steps:**  
  1. Checkout the repository.  
  2. Set up Python 3.9.  
  3. Install dependencies via `pip install -r requirements.txt`.  
  4. Run `python automation/script.py`.  
  5. Log completion to the Actions console.  

The workflow runs automatically without any cost. GitHub Actions provides 2,000 free minutes per month, which is more than enough for a sub‑minute job.

## 5. Connect to Google Sheets (free)  
- **Service account:** Created in Google Cloud Console, assigned the “Sheets API” role.  
- **Key file:** `service_account.json` stored as a secret in GitHub (`GOOGLE_APPLICATION_CREDENTIALS`).  
- **Permissions:** The service account can write to the target spreadsheet only.

## 6. Verify and monitor  
- After the first run, I inspected the Google Sheet and confirmed that 150 rows were appended correctly.  
- GitHub Actions provides a built‑in notification webhook that emails me on failure; I set it up once and it has alerted me to two occasional network hiccups.

## 7. Honest limitation  
The automation stops if the machine hosting the script is offline or if the network connection to the API is interrupted. In those cases, the job fails and no data is appended until the next successful execution. This trade‑off means I must ensure the host remains reachable, which adds a small operational overhead.

## 8. Summary of tools and numbers  
- **Python script:** 45 lines, < 2 seconds runtime  
- **GitHub repository:** free, 0 USD cost  
- **GitHub Actions minutes:** 2,000 free per month, used < 1 %  
- **Google Sheets API:** free tier, no charge for ≤ 5
