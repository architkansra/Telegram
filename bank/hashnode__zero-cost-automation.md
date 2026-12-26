# Zero-cost automation

# Zero‑Cost Automation

I have built a reliable workflow that moves data, posts updates, and syncs files without paying a single cent. The core of the system is a combination of free services and simple scripts that I maintain on my own machines.

First, I keep a small Python script in a GitHub repository. The script pulls a CSV export from a public database, transforms the rows, and writes the result to a Google Sheet using the Google Sheets API. I store the script in a file called `process.py` and commit it to the repository.

Next, I create a GitHub Actions workflow that runs the script on a schedule. The workflow file `.github/workflows/auto.yml` contains:

```yaml
name: Daily Automation
on:
  schedule:
    - cron: '0 6 * * *'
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
        run: pip install gspread oauth2client
      - name: Run script
        env:
          GOOGLE_APPLICATION_CREDENTIALS: ${{ secrets.GOOGLE_CREDS }}
        run: python process.py
```

The free tier of GitHub Actions provides 2,000 minutes per month, which is sufficient for a ten‑minute job that runs once per day. I set the schedule to start at 06:00 UTC, but the exact hour is irrelevant because the job runs automatically.

To keep the script authorized, I generate a service account key in Google Cloud, download the JSON file, and add it as a secret named `GOOGLE_CREDS` in the repository settings. The secret is never exposed in the workflow logs.

If I need to trigger the automation manually, I add a workflow dispatch event:

```yaml
on:
  workflow_dispatch:
```

Then I can start a run from the GitHub Actions UI with a single click, which is useful for testing changes.

Another zero‑cost piece of the puzzle is IFTTT. I create an applet that watches a specific RSS feed and posts the title to a Discord channel. The free plan allows three active applets, which is enough for my needs. The applet runs on IFTTT’s servers, so I do not need to keep any additional processes alive.

For mobile notifications, I use Tasker on Android. I set up a profile that monitors a folder on Google Drive. When a new CSV file appears, Tasker launches a shell script that calls the same Python script via a curl request to a GitHub Actions webhook. This approach lets me trigger the automation from my phone without any cost.

**Concrete steps I follow:**

1. Create a GitHub repository and add `process.py`.
2. Write the script to read the CSV, clean the data, and call the Google Sheets API.
3. Generate a service‑account key and store it as a repository secret.
4. Add the `auto.yml` workflow file with schedule and optional manual trigger.
5. Test the workflow by clicking “Run workflow” and verifying the sheet update.
6. Set up an IFTTT applet that posts RSS headlines to Discord.
7. Configure Tasker to watch a Drive folder and invoke the webhook when a new file arrives.

**One honest limitation**

The free hosting options depend on the continued availability of the services. If GitHub Actions were to change its usage policy or if Google were to deprecate the service‑account method, the automation would break and I would need to migrate to another platform. This trade‑off means I must monitor the workflow logs regularly and be ready to adjust the script or move the job to a different free tier.
