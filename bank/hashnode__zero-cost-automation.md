# Zero-cost automation

# Zero-Cost Automation: My Free-Tool Stack

I stopped paying for automation tools after my monthly SaaS bill hit $47 for three simple workflows. I rebuilt the same logic using only free tiers, open-source software, and hardware I already owned. Here is the exact stack I use, with the numbers and steps attached.

## The tools that cost nothing

**GitHub Actions**  
Free for public repositories. Private repositories get 2,000 build minutes per month on the free plan. I use it for scheduled jobs that run on GitHub’s infrastructure, so I never provision a server.

**n8n (self-hosted)**  
The fair-code version is free to run on your own hardware. I run it on a Raspberry Pi 4 with 4 GB of RAM. It handles visual workflow building, webhooks, and HTTP requests without a monthly subscription.

**Google Apps Script**  
Completely free with a Google account. It runs JavaScript in Google’s cloud and can trigger on a timer or from a Google Sheet, Gmail, or Form. I use it to move data between spreadsheets and send webhook notifications.

**Cron + Bash on an old laptop**  
A repurposed ThinkPad running Linux handles file synchronization. `rsync` copies folders to an external drive every six hours, and a seven-day rotation keeps older versions.

## A concrete zero-cost workflow

I cross-post new blog entries to a Discord channel without using Zapier or IFTTT. Here is the step-by-step version:

1. Create a private GitHub repository called `blog-crosspost`.
2. Add the RSS feed URL as a repository secret named `RSS_URL`.
3. Add a Discord webhook URL as a secret named `DISCORD_WEBHOOK`.
4. Create `.github/workflows/crosspost.yml` with this schedule:

```yaml
name: RSS Crosspost
on:
  schedule:
    - cron: '0 */6 * * *'
  workflow_dispatch:

jobs:
  post:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Fetch and post
        env:
          RSS_URL: ${{ secrets.RSS_URL }}
          DISCORD_WEBHOOK: ${{ secrets.DISCORD_WEBHOOK }}
        run: |
          LATEST=$(curl -s "$RSS_URL" | grep -m1 '<title>' | sed 's/<[^>]*>//g')
          curl -H "Content-Type: application/json" \
            -d "{\"content\":\"New post: $LATEST\"}" \
            "$DISCORD_WEBHOOK"
```

5. Commit and push. The action runs every six hours at zero cost.

For more complex logic, I use n8n. A typical workflow reads a Google Sheet row, checks if the "status" column equals "ready," sends an HTTP POST to an invoice API, and updates the sheet. Running it locally means no workflow execution limits, but I am responsible for keeping the Pi powered and updated.

## The honest trade-off

Zero-cost automation trades money for time. A paid tool might handle authentication retries, rate limits, and uptime monitoring out of the box. With the free stack, I spend roughly four to six hours per month debugging failed cron jobs, refreshing expired OAuth tokens, and restarting services after a power outage. The automation is free, but it is not maintenance-free.

If you are comfortable reading logs and fixing broken scripts, the free stack works indefinitely. If your time is worth more than the subscription fee, pay for the tool.
