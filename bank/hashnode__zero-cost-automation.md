# Zero-cost automation

# Zero‑Cost Automation

I built a zero‑cost automation workflow that handles data entry, processing, and notification without spending a single cent. The system runs entirely on free services and open‑source tools, and it can be reproduced by anyone with a modest amount of time.

## Components and Tools

| Component | Free Service / Tool | What It Does |
|-----------|---------------------|--------------|
| Source data | Google Sheets (free tier) | Stores rows of information that need processing |
| Scripting language | Python 3 (official distribution) | Reads, transforms, and writes data |
| API access | Google Sheets API (free) | Allows the script to interact with the sheet |
| Automation trigger | GitHub repository (free) | Fires a workflow when a label is added to an issue |
| Workflow engine | GitHub Actions (free tier) | Executes the Python script on demand |
| Notification | IFTTT (free) | Sends a Slack message when the script finishes |

## Step‑by‑Step Implementation

1. **Create the data store**  
   - Open Google Sheets and make a new spreadsheet.  
   - Add a sheet named “Data” with columns: `ID`, `Value`, `Status`.  
   - Populate a few hundred rows with sample data; the exact number is not critical, but I use 500 rows as a benchmark.

2. **Write the processing script**  
   - Install Python 3 and the `gspread` library (`pip install gspread oauth2client`).  
   - Create a file `process.py` that:  
     - Authenticates using a service‑account JSON key (downloaded from the Google Cloud console).  
     - Opens the “Data” sheet, reads all rows into a list.  
     - Loops through each row, multiplies the `Value` by 2, and writes the result back to a new column `Processed`.  
     - Updates the `Status` column to “Done” for rows where `Value` > 100.  
   - The script runs in under 5 seconds for the 500‑row sample and uses no paid resources.

3. **Set up the GitHub repository**  
   - Initialize a new repo on GitHub (free).  
   - Add `process.py`, a `requirements.txt` containing `gspread==5.0.0` and `oauth2client==4.2.0`, and a `README.md`.  
   - Commit the files.

4. **Define the GitHub Action workflow**  
   - Create `.github/workflows/auto.yml` with the following content:  

```yaml
name: Run Processor
on:
  issues:
    types: [opened]
  issue_comment:
    types: [created]

jobs:
  process:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: "3.x"

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt

      - name: Execute script
        env:
          GOOGLE_APPLICATION_CREDENTIALS: ${{ secrets.GCP_CREDS }}
        run: |
          python process.py
```

   - The workflow triggers when a new issue is opened or when a comment is added to an issue.  
   - It checks out the code, installs Python dependencies, and runs `process.py`.  
   - The Google service‑account key is stored as a secret named `GCP_CREDS`
