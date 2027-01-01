# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying for SaaS

I built my first automation because I was tired of copying data between a spreadsheet and an email client by hand. The cheapest commercial tool wanted fifteen dollars a month for a single two-step workflow. I refused to pay it, so I spent a weekend wiring together free tools instead. That setup has been running unattended for years, and it cost nothing to deploy.

Here is the stack I actually use, the exact steps I followed, and the one trade-off you should know about before you start.

## The tools I rely on

I run everything on hardware I already owned: an old laptop running Linux and a free GitHub account. No credit card, no trial countdown, no usage dashboard that nags you to upgrade.

**n8n (self-hosted)**
I run n8n in a Docker container on the laptop. It handles the visual workflow builder: trigger on a new file in a folder, parse the contents, send an HTTP request, write to a Google Sheet via the Sheets API. Because I self-host it, there is no per-task pricing. The only limit is my laptop’s RAM and uptime.

**GitHub Actions**
For jobs that need to run on a schedule without keeping a laptop awake, I use GitHub Actions on a private repository. The free tier includes a fixed number of minutes per billing period for private repos, which is enough for my light workflows: a daily check of a public API, a nightly backup of a database, and a weekly report compiled into a Markdown file.

**Google Apps Script**
When the workflow touches Google Workspace, I write a small Apps Script bound to a Sheet. It triggers on form submission or on a time-driven trigger, copies rows to another tab, and sends an email. It runs on Google’s infrastructure, so I do not manage a server at all.

**Shell scripts and cron**
For anything local—renaming files, resizing images, moving logs—I write a Bash script and schedule it with cron. Zero dependencies beyond the operating system.

## A concrete workflow I run every day

Every morning, a script pulls a CSV export from a vendor’s FTP server, validates that it has exactly twelve columns, and flags any row where the total column is negative. If it finds errors, it posts a message to a private Slack channel via an incoming webhook. If the file is clean, it appends the rows to a master spreadsheet and emails me a one-line summary.

Here is the step-by-step:

1. **Set up the trigger.** In n8n, I added an FTP node configured to poll a specific directory every fifteen minutes. It downloads only files newer than the last run timestamp.
2. **Validate the data.** A Function node reads the CSV, splits it by line, and checks column count. If a row is malformed, it throws an error that stops the workflow and sends an alert.
3. **Transform and load.** A second Function node maps the vendor’s column names to my internal schema. An HTTP Request node POSTs the cleaned rows to a Google Apps Script web app that writes them to a Sheet.
4. **Notify.** If the HTTP Request returns a 200, an Email node sends me a summary with the row count. If it fails, a Slack node posts the error message.

The whole workflow processes about 200 rows per run and takes under ten seconds. I have not touched it manually in eighteen months.

## Where I draw the line on “zero cost”

Nothing is truly free. The laptop draws electricity, and if it loses power, the n8n container stops. I mitigate this with a cheap uninterruptible power supply and a cron job that restarts the container on boot, but the hardware is still a single point of failure.

GitHub Actions minutes are also finite.
