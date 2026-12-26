# Zero-cost automation

# Zero‑Cost Automation

I have built a fully automated workflow that runs without any monetary outlay, using only tools that are freely available. The system is completely self‑contained and can be reproduced with a handful of steps.

## Identify the trigger

I start by watching a Google Form that collects new entries. The form is set to send an email notification each time a response is submitted. That email is the trigger for the automation.

## Capture the trigger with a free service

I use IFTTT’s free webhook service to listen for that email. When the email arrives, IFTTT fires a POST request to a small Google Cloud Function that I have created. The function is written in Python and is completely free to run.

## Process the data

Inside the Cloud Function I parse the email body, extract the relevant fields, and write the data to a Google Sheet using the Google Sheets API. The sheet acts as a simple database that any downstream step can read.

## Schedule the next step

The Google Sheet is set to trigger a GitHub Action via a webhook. The Action runs a short Python script that reads the new rows, formats a tweet, and posts it to my Twitter account using the Twitter API v2. The script is only 20 lines and runs on GitHub’s free compute minutes.

## Verify and iterate

After the first few cycles I check the Google Sheet and the Twitter timeline to confirm that each new form entry appears as a tweet within a few minutes. If a mismatch occurs, I adjust the parsing logic in the Cloud Function and redeploy.

## One honest limitation

The free tier of the Cloud Function has a strict execution time cap per invocation. If the parsing step takes longer than the allowed limit, the function aborts and the tweet is not posted. To avoid this, I keep the processing logic lightweight and split complex tasks into separate functions when needed. This trade‑off means I must stay within the time budget, which sometimes requires simplifying the data transformation.

The entire pipeline — email → IFTTT webhook → Cloud Function → Google Sheet → GitHub Action → Twitter — costs nothing beyond the free accounts I already maintain. It can be set up in under an hour, and once running it requires no further manual intervention.
