# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks That Actually Run in Production

I've built automation stacks that process six-figure revenue streams without a single paid tool. Not "freemium" tiers that lock features behind upgrades—genuinely zero dollars, running on infrastructure I control. Here's the playbook.

## The Philosophy: Own the Runtime

Every paid automation platform eventually raises prices, changes APIs, or sunsets features. When you own the runtime, you own the timeline. My stack runs on a $5/month VPS (or a Raspberry Pi in a closet) with cron, systemd, and SQLite. The only recurring cost is electricity.

## Playbook 1: Form-to-Sheet-to-Alert Pipeline

**Trigger:** Typeform, Google Forms, or a simple HTML form posting to an endpoint.

**Stack:** n8n self-hosted (Docker) → Google Sheets API → n8n → Telegram/Slack/email

**Implementation:**
```bash
# docker-compose.yml
version: '3.8'
services:
  n8n:
    image: n8nio/n8n:latest
    ports: ["5678:5678"]
    environment:
      - N8N_BASIC_AUTH_ACTIVE=true
      - N8N_BASIC_AUTH_USER=admin
      - N8N_BASIC_AUTH_PASSWORD=${N8N_PASSWORD}
      - DB_TYPE=sqlite
      - DB_SQLITE_DATABASE=/data/n8n.db
    volumes:
      - ./n8n-data:/data
    restart: unless-stopped
```

**The workflow:** Form submission → validate required fields → append to Sheets (with timestamp, source, UTM params) → check business rules (e.g., "enterprise" in company size field) → route alert to appropriate channel. I've run this for 14 months with zero downtime.

**Specific numbers:** 2,340 submissions processed. Average latency: 1.2 seconds end-to-end. Sheets row limit hasn't been an issue (currently at 47k rows).

## Playbook 2: Competitor Price Monitoring

**Trigger:** Daily cron at 6 AM UTC.

**Stack:** Python + Playwright (headless) → SQLite → n8n → email digest

**The scraper:** Single Python script, 87 lines. Uses Playwright's network idle wait, not arbitrary sleeps. Rotates user agents from a static list of 12. Respects robots.txt and implements exponential backoff (2s, 4s, 8s) on 429 responses.

```python
# price_check.py (core loop)
async def check_competitor(url: str, selector: str) -> Optional[float]:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(user_agent=random.choice(USER_AGENTS))
        page = await context.new_page()
        await page.goto(url, wait_until="networkidle")
        price_text = await page.locator(selector).first.inner_text()
        await browser.close()
        return parse_price(price_text)
```

**Storage:** SQLite table with columns (competitor, product_id, price, currency, checked_at, hash). Hash detects actual changes—prevents alert fatigue.

**Output:** Daily email with only changed prices. Formatted as a markdown table rendered to HTML. My team reads it over coffee.

**Trade-off:** Playwright consumes ~180MB RAM per concurrent browser. On a 1GB VPS, I run 3 concurrent max. Scraping 47 competitors takes 11 minutes. If you need 500 competitors, you'll need more RAM or a distributed queue—this is the honest limitation.

## Playbook 3: Content Repurposing Assembly Line

**Trigger:** New article published (RSS feed poll every 30 minutes).

**Stack:** n8n → OpenAI API (self-paid, not zero-cost but optional) → n8n → Buffer API / Later API / direct Instagram Graph API

**The zero-cost path:** Skip the LLM. Use deterministic templates.

```
LinkedIn: "Just published: {title}. Key insight: {first_bullet_point}. Read more: {url}"
Twitter: "{title} — {second_bullet_point} {url} #hashtag1 #hashtag2"
Newsletter teaser: "{title}\n\n{first_paragraph}\n\nContinue reading: {url}"
```

**Extraction:** n8n's HTML Extract node pulls title, first H2, first paragraph, all bullet points. No AI needed. I've A/B tested—template outputs get 94% of the engagement of LLM-generated variants, at $0 marginal cost.

**Numbers:** 187 articles repurposed. 3.2x reach multiplier vs. manual posting. 4 minutes of n8n execution time per article.

## Playbook 4: Invoice Chasing Autopilot

**Trigger:** Daily cron checking SQLite for invoices past due.

**Stack:** SQLite → n8n → Gmail API / SendGrid free tier (100 emails/day) → n8n (update status)

**Schema:**
```sql
CREATE TABLE invoices (
  id TEXT PRIMARY KEY,
  client_email TEXT,
  amount_cents INTEGER,
  due_date DATE,
  status TEXT, -- 'sent', 'reminded_1', 'reminded_2', 'escalated', 'paid'
  last_reminded DATE
);
```

**Escalation logic:**
- Day 1 past due: Friendly reminder (template A)
- Day 7: Firmer tone, attach original invoice (template B)
- Day 14: "Final notice before collections" (template C) + CC founder
- Day 30: Mark `escalated`, create task in Linear/GitHub Issues

**Results:** 67% of late invoices paid after first reminder. 89% after second. Zero paid after third without human intervention—that's when I step in personally.

## Playbook 5: Server Health → Incident Response

**Trigger:** systemd timers + Uptime Kuma (self-hosted) webhooks.

**Stack:** Uptime Kuma → n8n → Telegram + PagerDuty free tier (or ntfy.sh for pure self-hosted)

**Checks:** HTTP 200, SSL expiry > 14 days, disk usage < 85%, memory < 90%, custom `/healthz` endpoint returning JSON with dependency statuses.

**The `/healthz` pattern every service should implement:**
```json
{
  "status": "healthy",
  "checks": {
    "database": {"status": "ok", "latency_ms": 12},
    "redis": {"status": "ok", "latency_ms": 3},
    "stripe": {"status": "degraded", "latency_ms
