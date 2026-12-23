# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks: How I Run a Solo Operation Without Paying for a Single Tool

I run a content pipeline that publishes across three platforms, processes incoming leads, and logs everything to a spreadsheet. My monthly software bill for automation is zero dollars. Not because I found a magic free tier—because I stopped treating automation as a product to buy and started treating it as a set of behaviors to wire together.

Here is what actually works.

## The Stack (All Free, All Still Free)

- **Make.com** — free tier gives 1,000 operations per month. Enough for a solo operator if you batch.
- **Google Sheets** — acts as database, CRM, and log.
- **Gmail + filters** — triage layer.
- **Zapier** — only used as backup; 100 free tasks/month. I rarely touch it.
- **Notion** — free personal plan, holds SOPs and templates.
- **GitHub Actions** — free for public repos; I use it for scheduled scripts.

That is the entire stack. Nothing costs money. Nothing has a trial that expires in 14 days.

## Playbook 1: Content Distribution Loop

I write one piece of long-form content. It gets repurposed automatically.

**Trigger:** New row added to a "Content Queue" Google Sheet with columns: Title, Body, Status, PublishDate.

**Make.com scenario:**
1. Google Sheets "Watch Rows" trigger fires on new row where Status = "Ready."
2. Text transformation: I use a custom formula column in Sheets to split the body into 3 chunks (intro, middle, conclusion). Make reads these as separate variables.
3. HTTP module posts to platform A's API (a WordPress REST endpoint on my site). Headers include basic auth token stored in Make's connection vault.
4. Email module sends formatted version to my newsletter provider's inbound address.
5. Update row status to "Published" with timestamp.

**Operation count:** ~6 per piece. At 1,000 operations/month, that is roughly 166 pieces before I hit the ceiling. I publish 12-15 pieces per month. I am nowhere near the limit.

## Playbook 2: Lead Capture and Routing

A form submission on my site triggers a webhook. Make receives it, parses the payload, and:

1. Appends a row to "Leads" sheet with name, email, source, timestamp.
2. Sends me a Telegram message via bot API with the lead details. Telegram bots are free. I created mine with BotFather in under two minutes.
3. If the lead's email domain matches a known client domain (checked against a "Clients" sheet via a Make search module), it routes to a "VIP" tab and sends a different Telegram alert with a 🔔 prefix. Everything else goes to "General."
4. If no response from me within 48 hours, a scheduled Make scenario (daily at 9 AM) finds stale rows and sends a follow-up reminder email to me.

**The trick:** The 48-hour check is a separate scenario that runs on a schedule, not a delay module. Delay modules burn operations while waiting. Scheduled checks do not.

## Playbook 3: GitHub Actions for Scheduled Scripts

Some things Make cannot do cheaply—like fetching data from an API that requires OAuth token refresh, or running a Python script that processes a CSV.

I have a GitHub repo with a `.github/workflows/daily.yml` file:

```yaml
name: Daily Data Pull
on:
  schedule:
    - cron: '0 6 * * *'
jobs:
  pull:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install requests gspread oauth2client
      - run: python scripts/pull_data.py
        env:
          SHEETS_CREDENTIALS: ${{ secrets.SHEETS_CREDENTIALS }}
```

The script pulls metrics from two APIs, writes to Google Sheets via gspread, and exits. GitHub gives 2,000 free minutes per month on private repos and unlimited on public ones. My script runs for about 40 seconds. I use roughly 20 minutes per month.

**Honest limitation:** GitHub Actions cron jobs on free accounts can be delayed by up to 15 minutes during high load. My 6 AM job sometimes fires at 6:12. If you need exact timing, this will frustrate you. I do not need exact timing, so it does not matter.

## Playbook 4: Email Triage Without an Inbox Manager

I use Gmail filters plus a Make scenario to replace what most people pay $15/month for.

**Filters in Gmail:**
- Emails from specific senders → label "Action Required" + forward to a dedicated address.
- Emails containing "invoice" or "payment" → label "Finance" + star.
- Everything else → skip inbox, label "Bulk."

**Make scenario:** Watches the "Action Required" label. For each email:
1. Parses sender name and subject.
2. Creates a task in my Notion database via Notion API (free).
3. Moves email to "Processed" label so it does not trigger again.

**Why not Zapier?** Zapier's Gmail trigger on free tier checks every 15 minutes. Make's Gmail trigger on free tier also polls every 15 minutes. Identical. I chose Make because its Google Sheets module is more flexible for multi-step lookups.

## The Honest Trade-Off

Here is where I will be direct: free tiers have real ceilings, and the ceilings are not always where you expect.

Make's 1,000 operations per month sounds generous. But if you build a scenario with 8 modules and it runs 50 times a month, that is 400 operations. Add two more scenarios and you are at 900. I have hit the ceiling twice. Both times, I solved it by combining modules—using a single "Text Aggregator" module instead of three separate HTTP calls—and by moving the most frequent, lowest-value automation (a daily summary email) into a GitHub Actions script instead.

The second trade-off is support. When a Make scenario breaks at 2 AM, there is no live chat. There is community forum and documentation. I have spent 45 minutes debugging a scenario that a paid plan's priority support would have resolved in 5. That is the real cost of zero cost: your time becomes the support tier.

## The Rule I Follow

Every automation must justify its existence by saving at least 3 hours per month. If it saves 1 hour but costs 2 hours of maintenance, I delete it. I have deleted 11 automations since I started. I currently run 7. Those 7 save me roughly 18 hours per month combined, and they cost zero dollars.

The constraint of free tiers forced me to build fewer, better automations. I think that is actually
