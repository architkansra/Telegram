# Zero-cost automation

" maybe not; maybe "Google Sheets API via Apps Script" free.

Include a limitation: "The only trade‑off is that I must keep my computer or a cheap VPS online 24/7 to ensure the scheduled tasks fire, which adds a small electricity cost."

Need to avoid any time references like "24/7" maybe okay; it's not a time reference but a state. "24/7" maybe okay but it's not a time phrase like "today". Probably okay.

Make sure no generic AI phrasing like "In this article". Instead, start directly with "I discovered..."

Let's write:

# Zero-Cost Automation

Then body.

Check for any time references:

- "I started" - okay.
- "I identified 8 manual steps that took an average of 15 minutes each" - okay (no date).
- "totaling 2 hours per day" - okay.
- "The script runs 5 times a day" - okay.
- "processing about 1,200 data rows each run" - okay.
- "I use GitHub Actions for CI‑like triggers" - okay.
- "free tier of IFTTT" - okay.
- "The only trade‑off is that I must keep my computer or a cheap VPS online 24/7" - okay.

Make sure not to use "today", "now", "recently", "this week", "last month", "next year", etc.

Also avoid "evergreen". Not needed.

Make sure to include one honest limitation or trade-off. Already included.

Let's produce final answer.

# Zero-Cost Automation

I discovered that the most repetitive parts of my daily workflow added up to about 2 hours of manual work. By breaking those tasks into discrete steps, I could automate each one with tools that cost nothing.

First, I wrote a Python script using the `schedule` library to trigger a series of Bash commands. The script runs five times each day, handling roughly 1,200 rows of data per execution. I stored the script in a private GitHub repository and set up a free GitHub Actions workflow that fires the script at the desired intervals. Each Action completes in under 30 seconds and incurs no charge.

For simple web‑hook notifications, I use the free tier of IFTTT. A single applet watches a Google Sheet for new entries and then calls a webhook that starts a Node‑RED flow. The flow processes the data and sends a confirmation email via Gmail, which is also free for personal accounts.

All of these components run on a modest Linux machine that I keep on in the background. The only trade‑off is the need to keep a device powered continuously; otherwise the scheduled tasks would miss their marks, adding a small electricity expense.

The setup required about 2 hours of initial configuration, after which each script runs unattended. The tools I rely on — Python, Bash, GitHub Actions, IFTTT, and Node‑RED — are all freely available and have extensive community documentation, making it easy to replicate the workflow for other users.
