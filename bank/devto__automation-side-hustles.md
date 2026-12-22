# Automation side hustles

# Building Automation Side Hustles That Actually Pay the Bills

I've been building automation tools for clients since 2019. My first paid gig was a Python script that scraped competitor pricing for a local HVAC company — $800 for two weekends of work. Since then I've done everything from Shopify order syncing to LinkedIn lead generation bots. Here's what actually works.

## The Three Tiers of Automation Work

**Tier 1: Custom Scripts ($200–$1,500 per project)**
One-off solutions for specific business problems. A real estate agent needed MLS listings pushed to their CRM automatically. Built with Python + Selenium + their CRM's REST API. Took 18 hours including testing. They've referred three other agents.

**Tier 2: Recurring Maintenance ($150–$500/month)**
The same scripts need updates when APIs change or sites redesign. I charge a monthly retainer that includes monitoring, fixes, and small feature requests. Five clients on retainer covers my rent.

**Tier 3: Micro-SaaS ($0–$10K+/month)**
Turn a script into a product. My biggest success: a tool that converts Notion databases to Webflow CMS collections. $29/month, 47 paying users, ~$1,300 MRR after 14 months. Still requires 3–4 hours/week for support and Stripe/tax compliance.

## Where to Find Clients (Without Upwork)

**Cold email with a working prototype.** I identify businesses using BuiltWith or Wappalyzer, build a 30-minute proof-of-concept, then email: "I noticed you're manually copying data from [source] to [destination]. I built this — want a demo?" Response rate: ~12%. Close rate: ~40% of responses.

**Local meetups and coworking spaces.** Not tech meetups — industry ones. Property managers, insurance brokers, logistics coordinators. They have budget and zero technical awareness of what's possible.

**Referral flywheel.** Every contract includes: "If you know someone with similar problems, I'll give you 10% of the first project." Two of my five retainer clients came this way.

## Tools That Save Weeks

| Task | Tool | Why |
|------|------|-----|
| Browser automation | Playwright | More reliable than Selenium, handles SPAs |
| API integration | n8n (self-hosted) | Visual workflows, easy to hand off to non-technical clients |
| Scheduling/monitoring | Cronicle | Free, web UI, handles retries/logging |
| Payments | Stripe Billing + Paddle | Handles EU VAT, subscriptions, one-offs |
| Error tracking | Sentry (free tier) | Catches failures before clients email you |

## The Honest Trade-off

**You become on-call for other people's broken processes.** When a client's supplier changes their CSV format at 2 AM, your phone buzzes. I mitigate this with:
- Contractual SLA: "Fixes within 4 business hours, weekdays only"
- Automated alerts to *me* before they notice (Sentry + Cronicle webhooks)
- Documentation that lets them restart failed runs themselves

But ultimately, if their business stops, you hear about it first. That's the job.

## Pricing Formula I Use

```
Base rate: $75/hr (adjust for your location/experience)
Project minimum: 4 hours = $300
Retainer: 20% discount for 10+ hrs/month commitment
Micro-SaaS: Don't quit contracting until MRR > 2x your expenses for 3 consecutive months
```

## One Thing I'd Tell My Past Self

Stop building "platforms." Build the ugliest thing that solves the specific problem *today*. The Notion→Webflow tool started as a 200-line management command. I wrapped a CLI around it, then a web UI, then billing. Each layer only when a paying customer asked for it.

---

**Currently maintaining:** 5 retainer clients, 1 micro-SaaS, 2–3 custom projects/month.  
**Stack:** Python, Playwright, n8n, PostgreSQL, Fly.io, Stripe.  
**Time investment:** ~25 hours/week including admin.  
**Income range:** $4,000–$9,000/month depending on project flow.

The work isn't passive. But it's mine, it compounds, and I've never had a client ask for a resume.
