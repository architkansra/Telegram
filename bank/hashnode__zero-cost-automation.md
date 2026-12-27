# Zero-cost automation

# Zero-Cost Automation

I set up a fully automated system that runs without any monetary outlay. The core of my workflow is a GitHub Actions pipeline that executes a Python script whenever a new file lands in a specific repository folder. The free tier grants 2,000 minutes of runner time each month, which is more than enough for my 200‑task workload.

**Trigger** – A webhook from a Google Form submission adds a row to a Google Sheet. The sheet acts as the event source for the pipeline.

**Action** – A GitHub Actions workflow runs on a schedule (once per hour) that checks the sheet for new rows. When a new row is detected, the workflow downloads the attached file, processes it with a Python script, and posts the result to a Discord channel via a webhook.

**Tools and numbers**  
- GitHub Actions: 2,000 free minutes per month, 500 MB storage.  
- Python script: uses the `requests` library (installed via `pip`) and runs in under 30 seconds per execution.  
- Discord webhook URL: a static string stored as a secret in the repository settings.  
- Google Sheet: 10 MB limit, sufficient for thousands of rows.  

**Step‑by‑step**  
1. Create a new repository on GitHub and enable Actions.  
2. Add a secret named `DISCORD_WEBHOOK` with the full webhook URL.  
3. Write a Python script (e.g., `process.py`) that reads the file path from an environment variable, performs the required transformation, and sends a JSON payload to the webhook.  
4. In the repository, create a workflow file `.github/workflows/auto.yml` with the following steps:  
   - `uses: actions/checkout@v3`  
   - `run: pip install -r requirements.txt` (requirements includes `requests`)  
   - `run: python process.py`  
5. Set up a Google Form that writes responses to a Google Sheet.  
6. In the sheet, add a column named `trigger` that contains the value `run` for rows that should start the automation.  
7. Add a second GitHub Actions workflow that runs on a `push` event to the `trigger` column (using the `github.event.pusher.commits[0].message` trick to poll the sheet via the Google Sheets API). The workflow checks the sheet for rows where `trigger` equals `run`, then calls the `process.py` script for each new row, passing the file URL as an argument.  
8. After processing, the script posts a formatted message to Discord, confirming completion.  

**One honest limitation**  
The free GitHub Actions minutes are shared across all repositories, so heavy usage on other projects can reduce the availability for this automation. To mitigate the trade‑off, I batch multiple rows into a single run, keeping each execution under the minute limit. This approach reduces the number of API calls to the sheet but requires the script to handle multiple inputs in one execution.
