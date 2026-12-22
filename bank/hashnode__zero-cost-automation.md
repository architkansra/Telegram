# Zero-cost automation

# Zero‑Cost Automation: Building Reliable Workflows Without Spending a Dime

I’ve spent the last few years stitching together scripts, APIs, and event‑driven triggers to eliminate repetitive manual work. The biggest surprise? Most of the heavy lifting can be done on free tiers that never ask for a credit card. Below is the exact stack I use, the concrete limits I hit, and the one trade‑off I accept every time.

## Why I chase a zero‑cost model

* **Predictable budgeting** – no surprise invoices when a workflow spikes.
* **Portability** – the same YAML or JSON definitions run on any provider that supports the spec.
* **Learning curve** – free tiers force you to understand the underlying mechanics rather than hiding them behind a paid UI.

## Core tools that stay free forever

| Tool | Free‑tier ceiling (as of the current offering) | What I use it for |
|------|-----------------------------------------------|-------------------|
| **GitHub Actions** | 2 000 minutes / month on public repos; 500 minutes on private repos | CI/CD, scheduled jobs, webhook responders |
| **GitLab CI/CD** | 400 minutes / month on shared runners (public & private) | Parallel pipelines, artifact storage |
| **n8n (self‑hosted on Oracle Cloud Always Free)** | 2 AMD‑based VMs, 1 GB RAM each, 100 GB block storage | Visual workflow editor, complex branching, retry logic |
| **Cloudflare Workers (Free)** | 100 k requests / day, 10 ms CPU per request | Edge‑side redirects, lightweight API glue |
| **Zapier Free** | 100 tasks / month, 5 single‑step Zaps | Quick “if this then that” prototypes before committing to code |

> **Note:** All of the above are free **as long as the provider keeps the current policy**. I treat the limits as hard constraints and design around them.

## A concrete end‑to‑end example: “New GitHub Issue → Slack notification → Trello card”

### 1. Trigger – GitHub Actions workflow

```yaml
name: Issue to Slack & Trello
on:
  issues:
    types: [opened]
jobs:
  notify:
    runs-on: ubuntu-latest
    steps:
      - name: Send to Slack
        uses: slackapi/slack-github-action@v1.23.0
        with:
          payload: |
            {
              "text": "New issue: ${{ github.event.issue.title }}",
              "blocks": [
                {"type":"section","text":{"type":"mrkdwn","text":"*<${{ github.event.issue.html_url }}|${{ github.event.issue.title }}>*\n${{ github.event.issue.body }}"}}
              ]
            }
        env:
          SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}

      - name: Create Trello card
        uses: actions/http-client@v1
        with:
          url: "https://api.trello.com/1/cards"
          method: POST
          headers: |
            Content-Type: application/json
          body: |
            {
              "key": "${{ secrets.TRELLO_KEY }}",
              "token": "${{ secrets.TRELLO_TOKEN }}",
              "idList": "${{ secrets.TRELLO_LIST_ID }}",
              "name": "${{ github.event.issue.title }}",
              "desc": "${{ github.event.issue.html_url }}\n\n${{ github.event.issue.body }}"
            }
```

* **Minutes used:** ~30 seconds per run → ~2 minutes per 4 issues. Well under the 500‑minute private‑repo quota.
* **Secrets:** Stored in the repo settings, never hard‑coded.

### 2. Fallback – n8n workflow (self‑hosted)

If the Actions runner is down or I need richer logic (e.g., conditional labeling, multi‑step approvals), I spin up the same flow in n8n:

1. **GitHub Trigger node** – listens to `issues.opened` via a webhook URL I register in the repo settings.
2. **IF node** – checks `issue.labels` for “urgent”.
3. **Slack node** – posts a formatted message (uses the same webhook secret).
4. **Trello node** – creates a card, adds a checklist derived from the issue body.
5. **Error handling** – “Continue On Fail” + “Retry” (3 attempts, 30 s back‑off).

The n8n instance runs on an Oracle Cloud **Always Free** VM (1 CPU, 1 GB RAM). The whole container (Docker image `n8nio/n8n:latest`) consumes ~150 MB RAM, leaving headroom for other services.

### 3. Edge‑side shortcut – Cloudflare Worker

For ultra‑low latency (e.g., a public status page that pings the GitHub API), I deploy a 30‑line Worker:

```js
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/issue-count') {
      const resp = await fetch('https://api.github.com/repos/owner/repo/issues?state=open', {
        headers: { Authorization: `token ${env.GH_TOKEN}` }
      });
      const data = await resp.json();
      return new Response(JSON.stringify({ count: data.length }), {
        headers: { 'Content-Type': 'application/json' }
      });
    }
    return new Response('Not found', { status: 404 });
  }
};
```

* **Requests per day:**
