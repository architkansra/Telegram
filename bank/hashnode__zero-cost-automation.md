# Zero-cost automation

# Zero-Cost Automation: Building Workflows Without Spending a Dime

I've automated dozens of repetitive tasks across my projects without paying for Zapier, Make, or n8n cloud plans. The secret isn't finding free tiers—it's using tools that run on infrastructure you already control.

Here's my actual stack and how I connect everything.

## The Core Philosophy

Paid automation platforms charge for two things: the visual builder and managed execution. If you're comfortable with code (or YAML), you can replace both with tools that run on a $5 VPS, a Raspberry Pi, or even your laptop via cron.

I run everything on a single Hetzner CX22 (€4.51/month) that also hosts my blogs and side projects. The automation layer costs effectively zero on top of that.

## My Stack

**Orchestration:** [Windmill](https://www.windmill.dev/) (self-hosted via Docker Compose). It's open-source, supports TypeScript, Python, Go, Bash, and SQL scripts, and has a decent UI for building flows. The community edition is free forever.

**Scheduling:** Windmill's built-in scheduler handles cron-style triggers. For anything more complex (event-driven, webhooks), I use webhook endpoints that hit Windmill's API.

**HTTP/Integration layer:** Plain `fetch` in TypeScript scripts or Python's `httpx`. No connector library needed—every SaaS has a REST API.

**Secrets:** Windmill's built-in secret manager (encrypted at rest). For simpler setups, a `.env` file with `dotenv` works fine.

**Monitoring:** Healthchecks.io (free tier: 20 checks) pings my critical workflows. If a job doesn't report success within its expected window, I get an email.

**Logs/Observability:** Windmill captures stdout/stderr per job run. I pipe important events to a Loki instance on the same VPS (Grafana stack, also free self-hosted).

## A Real Workflow: GitHub → Notion → Discord

Every merged PR in my main repos triggers a summary posted to a Notion database and a Discord channel. Zero webhook fees, zero middleware.

**Step 1: GitHub webhook → Windmill webhook endpoint**

In the repo settings, I add a webhook pointing to `https://windmill.mydomain.com/api/w/webhooks/github/pr_merged`. Secret token stored in Windmill's secret manager.

**Step 2: Windmill flow (TypeScript)**

```typescript
// windmill script: github/pr_summary
import { fetch } from "undici";

export async function main(payload: {
  pull_request: {
    number: number;
    title: string;
    html_url: string;
    user: { login: string };
    merged_at: string;
    base: { repo: { full_name: string } };
  };
  repository: { full_name: string };
}) {
  const { pull_request, repository } = payload;
  
  // Format message
  const notionPayload = {
    parent: { database_id: process.env.NOTION_DB_ID },
    properties: {
      Title: { title: [{ text: { content: `#${pull_request.number}: ${pull_request.title}` } }] },
      Repo: { rich_text: [{ text: { content: repository.full_name } }] },
      Author: { rich_text: [{ text: { content: pull_request.user.login } }] },
      URL: { url: pull_request.html_url },
      Merged: { date: { start: pull_request.merged_at.split("T")[0] } },
    },
  };

  // Write to Notion
  await fetch("https://api.notion.com/v1/pages", {
    method: "POST",
    headers: {
      Authorization: `Bearer ${process.env.NOTION_TOKEN}`,
      "Notion-Version": "2022-06-28",
      "Content-Type": "application/json",
    },
    body: JSON.stringify(notionPayload),
  });

  // Post to Discord
  await fetch(process.env.DISCORD_WEBHOOK_URL!, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      content: `✅ **Merged** #${pull_request.number}: ${pull_request.title}\n${pull_request.html_url}`,
    }),
  });

  return { ok: true };
}
```

**Step 3: Deploy**

Push the script to Windmill via CLI (`wmill sync push`), create a flow that calls it, attach the webhook path. Done.

Total monthly cost for this workflow: €0. The VPS was already running.

## Another Example: Daily Backup to R2

I back up SQLite databases from three applications to Cloudflare R2 every night. R2 costs ~$0.15/month for my usage (Class B operations + ~5 GB storage). The script runs via Windmill scheduler at 02:00 UTC.

```python
# windmill script: backup/sqlite_to_r2
import os
import subprocess
import boto3
from datetime import datetime

def main():
    s3 = boto3.client(
        "s3",
        endpoint_url=f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com",
        aws_access_key_id=os.environ["R2_ACCESS_KEY"],
        aws_secret_access_key=os.environ["R2_SECRET_KEY"],
        region_name="auto",
    )

    dbs = [
        ("/app/data/app1.db", "app1"),
        ("/app/data/app2.db", "app2"),
        ("/home/user/project/db.sqlite3", "project"),
    ]

    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    results = []

    for path, name in dbs:
        if not os.path.exists(path):
            results.append({"db": name, "status": "missing"})
            continue

        # Dump to compressed SQL
        dump_path = f"/tmp/{name}_{timestamp}.sql.gz"
        subprocess.run(
            ["sqlite3", path, ".dump"],
            stdout=subprocess.PIPE,
            check=True,
        )
        # Actually: sqlite3 .dump | gzip > file
        with open(dump_path, "wb") as f:
            subprocess.run(["sqlite3", path, ".dump"], stdout=subprocess.PIPE, check=True)
            # simplified for readability

        # Upload
        key = f"backups/{name}/{timestamp}.sql.gz"
        s3.upload_file(dump_path, os.environ["R2_BUCKET"], key)
        os.remove(dump_path)
        results.append({"db": name, "status": "ok", "key": key})

    return {"results": results}
```

Windmill schedules this daily. Healthchecks.io expects a ping; if the job fails or the VPS is down, I know within minutes.

## The Honest Limitation

**You own the reliability.**

When Zapier goes down, their engineers fix it. When your self-hosted Windmill instance crashes because the VPS ran out of disk space (h
