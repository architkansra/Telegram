# Zero-cost automation

# Building Automation That Costs Nothing But Time

I've spent the last three years replacing manual work with scripts, workflows, and scheduled jobs. The surprising part: almost all of it runs on free tiers. Here's what actually works, what breaks, and the real trade-offs nobody mentions in the "automate everything" posts.

## The Stack That Costs $0

**Compute:** GitHub Actions (2,000 minutes/month free on private repos), GitLab CI (400 minutes/month), or a always-free Oracle Cloud ARM instance (4 Ampere cores, 24 GB RAM). I run my heavier workloads on the Oracle box—PostgreSQL, Redis, a few Go services—and the light stuff on GitHub Actions.

**Storage:** Cloudflare R2 (10 GB free, no egress fees), Supabase (500 MB Postgres + 1 GB file storage), or SQLite on that Oracle instance. R2 + Workers handles my static asset pipeline: images get uploaded, transformed via Workers, served from the edge.

**Scheduling:** GitHub Actions `on: schedule` (cron syntax), or `systemd` timers on the VPS. The Actions approach means zero infrastructure to maintain, but you're limited to the runner environment. The VPS approach gives you full control but you own the uptime.

**Monitoring:** Uptime Kuma (self-hosted on the VPS) for HTTP checks, plus a simple `curl | grep` pattern in Actions that posts to a Discord webhook on failure. No PagerDuty, no Datadog bills.

**Secrets:** GitHub Encrypted Secrets (org or repo level), or `sops` + `age` encryption committed to the repo. I use `sops` for the VPS—decrypt at deploy time, nothing plaintext in git.

## A Real Pipeline: Newsletter → Notion → Static Site

Every Monday I pull the latest issue from my newsletter provider's API, transform the HTML to Markdown, push to Notion for editing, then publish to a Cloudflare Pages site. Zero monthly cost.

**Step 1: Fetch** (GitHub Action, runs 06:00 UTC Monday)
```yaml
- name: Fetch latest issue
  run: |
    curl -s -H "Authorization: Bearer ${{ secrets.NEWSLETTER_API_KEY }}" \
      "https://api.provider.com/v1/issues?status=published&limit=1" \
      | jq -r '.data[0] | {id, title, html_body, published_at}' \
      > issue.json
```

**Step 2: Transform** (Node script, 47 lines)
- Strips tracking pixels, rewrites relative image URLs to absolute
- Converts HTML → Markdown with `turndown` + custom rules for code blocks
- Extracts the hero image, downloads to R2 via `wrangler put`
- Outputs front-matter + body to `content/posts/{slug}.md`

**Step 3: Push to Notion** (same Action)
```javascript
const notion = new Client({ auth: process.env.NOTION_TOKEN })
await notion.pages.create({
  parent: { database_id: process.env.NOTION_DB_ID },
  properties: { Title: { title: [{ text: { content: title } }] } },
  children: markdownToBlocks(body)  // custom mapper
})
```

**Step 4: Publish** (separate Action, triggered by Notion webhook via Cloudflare Worker)
- Pulls page content from Notion
- Commits to `main` → Cloudflare Pages builds and deploys

Total runtime: ~3 minutes. GitHub Actions cost: ~0.5 minutes per run. Monthly: ~2 minutes. Free tier: 2,000 minutes. I'll never hit the limit.

## The Pattern I Reuse: "Pull → Transform → Push"

Every automation I build follows this shape. The transform step is where the complexity lives—everything else is plumbing.

| Stage | Tools | Failure Mode |
|-------|-------|--------------|
| Pull | `curl`, `gh api`, provider SDKs | Rate limits, schema changes |
| Transform | Node/Go/Python, `jq`, `pandoc`, `turndown` | Silent data corruption |
| Push | Git, REST APIs, `rclone`, `wrangler` | Auth expiry, quota exhaustion |

I wrap each stage in a retry-with-backoff (3 attempts, exponential, max 30s). The transform stage gets a JSON Schema validation step—if the output doesn't match, the run fails loud.

## What Breaks (And How I Fixed It)

**1. GitHub Actions runner changes.** A Node version upgrade broke `turndown`'s handling of nested lists. Fix: pin Node version in the workflow (`actions/setup-node@v4` with `node-version: '20'`), add a regression test that runs on every PR.

**2. Notion API rate limits.** 3 requests/second isn't much when you're pushing 50 blocks. Fix: batch blocks into `append` calls of 100, add `await sleep(350)` between batches. The whole push now takes 12 seconds instead of failing.

**3. R2 eventual consistency.** `wrangler put` returns success but the object isn't immediately readable via public URL. Fix: poll `HEAD` on the public URL with 500ms intervals, max 10 seconds, before proceeding.

**4. Secrets rotation.** Provider API keys expire annually. Fix: a quarterly scheduled Action that validates each secret against its provider's "whoami" endpoint, posts to Discord if any fail. Caught two expirations before they caused outages.

## The Honest Limitation

**You become the on-call engineer.** When the Oracle instance kernel panics (happened twice in 18 months), or Cloudflare Workers hits a 50ms CPU limit on image transform, or GitHub Actions has a platform incident—you're debugging it. No support ticket, no SLA. The "free" tier means you own the reliability.

I mitigate this by:
- Keeping every pipeline idempotent and re-runnable
- Storing raw API responses (dated folders in R2) so I can reprocess
- Documenting the "run manually" steps in each repo's `RUNBOOK.md`
- Accepting that some things will be down for hours occasionally

If your automation failing for 4 hours costs you money or reputation, pay for managed infrastructure. The free tier is for side projects, learning, and internal tools where downtime is annoying but not expensive.

## What I'd Build Next

A self-hosted n8n instance on that Oracle ARM box. It would replace the custom GitHub Actions workflows with a visual editor, webhook endpoints, and built-in retry logic. The trade-off: I'd own the updates, backups, and scaling. For now, the Actions + scripts approach keeps the cognitive load low—I can read the entire system in 15 minutes.

---

**Start small.** Pick one repetitive task. Write a script that runs
