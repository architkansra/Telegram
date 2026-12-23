# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Run for Free

I run about fifteen automations across my side projects and none of them cost a dollar in hosting or software. That is not a brag about being clever. It is a statement about how much of the internet's automation layer is now free if you are willing to accept constraints and do a little glue work.

This is the stack, the specific automations, and the one place where "free" stops being a good deal.

## The four pieces that do everything

**1. GitHub Actions for scheduled jobs.** Public repositories get unlimited minutes on the free tier. I keep a private repo called `automation-hub` with a handful of workflow files that run on cron schedules. Each one is a Python script in a folder. GitHub checks out the repo, runs the script, exits. No server to babysit.

A typical workflow file looks like this:

```yaml
name: weekly-digest
on:
  schedule:
    - cron: '0 8 * * 1'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install requests
      - run: python scripts/weekly_digest.py
```

**2. Google Apps Script for anything touching Google data.** Sheets, Gmail, Calendar, Drive. It is free, runs in Google's cloud, and triggers on time-based or event-based schedules. I use it for the boring stuff: copying rows between sheets, sending myself a weekly summary email, filing receipts into a Drive folder by month.

**3. Make.com free tier for connecting third-party apps.** One thousand operations per month. That sounds small until you realize most of my scenarios run three or four operations each, which means roughly two hundred fifty scenario runs per month. Plenty for a solo operator.

**4. n8n self-hosted on a free Render or Fly.io instance for the complicated stuff.** When a Make.com scenario would eat too many operations, or when I need branching logic, I drop into n8n. Self-hosting it on a free tier container is more work, but it removes the operation cap.

## Three automations that save me the most time

**Weekly content digest.** Every Monday at 8am, a GitHub Actions job pulls the last seven days of analytics from three sources, formats them into a markdown table, and commits the result to a private repo. I read it in five minutes with coffee. Before this, I spent thirty minutes clicking through dashboards. That is roughly twenty hours a year back.

**Lead intake to CRM.** A Make.com scenario watches a Google Form. On submission it creates a row in a Google Sheet, sends a templated email to the lead, and posts a notification to a Slack channel. Four operations per lead. At my current volume that is maybe sixty operations a month.

**Receipt filing.** A Gmail filter labels incoming receipts. An Apps Script runs daily, reads the labeled messages, downloads attachments to a Drive folder named by month and vendor, and marks the messages as processed. I have not manually filed a receipt in over a year.

## The numbers that matter

- GitHub Actions free minutes: two thousand per month for private repos, unlimited for public. My hub uses about four hundred.
- Make.com free operations: one thousand per month. I use roughly two hundred.
- Apps Script quotas: six minutes per execution, twenty thousand calls per day. I have never hit either.
- Render free tier: enough to keep an n8n instance awake if you accept it sleeping after fifteen minutes of inactivity.

## The honest limitation

Free automation is cheap in money and expensive in time. Every free tier has a ceiling, and when you hit it, you are doing engineering work to stay under it. I have spent entire evenings rewriting a Make.com scenario to shave off two operations per run. I have debugged GitHub Actions cron jobs that silently failed because of a YAML indentation error I could not see. I have rebuilt an n8n flow because the free hosting instance restarted and dropped its in-memory state.

The trade-off is this: paid automation tools sell you reliability and support. Free automation sells you ownership of every failure. If your automation runs a business process that costs real money when it breaks, the free stack is the wrong choice. If it runs a personal process that you can fix tomorrow, the free stack is genuinely hard to beat.

## Where I would start if I were starting over

Pick one repetitive task that takes you ten minutes a week. Automate just that. Use GitHub Actions if it is code-friendly, Apps Script if it touches Google data, Make.com if it connects two apps you already use. Resist the urge to automate everything at once. The first automation teaches you the failure modes. The fifth one is where it starts to feel like leverage.

One task. One script. One week. Then decide if the free stack fits how you actually work.
