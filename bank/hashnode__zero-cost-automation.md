# Zero-cost automation

# Zero-Cost Automation: Building Workflows Without Spending a Dime

I've automated dozens of repetitive tasks across my projects without paying for Zapier, Make, or n8n cloud plans. The trick isn't finding free tiers—it's stitching together tools that are genuinely free forever, not just free for 100 runs a month.

Here's the stack I actually use in production.

## The Core Engine: GitHub Actions

Most developers overlook GitHub Actions as a general-purpose automation platform. It's not just for CI/CD. You get 2,000 free minutes per month on private repos (unlimited on public), and the workflow syntax handles conditional logic, loops, and HTTP requests natively.

A real example: I monitor a competitor's pricing page for changes. Every 6 hours, a workflow runs a Python script that fetches the page, extracts the pricing table with BeautifulSoup, compares it against a stored JSON file, and posts to a private Discord webhook if anything shifted. Total cost: $0. Runs: ~120/month. Minutes used: ~40.

```yaml
name: Price Monitor
on:
  schedule:
    - cron: '0 */6 * * *'
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install requests beautifulsoup4
      - run: python check_prices.py
        env:
          DISCORD_WEBHOOK: ${{ secrets.DISCORD_WEBHOOK }}
```

The `check_prices.py` script is 60 lines. It handles retries, parses the HTML defensively, and only alerts on meaningful changes (ignoring whitespace or timestamp updates).

## Data Storage: GitHub Gists as a Free Database

Need to persist state between runs? Don't spin up a database. Use a secret Gist as a key-value store. The GitHub API lets you read and update a single file in a Gist with a PAT token.

```python
import os
import requests
import json

GIST_ID = os.environ['GIST_ID']
TOKEN = os.environ['GH_TOKEN']

def read_state():
    headers = {'Authorization': f'token {TOKEN}'}
    r = requests.get(f'https://api.github.com/gists/{GIST_ID}', headers=headers)
    files = r.json()['files']
    return json.loads(files['state.json']['content'])

def write_state(data):
    headers = {'Authorization': f'token {TOKEN}'}
    payload = {'files': {'state.json': {'content': json.dumps(data)}}}
    requests.patch(f'https://api.github.com/gists/{GIST_ID}', headers=headers, json=payload)
```

This handles my "last seen" timestamps, processed ID sets, and configuration flags. One Gist per workflow. No schema migrations, no connection pooling, no bills.

## Notifications: Discord Webhooks > Email

Email deliverability is a headache. Discord webhooks are instant, free, support markdown, embeds, and threading. I create a private server with channels per workflow: `#price-alerts`, `#deploy-status`, `#cron-failures`. The webhook URLs live in GitHub Secrets.

For mobile push without an app: Discord's mobile notifications work reliably. If you need SMS, Twilio's free tier gives $15 credit—enough for ~1,000 messages—but I've never needed it.

## Scheduled Triggers Beyond Cron

GitHub Actions cron only runs on the hour/half-hour. Need 15-minute precision? Use a self-hosted runner on a Raspberry Pi or an old laptop. The runner picks up workflow runs just like GitHub's hosted runners, but you control the schedule with systemd timers or cron on the machine itself.

I run a Pi 4 in my closet handling:
- Certificate expiry checks every 15 minutes (certbot + custom script)
- DNS record validation every 30 minutes
- Local network device presence detection every 5 minutes

The Pi costs ~$5/year in electricity. That's as close to zero as it gets.

## Scraping Without Getting Blocked

Free automation often means scraping. Two rules keep me unblocked:

1. **Cache aggressively**. If I need the same page multiple times per run, I fetch once and reuse. `requests-cache` with a SQLite backend expires after 4 hours.
2. **Respect robots.txt and rate limits**. I add `time.sleep(random.uniform(2, 5))` between requests to the same domain. Most sites tolerate this.

For JavaScript-heavy sites, Playwright in headless mode runs fine in GitHub Actions. The `mcr.microsoft.com/playwright/python` Docker image has everything preinstalled. A typical scrape job uses 30-60 seconds of runner time.

## The Honest Limitation: Debugging Is Painful

Here's the trade-off nobody mentions: **you lose observability**.

No dashboard showing run history with timestamps, durations, and error traces. No "replay from step 3" button. When a workflow fails at 3 AM, you read the raw log in the Actions tab, guess the cause, push a fix, and wait for the next scheduled run—or manually trigger it and watch the live log.

I've spent 45 minutes debugging a selector change on a pricing table because the failure only happened in the headless browser, not locally. The fix was two lines. The iteration cycle was slow.

If you need reliable debugging, replay, and alerting on failure patterns, pay for a real platform. The free stack works when you can tolerate "check logs tomorrow" as your incident response.

## What This Stack Handles Well

- Scheduled API polling and change detection
- File transformation pipelines (CSV → JSON → DB)
- Static site deployment with custom build steps
- Cross-repo synchronization (labels, issues, wiki pages)
- Certificate monitoring and DNS validation
- Simple ETL: fetch → transform → commit to another repo

## What It Handles Poorly

- Event-driven triggers (webhook → action) without a public endpoint
- Long-running processes (>6 hours timeout)
- Workflows requiring human approval gates
- Complex branching logic with visual debugging
- High-frequency needs (>1,000 runs/day)

## Getting Started This Weekend

1. Create a private repo called `automation`
2. Add a `.github/workflows` directory
3. Create one workflow file per task
4. Store secrets in Settings → Secrets → Actions
5. Push. Watch the Actions tab.

Start with something low-stakes: a daily commit that updates a "last alive" timestamp in a README. Verify the cron fires. Then layer on complexity.

The first workflow takes an hour. The tenth takes ten minutes. The compounding value is real—my `automation` repo now saves me roughly 15 hours a week of manual checking, copying, and posting. All for the cost of a Raspberry Pi's electricity bill.
