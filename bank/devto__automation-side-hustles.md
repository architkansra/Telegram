# Automation side hustles

# Building Automation Side Hustles That Actually Pay the Bills

I've built three automation side projects that now generate $2,400/month combined. The fourth one lost money. Here's what separated them.

## The Ones That Worked

**Project 1: Shopify Order Sync for a Local Print Shop**
- **Problem**: Owner manually copied 40-60 orders/day from Shopify into their production software
- **Solution**: Python script using Shopify Admin API + their ERP's REST endpoint
- **Time to build**: 3 weekends (≈28 hours)
- **Charge**: $300/month + $150 setup
- **Maintenance**: 2 hours/month (API version bumps, occasional webhook failures)
- **Stack**: Python, Requests, SQLite for idempotency keys, deployed on a $5 DigitalOcean droplet

**Project 2: Real Estate Lead Enrichment**
- **Problem**: Agent spent 90 minutes daily Googling leads, checking county records, finding phone numbers
- **Solution**: Zapier → Hunter.io → county API → Google Sheets → auto-dialer CSV
- **Time to build**: 2 evenings (≈6 hours)
- **Charge**: $150/month per agent, 4 agents
- **Maintenance**: Near zero. Zapier handles auth refreshes.
- **Trade-off**: Zapier costs $49/month on their Team plan. Eats 8% of revenue.

**Project 3: Invoice PDF → QuickBooks for a Landscaping Company**
- **Problem**: 12 crews text photos of paper invoices. Office manager typed them in.
- **Solution**: Twilio MMS → OCR.space API → regex parsing → QuickBooks Online API
- **Time to build**: 5 weekends (≈40 hours)
- **Charge**: $400/month
- **Maintenance**: 3-4 hours/month. OCR accuracy on crumpled receipts is 87%. Manual review queue handles the rest.

## The One That Failed

**Automated Cold Email Outreach for Agencies**
- **Built**: Full stack — domain rotation, warmup schedules, reply detection, unsubscribe handling
- **Time**: 6 weeks nights/weekends (≈80 hours)
- **Revenue**: $0. Couldn't get a single paying beta user.
- **Why**: Agencies already use Instantly, Smartlead, or Apollo. My "custom" solution had worse deliverability and no support team. I built a worse version of existing tools.

**Lesson**: Don't automate a workflow if a mature SaaS already owns it. Build where the SaaS doesn't fit — weird ERPs, legacy systems, industry-specific compliance, or "too small for enterprise, too complex for Zapier."

## How I Find These Now

1. **Talk to 5-10 people in one industry** (not "entrepreneurs" — actual operators). Ask: "What's the most annoying spreadsheet you update weekly?"
2. **Calculate the labor cost**. If a $22/hr employee spends 10 hrs/week on it, that's $950/month in labor. You can charge $300-500.
3. **Verify API access exists**. No API = no deal. Screen scraping breaks monthly.
4. **Quote a fixed setup + monthly**. Never hourly. Clients hate open-ended bills.
5. **Build the MVP in 2 weekends max**. If it takes longer, the scope is wrong.

## Pricing Formula I Use

```
Monthly price = (Hours saved per month × Employee hourly rate × 0.3) + Infrastructure buffer
```

Example: 40 hrs saved × $25/hr × 0.3 = $300. Infrastructure (droplet, API costs, monitoring) = $30. Quote $300-350/month.

## The Honest Limitation

**You become on-call for someone else's business process.**

When the print shop's ERP pushes a breaking update at 2 AM, orders stop flowing. The owner texts you. You fix it. That's the job. I budget 15% of revenue for "emergency maintenance" and still sometimes work Saturday mornings.

If you want passive income, buy index funds. This is a trade: technical leverage for operational dependency.

## Tools I Actually Use

| Layer | Tool | Monthly Cost |
|-------|------|--------------|
| Hosting | DigitalOcean App Platform / Droplets | $5-12 |
| Monitoring | Uptime Kuma (self-hosted) + Discord webhook | $0 |
| Secrets | Doppler (free tier) | $0 |
| Scheduling | Cron on the droplet / GitHub Actions | $0 |
| Logging | Logtail (free tier) or Papertrail | $0-7 |
| Error tracking | Sentry (free tier) | $0 |

Total infrastructure: ~$15/month per project.

## One Concrete Starting Point This Week

Pick one industry you know (your cousin's HVAC business, your friend's insurance agency, your old warehouse job). Message three people there:

> "Hey, curious — what's the most tedious data-entry thing your team does every week? The kind where someone's copying numbers between two screens?"

Listen. Don't pitch. Just map the workflow. If you hear the same answer twice, you have a product.

---

*Built 4 automation side projects. 3 pay rent. 1 taught me to respect existing SaaS. Currently maintaining 2, handed 1 off to a junior dev for 30% revenue share.*
