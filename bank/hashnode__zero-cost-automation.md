# Zero-cost automation

# How I Built a Fully Automated Workflow Stack for $0 (and Where It Broke)

I spent two years paying $40–$80/month for automation tools I barely used. Zapier, Make, a couple of SaaS connectors, a cron job service. Then I audited what I was actually doing and realized 90% of my workflows were simple: move data from A to B, send a message when X happens, sync a spreadsheet. None of that needed a paid plan.

So I rebuilt everything on free tiers and self-hosted tools. Total monthly cost: $0. Here's the exact stack, how I wired it together, and the one place it still bites me.

## The $0 stack I actually run

| Job | Tool | Cost |
|---|---|---|
| Webhook glue + scheduled jobs | n8n (self-hosted on a free Oracle Cloud VM) | $0 |
| Form capture | Tally (free tier) | $0 |
| Email sending | Resend free tier (3,000 emails/month) | $0 |
| Data store | Google Sheets + Airtable free tier | $0 |
| Uptime / cron pings | UptimeRobot free tier | $0 |
| Code snippets / custom logic | GitHub Actions free tier (2,000 min/month) | $0 |

The Oracle Cloud Always Free tier is the linchpin. It gives you an ARM-based VM with 24GB RAM — genuinely generous — and n8n runs comfortably on 1GB. I set it up once with Docker:

```bash
docker run -d --name n8n \
  -p 5678:5678 \
  -v n8n_data:/home/node/.n8n \
  -e N8N_BASIC_AUTH_ACTIVE=true \
  -e N8N_BASIC_AUTH_USER=admin \
  -e N8N_BASIC_AUTH_PASSWORD=change-me \
  n8nio/n8n
```

Then I put Caddy in front of it for HTTPS with a free domain from DuckDNS. Total setup time: about 90 minutes, most of it fighting firewall rules.

## Workflow 1: Lead capture → CRM → welcome email

Tally form submission → webhook → n8n → appends a row to Google Sheets → sends a templated welcome email via Resend.

The Tally webhook fires instantly. In n8n I use an HTTP Request node to call Resend's API:

```json
{
  "from": "me@mydomain.com",
  "to": "{{ $json.email }}",
  "subject": "Welcome — here's what happens next",
  "html": "<p>Hi {{ $json.name }},</p><p>Thanks for reaching out. I'll reply within 48 hours.</p>"
}
```

Latency from form submit to email delivered: about 3–5 seconds. On Zapier's free tier I was limited to 100 tasks/month and single-step Zaps. Now I run roughly 400 executions/month at zero cost.

## Workflow 2: Scheduled digest from three sources

Every morning at 07:00 UTC, an n8n cron trigger pulls new items from an RSS feed, a Notion database (via the free API), and a GitHub repo's commit log. It deduplicates by URL, formats a markdown digest, and posts it to a Discord channel via webhook.

The dedup logic is a small Code node (JavaScript):

```js
const seen = new Set();
return items.filter(item => {
  if (seen.has(item.json.url)) return false;
  seen.add(item.json.url);
  return true;
});
```

This replaced a $15/month "RSS to Slack" SaaS I used to pay for. The Discord webhook is free and instant.

## Workflow 3: Repo → deploy notification

GitHub Actions (free tier) runs on every push to `main`, builds the site, and on success hits an n8n webhook. n8n then posts a formatted message to Discord with the commit SHA, author, and deploy URL. On failure it posts to a separate `#alerts` channel.

GitHub Actions minutes used per month: roughly 120 of the 2,000 free allowance. Plenty of headroom.

## The honest limitation

Self-hosting n8n means you are the SRE. When the Oracle VM reboots after maintenance, n8n goes down until Docker restarts it — and it doesn't always restart cleanly. I've lost two or three executions to a stuck container that I didn't notice for hours because my uptime monitor was pinging the wrong endpoint.

The fix is boring but necessary: enable Docker's `--restart unless-stopped`, point UptimeRobot at the actual n8n health endpoint (`/healthz`), and keep a backup of your `n8n_data` volume on a separate machine. I do a weekly tarball copy to a free Backblaze B2 bucket (10GB free). That's the one piece I'd actually pay for if B2 ever charged me — losing workflow history would hurt.

## What I'd tell someone starting today

Don't begin with self-hosting. Start with Make's free tier (1,000 operations/month) or n8n Cloud's trial. Build the workflow. Prove it saves you time. Only migrate to self-hosted when you're hitting free-tier limits *and* the workflow is critical enough to justify 90 minutes of setup and occasional maintenance.

Zero-cost automation is real, but "free" is a tax paid in attention instead of money. Whether that trade is worth it depends entirely on how much you enjoy debugging Docker at midnight. I enjoy it. Your mileage may vary.
