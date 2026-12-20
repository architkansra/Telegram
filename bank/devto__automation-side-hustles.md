# Automation side hustles

# Automating Your Side Hustle

I started by mapping out the repetitive tasks in my freelance design workflow. The first step was to list every manual action that ate more than five minutes: exporting assets, renaming files, updating client portals, and generating weekly invoices. I then chose three tasks to automate first because they required the least domain knowledge.

For exporting assets, I wrote a Python script that uses the Pillow library to batch‑resize images to the exact dimensions my clients request. The script runs on a schedule set by the `cron` utility on my Linux workstation, and it saves the output to a designated Dropbox folder. In testing, the script processed 120 images in under two minutes, freeing about 10 hours of work each month.

Next, I automated file renaming. Using a small Bash script combined with the `rename` command, I renamed all assets according to a client‑specific pattern (clientname_date_resolution). I scheduled this script to run after each export, so the files are always correctly labeled without any manual steps.

For invoicing, I integrated the `stripe` API with a Google Sheet. The Python script pulls transaction data from Stripe, calculates the total amount due, and writes a new row into the sheet. I then set up an automatic email via `Mailgun` to send the PDF invoice to the client. This end‑to‑end flow reduced the time I spend on billing from roughly two hours per week to under fifteen minutes.

To keep everything reliable, I added simple logging with the `loguru` library and configured email alerts for any script failure. Monitoring is done through a free instance of UptimeRobot, which pings my server endpoint every five minutes and notifies me on Slack if a job stalls.

**Limitation**: The biggest trade‑off is ongoing maintenance. Each time a client changes their file specifications or Stripe updates its API, I must adjust the scripts. This means I spend a few hours each month keeping the automation current, which can erode the time savings if the workload is low.
