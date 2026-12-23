# Automation side hustles

# Building Reliable Automation Side Hustles That Pay the Bills

I started automating repetitive tasks for small businesses three years ago, and the income has become a predictable part of my monthly cash flow. Below is the exact playbook I use, the tools that have survived multiple platform changes, and the one trade‑off I still wrestle with.

---

## 1. Pick a Niche Where Repetition Is Expensive

**Rule of thumb:** the client must spend at least $200 / month on manual labor that can be scripted.  
Typical niches that meet this threshold:

| Niche | Typical Manual Cost | Automation Target |
|-------|--------------------|-------------------|
| E‑commerce order sync (Shopify → ERP) | $300‑$500/mo | 90 % reduction |
| Lead enrichment (CSV → CRM) | $250‑$400/mo | 80 % reduction |
| Social‑media content scheduling | $150‑$300/mo | 70 % reduction |
| Invoice data extraction (PDF → accounting) | $200‑$350/mo | 85 % reduction |

I focus on **order‑sync** and **lead‑enrichment** because the data structures are stable and the APIs are well documented.

---

## 2. Choose a Stack That You Can Maintain Solo

| Layer | Tool | Why It Stays |
|-------|------|--------------|
| Orchestration | **n8n** (self‑hosted on a $5 /mo VPS) | Visual workflow, version‑controlled JSON, no per‑run fees |
| Scripting | **Python 3.11** + **requests**, **pandas**, **openpyxl** | Large ecosystem, easy to containerize |
| Browser Automation | **Playwright** (headless Chromium) | Faster than Selenium, reliable selectors |
| Secrets & Config | **dotenv** + **GitHub Actions** for CI/CD | No hard‑coded keys, automated tests on push |
| Monitoring | **Healthchecks.io** (free tier) + **Grafana Loki** on the same VPS | Alert on failed runs, log aggregation without extra cost |

All of the above run on a single $5 /mo DigitalOcean droplet (1 vCPU, 1 GB RAM). The entire stack costs **≈ $7 /mo** including domain and SSL.

---

## 3. Build a Reusable “Template Project”

1. **Repository layout**  

```
automation-template/
├─ .github/workflows/ci.yml
├─ docker-compose.yml
├─ Dockerfile
├─ n8n/
│  └─ workflows/          # exported JSON files
├─ scripts/
│  ├─ sync_orders.py
│  ├─ enrich_leads.py
│  └─ utils/
│     ├─ api_client.py
│     └─ logger.py
├─ .env.example
└─ README.md
```

2. **Dockerfile** (single‑stage, < 300 MB)  

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["n8n", "start"]
```

3. **CI pipeline** – runs `pytest` on every push, builds the image, pushes to GHCR, and deploys via `ssh` to the VPS.  
   *Result:* a new client onboarding takes **≈ 45 minutes** (clone repo, fill `.env`, run `docker compose up -d`).

---

## 4. Pricing Model That Scales

| Tier | Monthly Fee | What’s Included |
|------|------------|-----------------|
| Starter | $250 | One workflow, up to 10 k runs/mo, email support |
| Growth | $500 | Up to 3 workflows, 50 k runs/mo, Slack channel, quarterly review |
| Custom | $1 000+ | Unlimited workflows, dedicated VPS, SLA 99.9 % |

I charge **per workflow**, not per hour. This aligns incentives: the client pays for outcome, I keep the maintenance burden low.

---

## 5. Real Numbers From My Current Portfolio

| Client | Workflows | Monthly Runs | Revenue | Time Spent (hrs/mo) |
|--------|-----------|--------------|---------|----------------------|
| Apparel brand | 2 (order sync, inventory alert) | 12 k | $500 | 2 |
| B2B SaaS | 1 (lead enrichment) | 8 k | $250 | 1 |
| Marketing agency | 3 (social scheduler, report pull, invoice parse) | 25 k | $1 000 | 3 |
| **Total** | **6** | **45 k** | **$1 750** | **6** |

After the initial build (≈ 20 h per workflow), ongoing work is **≈ 1 h per workflow per month** for monitoring, minor API changes, and client communication.

---

## 6. The Honest Trade‑Off

**Platform risk.**  
All of my clients rely on third‑party APIs (Shopify, HubSpot, Google Sheets, etc.). When an API deprecates a field or changes rate limits, the workflow breaks. I mitigate this by:

* Pinning API versions in `requirements.txt` and `n8n` nodes.  
* Writing **contract tests** that run nightly against a sandbox account.  
* Keeping a **fallback script** that can pull the same data via CSV export if the API goes dark for > 24 h.

Even with those safeguards, a major API overhaul (e.g., Shopify’s 2023 Admin API rewrite) can consume **2‑3 days** of unpaid re‑engineering. That is the single biggest variable in an otherwise predictable income stream.

---

## 7. Checklist Before You Pitch a New Client

- [ ] Verify the manual process costs ≥ $200/mo.  
- [ ] Confirm API access (OAuth scopes, rate limits).  
- [ ] Draft a one‑page workflow diagram (
