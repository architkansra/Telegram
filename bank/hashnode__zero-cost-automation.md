# Zero-cost automation

# Zero-Cost Automation: What I Actually Run for Free

I get asked this a lot: "What do you automate, and what does it cost?" The honest answer is that most of my useful automations cost nothing but time. I do not have a Zapier subscription. I do not pay for n8n cloud. My monthly automation bill is $0, and the things running on it save me roughly six hours a week.

Here is what I actually run, how I built it, and where the free tier starts to hurt.

## The Rule I Follow Before Building Anything

Before I automate a task, I write down three numbers:

- How many times I do it per month
- How long it takes per occurrence
- Whether it is painful enough that I will actually maintain the automation

If the math does not produce at least two saved hours per month, I skip it. Automation has a maintenance cost, and free tools often have the highest maintenance cost because you are the support team.

## The Stack That Costs Nothing

**1. GitHub Actions for scheduled jobs**

I use GitHub Actions for anything that runs on a schedule and does not need to be real-time. The free tier gives 2,000 minutes per month for private repos and unlimited for public ones. I have never come close to the limit.

A typical workflow for me:

```yaml
name: weekly-report
on:
  schedule:
    - cron: "0 8 * * 1"
jobs:
  report:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install -r requirements.txt
      - run: python report.py
      - uses: actions/upload-artifact@v4
        with:
          name: report
          path: output.csv
```

This runs every Monday at 8 AM UTC, generates a CSV, and stores it as an artifact I download. No server. No cron daemon to babysit.

The catch: GitHub Actions scheduled workflows can be delayed by minutes to hours during high load, and they are disabled after 60 days of repo inactivity. I keep a weekly commit in the repo to prevent that.

**2. Self-hosted n8n on a free Oracle Cloud VM**

Oracle Cloud has an "Always Free" tier that includes up to two AMD-based compute instances with 1 GB RAM each, plus 200 GB of block storage. I run n8n on one of them with Docker.

```bash
docker run -d --name n8n \
  -p 5678:5678 \
  -v n8n_data:/home/node/.n8n \
  -e N8N_BASIC_AUTH_ACTIVE=true \
  -e N8N_BASIC_AUTH_USER=admin \
  -e N8N_BASIC_AUTH_PASSWORD=change-this \
  n8nio/n8n
```

n8n gives me visual workflows with webhooks, branching, and 400+ integrations. The self-hosted version has no execution limits, which is the main reason I chose it over Make or Zapier.

The catch: I am responsible for updates, backups, and SSL. I put it behind Caddy for automatic HTTPS and back up the volume to a second Oracle instance weekly with a simple rsync cron.

**3. Google Sheets as a database**

For anything small, Google Sheets is unbeatable. I use Apps Script (free, runs on Google's servers) to trigger webhooks, send emails, and update rows.

```javascript
function onEdit(e) {
  const sheet = e.source.getActiveSheet();
  if (sheet.getName() !== "Leads") return;
  const row = e.range.getRow();
  const email = sheet.getRange(row, 2).getValue();
  if (!email) return;
  UrlFetchApp.fetch("https://your-webhook-url", {
    method: "post",
    contentType: "application/json",
    payload: JSON.stringify({ email })
  });
}
```

This fires every time I add a lead. No server needed.

The catch: Apps Script has a 6-minute execution limit per run and daily quotas. For heavy processing, it breaks. For webhooks and light transforms, it is perfect.

**4. Cron on a free-tier VPS**

When GitHub Actions is too slow and n8n is overkill, I use plain cron on the same Oracle VM:

```
0 */6 * * * /opt/scripts/sync.sh >> /var/log/sync.log 2>&1
```

Six lines. Runs every six hours. Logs to a file. Boring and reliable.

## The Automations That Earn Their Keep

Here are five I run weekly:

1. **Lead capture to CRM**: Form submission on my site triggers n8n, which writes to Google Sheets, sends a Slack message to me, and adds the contact to my email list. Saves about 15 minutes per lead.
2. **Weekly metrics email**: GitHub Action pulls data from three APIs, formats a summary, emails it to me every Monday. Saves about 40 minutes of manual reporting.
3. **Invoice reminders**: Apps Script checks a "Invoices" sheet daily and emails clients with unpaid invoices past 14 days. Saves me from awkward follow-ups.
4. **Backup sync**: Cron job rsyncs my n8n data and a few folders to a second Oracle instance. Saves me from a single point of failure.
5. **Content repurposing**: n8n takes a finished blog post URL, fetches it, splits it into social snippets with an LLM API, and drafts posts in Buffer's free tier. Saves about an hour per post.

## Where Zero-Cost Breaks Down

I want to be honest about the limits, because I have hit all of them.

**Free tiers have hard ceilings.** Make's free plan gives 1,000 operations per month. That sounds like a lot until you have a workflow that loops over 200 rows. I migrated to self-hosted n8n specifically because of this.

**Self-hosting is not free in time.** The Oracle VM is free in dollars. It is not free in attention. I spend about two hours a month updating Docker images, rotating logs, and checking disk space. If your time is worth more than $30 an hour, paying $20 a month for managed hosting is the better deal.

**Reliability is your problem.** Managed services have status pages and on-call engineers. My setup has me. When n8n goes down at 2 AM, I find out when I wake up. For non-critical automations, that is fine. For anything customer-facing, it is not.

**Secrets management is manual.**
