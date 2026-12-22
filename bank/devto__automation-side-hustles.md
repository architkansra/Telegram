# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

I didn't set out to build a portfolio of automated income streams. I just got tired of doing the same repetitive tasks for clients who kept asking for the same things.

## The First One: PDF Invoice Extraction for Accounting Firms

A local CPA firm paid me $2,800 to build a script that pulls line items from 200+ PDF invoices a month and drops them into their QuickBooks import template. The stack: Python, `pdfplumber` for extraction, `pandas` for cleaning, and a simple GUI built with `tkinter` so their paralegal could run it without touching a terminal.

**What it actually does:** Drag a folder of PDFs onto the executable. It spits out a CSV formatted exactly how their import tool expects. Edge cases: handwritten notes on scanned pages (flags for manual review), multi-page invoices (concatenates), vendor name variations (fuzzy matches against a master list I maintain in a Google Sheet).

**Revenue:** $350/month retainer for maintenance and the occasional vendor list update. Took me three weekends to build the first version. The retainer covers my time when QuickBooks changes their import format — happens about twice a year.

## The Second: Etsy Listing Generator for Print-on-Demand Sellers

A friend sells motivational quote posters. She was spending 15 hours a week manually creating listings: resizing images, writing SEO titles, picking tags, setting prices across 12 product variants per design.

I built her a Node.js CLI tool that takes a folder of designs and a JSON config file, then uses the Printful API to create draft products, the Etsy API to push listings, and `sharp` to generate all required image sizes (5 ratios, 3 DPIs each).

**Config example:**
```json
{
  "designs": "./input",
  "titleTemplate": "{designName} | Motivational Wall Art | {style} Decor",
  "tags": ["motivation", "wall art", "home decor", "office decor", "gift"],
  "pricing": { "baseMarkup": 2.4, "saleDiscount": 0.15 },
  "variants": ["canvas", "framed", "poster", "metal", "acrylic"]
}
```

**Revenue:** She pays me 8% of gross sales from automated listings. Averages $420/month. The tool runs on a $5 DigitalOcean droplet via cron every Tuesday at 3 AM.

**The catch:** Etsy's API rate limits are brutal. I spend ~2 hours a month adjusting backoff logic when they tighten limits. That's the maintenance tax nobody mentions in "passive income" posts.

## The Third: Lead Enrichment for a B2B Cold Email Agency

An agency owner I met at a coworking space needed to enrich 5,000 leads/month with company size, tech stack, and verified emails. They were paying Apollo $0.10/lead and hitting rate limits.

I wrote a Go service that chains together: Hunter.io for email verification, BuiltWith for tech stack, and a custom scraper for LinkedIn company pages (with proper delays and rotating proxies). Results get cached in Redis for 30 days to avoid re-enriching.

**Stack:** Go, Redis, PostgreSQL, Colly for scraping, Docker Compose on a Hetzner VPS ($12/month).

**Revenue:** $1,200/month flat fee. They send me a CSV via SFTP, I return an enriched CSV 4 hours later. SLA: 99% email verification rate or they don't pay that month. Hasn't happened yet.

**The trade-off I don't talk about enough:** This one requires the most ongoing attention. LinkedIn changes their DOM structure quarterly. Hunter.io rotates API keys. I budget 6 hours/month for maintenance and still get 2 AM texts when the scraper breaks. The money is good but it's not "set and forget."

## What I'd Do Differently

If I started over, I'd build all three as proper SaaS products with Stripe billing, user dashboards, and self-serve onboarding. The custom-service model caps my earnings at my available hours. The agency client alone could be a $5K/month product if I productized it.

But productizing means support tickets, feature requests, churn, marketing — a different job entirely. Right now I spend 15 hours/month maintaining three systems that pay $2,000/month combined. That math works for me.

## The Tools That Actually Matter

- **pdfplumber** > PyPDF2 for invoice extraction (handles tables)
- **sharp** > ImageMagick for Node image processing (faster, fewer memory leaks)
- **Colly** > Puppeteer for scraping (10x faster, no browser overhead)
- **Redis** for caching external API calls (saves money, avoids rate limits)
- **Docker Compose** for deployment (reproducible, easy to move between VPS providers)
- **cron** + **systemd** for scheduling (simpler than Airflow for this scale)

## One Honest Limitation

Every automation side hustle I have exists because a human trusts me to fix it when it breaks. The "passive" part is a lie — it's just concentrated maintenance in unpredictable bursts. If you want truly passive income, buy index funds. If you want to build systems that pay well for your specific skill set, automate other people's repetitive work and charge for the reliability.

The mortgage gets paid either way.
