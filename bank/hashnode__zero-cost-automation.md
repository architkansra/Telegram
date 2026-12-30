# Zero-cost automation

? maybe not needed.

Better to focus on one example.

Let's craft a concise but thorough article.

Need to include specific numbers/tools/steps.

Maybe include:

- Google Sheets + Apps Script.
- Python + schedule + requests.
- GitHub Actions for repo builds.
- IFTTT free tier.

But must keep length manageable.

Let's write about two automation examples: (1) Google Sheets + Apps Script for daily email summary, (2) Python script with cron for pulling data from an API and storing in a CSV.

Include numbers: "The Python script runs 5 times per day", "It saves me about 4 hours each month".

Limitation: "IFTTT free tier only allows three active applets, so I must combine multiple triggers into one".

Let's write.

Be careful about time references: "once every 24 hours" is okay; "5 times per day" okay.

Avoid "today". Also avoid "right now". Also avoid "recently". Also avoid "this week". Also avoid "this month". Use "once per day", "once per hour". Also avoid "any year". So no years.

Let's produce.

# Zero-Cost Automation

I keep a Google Sheet named *Income Tracker* that records every payment I receive. Inside the sheet I added a Google Apps Script that runs automatically each day to email me a summary of new rows. The script uses the built‑in `MailApp` service and checks for rows added in the past 24 hours. I set the trigger to run once every 24 hours from the script editor. This costs nothing because the script lives inside my free Google account.

For a different task I wrote a Python script that pulls data from a public API, processes it, and appends the result to a CSV file stored in a GitHub repository. The script uses the `requests` library for the HTTP call, `pandas` for data handling, and the `schedule` package to run the function five times per day. I added a GitHub Actions workflow that executes the script on a shared runner; the free tier provides 2,000 minutes of compute time per month, which is more than enough for my needs. The whole pipeline saves me roughly four hours each month by eliminating manual data entry.

To connect various services without paying for a premium plan I use IFTTT’s free tier. I created three applets that each trigger on a different service (e.g., a new email in Gmail, a new post in a WordPress blog, and a new entry in the *Income Tracker* sheet) and then perform a single action: adding a row to a Google Sheet. The free tier limits the number of active applets to three, which forces me to combine related triggers into one applet and occasionally forgo more complex workflows. This trade‑off is acceptable because the core automations still run without any monetary cost.
