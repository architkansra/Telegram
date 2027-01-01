# Zero-cost automation

# Zero-Cost Automation for Online Earning Workflows

I spent $0 building the automation that handles my lead capture, follow-up reminders, and payout tracking. Not "free trial" zero. Actually zero. The only cost was an old laptop sitting on a shelf and a few weekends of configuration.

Here is the exact stack I use, the workflow I built with it, and the one trade-off I accept every day.

## The stack

I run everything on three layers:

1. **n8n self-hosted via Docker** on an old laptop with 8 GB of RAM. It handles the visual workflow logic.
2. **GitHub Actions** for scheduled triggers. A cron job fires every 15 minutes to wake up the workflow if the laptop is online.
3. **Google Sheets** as the database and **Telegram Bot API** for instant notifications.

No monthly subscriptions. No credit card required.

## A concrete workflow: lead capture to payout log

This is the automation I actually use for my online earning system.

### Step 1: Capture
A visitor fills out a Google Form. The form writes directly to a Google Sheet. Columns include: `timestamp`, `email`, `offer`, `status`.

### Step 2: Trigger
A GitHub Action runs on a `schedule` event:
```yaml
on:
  schedule:
    - cron: '*/15 * * * *'
```
It sends an HTTP request to my self-hosted n8n webhook.

### Step 3: Process
Inside n8n, the workflow:
1. Reads new rows from Google Sheets where `status` is empty.
2. For each row, sends a Telegram message to me: `New lead: {{email}} for {{offer}}`.
3. Waits for my reply (manual trigger in n8n) or auto-approves if the offer is under $50.
4. Writes `processed` back to the `status` column and appends a row to a separate `payouts` sheet with the amount and date.

### Step 4: Notify
If the payout sheet crosses $100 in pending earnings, n8n sends me a Telegram alert so I know to initiate a withdrawal.

## Numbers that matter

- **Monthly software cost:** $0.
- **Self-hosted n8n limit:** None, other than the hardware it runs on.
- **GitHub Actions free minutes:** 2,000 minutes per month for private repositories. My 15-minute cron uses a fraction of that.
- **Google Sheets API quota:** 500 requests per 100 seconds per project. I stay well under that with under 100 leads per week.
- **Setup time:** Roughly 12 hours across two weekends, mostly spent debugging OAuth for Google Sheets and port-forwarding on my home router.

## The honest limitation

The trade-off is reliability. Because n8n runs on a laptop in my apartment, if the power goes out or the Wi-Fi drops, the automation stops. I traded money for uptime. A $5 VPS would remove that single point of failure, but then it would no longer be zero-cost. I monitor it with a simple Telegram heartbeat every morning, and if I miss two heartbeats in a row, I know the laptop is offline.

If you are comfortable maintaining a Docker container and accepting occasional downtime, this stack works. If you need guaranteed 24/7 execution without touching hardware, zero-cost automation will eventually cost you in time instead of money.
