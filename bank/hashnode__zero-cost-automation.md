# Zero-cost automation

# Zero‑Cost Automation That Works Forever

I built a zero‑cost automation pipeline that moves data from a Google Sheet into a CSV file on GitHub, then triggers a Python script to process the file and push the results back to the sheet. The whole setup runs without any paid services, using only free tools.

**Tools I used**

- Google Sheets (free) – holds the raw input rows.
- GitHub repository (free) – stores the CSV and the script.
- GitHub Actions (free tier) – runs the script automatically when a new row appears.
- Python 3 with the `pandas` library (open source) – does the data transformation.
- `curl` command line tool – posts the updated CSV back to the sheet via a simple webhook.

**Step‑by‑step workflow**

1. **Create the Google Sheet**  
   I made a sheet with three columns: `id`, `value`, `timestamp`. I filled the first few rows with sample data.

2. **Add a webhook URL**  
   In the sheet’s “Extensions → Apps Script” editor I wrote a tiny script that receives a POST request and appends a new row. The script returns a URL that I copy.

3. **Set up the GitHub repository**  
   I created a new repo called `zero-cost-automation`. Inside, I added a file `process.py` containing the following logic:  
   ```python
   import pandas as pd, requests, sys
   url = "https://script.google.com/macros/s/XXXX/exec"
   data = requests.get(url).text
   df = pd.read_csv(pd.compat.StringIO(data))
   df['value'] = df['value'] * 2   # example transformation
   df.to_csv('output.csv', index=False)
   requests.post(url, files={'file': open('output.csv', 'rb')})
   ```
   I committed this file to the repo.

4. **Create a GitHub Action**  
   In the repo I added a file `.github/workflows/auto.yml` with this content:  
   ```yaml
   name: Process new rows
   on:
     push:
       paths:
         - '**.csv'
   jobs:
     run:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v3
         - name: Set up Python
           uses: actions/setup-python@v4
           with:
             python-version: '3.11'
         - name: Install dependencies
           run: pip install pandas
         - name: Run script
           run: python process.py
   ```
   This workflow triggers whenever a CSV file in the repo changes, which happens after the webhook posts the updated file.

5. **Connect the sheet to the repo**  
   I modified the Apps Script so that after processing the data it writes the new CSV back to the repository via a `curl` command:  
   ```javascript
   function doPost(e) {
     const csv = e.parameter.file;
     const repoUrl = "https://api.github.com/repos/username/zero-cost-automation/contents/output.csv";
     const token = "YOUR_PERSONAL_TOKEN";
     const options = {
       method: "put",
       headers: {
         "Authorization": "token " + token,
         "Accept": "application/vnd.github.v3+json"
       },
       payload: csv
     };
     UrlFetchApp.fetch(repoUrl, options);
     return ContentService.createTextOutput("OK");
   }
   ```
   The script receives the CSV from the webhook, pushes it to the repo, causing the GitHub Action to run.

**How it works in practice**

Whenever I add a new row to the Google Sheet, the Apps Script fires, posts
