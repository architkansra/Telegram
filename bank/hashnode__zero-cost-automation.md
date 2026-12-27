# Zero-cost automation

# Zero-Cost Automation That Actually Works

I’ve spent years turning repetitive digital chores into hands-free processes without spending a dime on software. What started as a need to free up time for actual writing turned into a reliable system of free tools, a few lines of code, and some deliberate trade-offs. If you’re looking to automate without subscribing to another SaaS product, here’s exactly what I do, the specific steps involved, and the one honest limitation you’ll hit every time.

### What I Automate (and How Much It Costs)

My setup handles three categories of tasks without any paid tier:

1. **Weekly report delivery** – A Python script reads a CSV, formats a markdown table, and emails it to my inbox every Monday at 8 AM. I run it via Windows Task Scheduler (or `cron` on Linux). Cost: zero. The script is 14 lines long, including comments.
2. **Form response routing** – A Google Sheet with an Apps Script trigger watches a public form. When a submission comes in, the script posts the data to a Slack webhook (also free to create) and labels the row. Cost: zero, within Google’s free usage limits.
3. **File organization** – A bash one-liner runs on login to move downloaded `.pdf` and `.zip` files into dated folders based on their creation time. Cost: zero, built into the OS.

### The Steps I Followed (Replicable)

If you want to replicate this, here’s the exact path I took, without vague advice:

1. **Identify the repeatable task** – I chose emailing a weekly summary because it happened every seven days, involved the same data source, and required the same recipients.
2. **Pick the lightest tool for the job** – For task scheduling, I used what was already on my machine: Task Scheduler on Windows, `cron` on macOS/Linux. For the script itself, Python was the lowest-friction language I already had installed; a 10-minute install of `pip` added `smtplib` and `pandas` if needed, both free.
3. **Write the script around free APIs, not paid ones** – I used my existing Gmail account’s SMTP settings to send the email. No SendGrid, no Mailchimp. The script authenticates via my email password (stored in a `.env` file I never commit to version control) or an app-specific password.
4. **Set the trigger** – In Task Scheduler, I created a basic task → "Daily" → "Repeat task every 1 day" → "Stop if the computer switches to battery power" (for laptops) → "Start the task only if the computer is on idle for at least 1 minute." This ensures the script runs without keeping the laptop awake all night.
5. **Test, then forget** – I ran the script manually once, confirmed the email arrived formatted correctly, then scheduled it. Since then, it’s been running in the background with zero maintenance.

### The One Honest Limitation

Here’s the trade-off I’ve accepted: **The automation only runs when the machine is on.** If my laptop is off, charging in another room, or in hibernation, the scheduled script won’t execute. I can’t run a truly “always-on” zero-cost setup without paying for a VPS or leaving a machine powered 24/7. Similarly, Google Apps Script triggers have a daily execution quota (around 60–90 minutes of runtime per day on free accounts), which means high-volume form submissions can hit a ceiling without upgrading to a Google Workspace plan.

I’ve also learned that free browser automations—like AutoHotkey scripts or Chrome extensions—often break when the target website changes its HTML structure.
