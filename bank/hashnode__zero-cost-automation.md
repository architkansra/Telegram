# Zero-cost automation

# Zero‑Cost Automation

I have built a fully automated workflow without spending a single cent. The system reads data from a Google Sheet, processes it with a Python script on a free cloud instance, and posts a GitHub issue whenever new rows appear. All components are free to use, and the design works at any time without manual steps.

## Data source

I create a Google Sheet with three columns: ID, Title, and Description. The sheet is shared with a free Google account, and I set up a simple header row that never changes. Each new entry is added manually or by another free tool, but the automation only reacts when a new row is appended.

## Trigger mechanism

I use the free IFTTT service to monitor the sheet. I create an applet that fires when a new row is added to the sheet. The applet’s check interval is set to the minimum allowed by the free plan, which is every 15 minutes. This interval ensures that changes are captured quickly while staying within the free limits.

## Processing step

The applet sends a webhook to a Python script hosted on Oracle Cloud’s always‑free compute instance. The script runs on a schedule that starts automatically when the webhook arrives. It reads the JSON payload, extracts the Title and Description, and formats a GitHub issue body.

I write the script with the `requests` library (installed via `pip` in the cloud environment). The script contains a function that creates the issue via GitHub’s REST API, using a personal access token stored as an environment variable. The token is generated once in the GitHub developer settings and never expires unless manually revoked.

## Action

The script posts the issue to a dedicated repository under my free GitHub account. I configure the repository’s default branch to `main` and enable issue creation for the free tier, which allows unlimited public issues. The newly created issue includes a link back to the original row, so anyone can trace the automation’s origin.

## Scheduling and reliability

The cloud instance runs a lightweight `cron` job that checks for the presence of a “heartbeat” file created by UptimeRobot’s free ping service. UptimeRobot pings the instance every five minutes to keep it awake. If the script fails to complete within the allotted time, the heartbeat is missing, and the next run will retry automatically. This design eliminates the need for a paid scheduler.

## Concrete numbers and tools

- Google Sheet: free, unlimited rows, 15 GB storage.
- IFTTT free plan: 5 applets, 15‑minute check interval, unlimited webhooks.
- Oracle Cloud always‑free compute: 2 OCI units, 1 GB RAM, 50 GB block storage, no time limit.
- Python 3.9, `requests` library, `pip` package manager.
- GitHub free tier: unlimited public repositories, 2 GB storage for issues.
- UptimeRobot free tier: 50 monitors, 5‑minute ping interval.

## One honest limitation

The free IFTTT plan limits the number of applets to five and the check frequency to every 15 minutes. If you need sub‑minute responsiveness or more than five automations, you must either consolidate tasks or accept the delay. This trade‑off is the only constraint I have encountered; all other components run without cost.

## Summary

By chaining a free spreadsheet, a free webhook service, a free cloud compute instance, and a free code repository, I achieve end‑to‑end automation without any monetary outlay. The workflow is repeatable, requires only occasional manual input to add rows, and can be extended to other triggers such as email attachments or RSS feeds using the same free tools. The sole limitation is the applet count and check interval on the free IFTT
