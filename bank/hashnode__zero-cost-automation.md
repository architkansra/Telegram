# Zero-cost automation

# Zero‑Cost Automation

I built a zero‑cost automation pipeline that runs whenever new content is added to my feed. The system uses only free services and a few lines of code, and it can be set up in under an hour.

## Overview of the Stack
- **GitHub**: free repository hosting; I keep the script in a repo called `auto‑backup`.
- **Python 3.11**: the language I use for the script; I install it from the official source.
- **Requests library 2.31.0**: handles HTTP calls to the RSS feed and the backup endpoint.
- **IFTTT free tier**: I create a single applet that triggers the script when a new RSS item appears.
- **Zapier free plan**: I use one Zap that watches the same RSS feed and sends a webhook to the GitHub Actions endpoint.

## Step‑by‑Step Setup

1. **Create the repository**  
   I log into GitHub, click “New repository”, name it `auto-backup`, and leave it public. The free tier allows unlimited private repos, but I keep it public to avoid any hidden limits.

2. **Add the script**  
   In the repo I add a file `backup.py`. The script does the following:
   - Fetches the latest RSS entry using `requests.get('https://example.com/rss')`.
   - Extracts the article URL and title.
   - Sends a POST request to a webhook URL that triggers a GitHub Action.
   - The script logs the number of bytes saved to a local file for verification.

3. **Configure the webhook**  
   I go to the repository’s “Settings → Webhooks”, add a new webhook with the URL of a GitHub Action endpoint I will create later. The payload is set to `application/json`.

4. **Create the GitHub Action**  
   In the repo I add a file `.github/workflows/backup.yml` with the following content:
   ```yaml
   name: Backup RSS
   on:
     workflow_dispatch:
   jobs:
     run:
       runs-on: ubuntu-latest
       steps:
         - name: Checkout code
           uses: actions/checkout@v3
         - name: Set up Python
           uses: actions/setup-python@v4
           with:
             python-version: '3.11'
         - name: Install dependencies
           run: pip install requests
         - name: Run backup script
           run: python backup.py
   ```
   This workflow is triggered only when I manually start it, keeping the free tier usage low.

5. **Set up IFTTT applet**  
   I sign up for a free IFTTT account. I create an applet:
   - **Trigger**: “New feed item” from the RSS service, using the same feed URL.
   - **Action**: “Webhook” → “Make a request”. I set the method to `POST`, the content type to `application/json`, and the body to `{"url":"{{EntryUrl}}","title":"{{EntryTitle}}"}`. IFTTT’s free tier allows three active applets, which is sufficient for this single use case.

6. **Test the flow**  
   I add a new entry to the RSS feed, wait for IFTTT to fire, and watch the GitHub Action run. The Action logs appear in the “Actions” tab, confirming that the script executed and the backup file was created.

## Concrete Numbers and Limits
- **Requests**: The script makes one GET and one POST per new article. The free tier of the hosting service allows 1000 requests per month, which is ample for a low‑traffic blog.
- **IFTTT**: The free plan caps at three applets and
