# Automation side hustles

# The Automation Side Hustles That Actually Paid Me (And One That Didn't)

When people ask how I started making money outside my day job, they usually expect a story about a product launch or a viral post. The truth is less dramatic. I started charging for automation work I was already doing for myself — small scripts, data moves, and workflow fixes that saved other people hours every week.

Over about eighteen months I built four small automation income streams. Three of them still pay. One cost me more than it earned. Here's the breakdown, with numbers.

## 1. Zapier/Make workflow builds for small businesses

**Income:** roughly $800–$1,500 per project, 2–4 projects per month at peak

Small businesses are drowning in copy-paste work. A Shopify store owner emails order confirmations manually. A consultant re-enters the same lead data in three tools. The fix is usually a Zapier or Make.com scenario, and the client doesn't want to learn the tool — they want it done.

I charged a flat build fee plus a monthly "maintenance and monitoring" retainer of $50–$100. The retainer was the real money. Zaps break when APIs change, and nobody wants to debug a silent failure themselves. I'd set up error logging to a Slack channel, check it weekly, and fix breakages before the client noticed.

Specific numbers: my average build took 4–8 hours. At $800 that's $100–$200/hour. But I only billed the build once. The retainer is what made it recurring.

## 2. n8n self-hosted automations for tech-savvy clients

**Income:** $1,200–$3,000 per deployment, plus $150/month hosting management

Once I was comfortable with Zapier, I moved some clients to n8n, which is self-hosted and has no per-task pricing. For agencies running thousands of automations per month, Zapier bills become brutal. n8n on a $20/month DigitalOcean droplet handles the same volume.

The pitch was simple: "Your Zapier bill is $400/month. I'll move you to n8n for $2,000 once, and your new cost is $20/month. You break even in five months." That math sold itself.

The work itself: exporting Zap logic, rebuilding in n8n, testing edge cases, documenting, handing over access. Harder than Zapier. More profitable.

## 3. Google Sheets / Apps Script reporting dashboards

**Income:** $300–$600 per dashboard, high volume

This was the bread-and-butter entry point. A marketing agency wants a weekly report pulling from GA4, Meta Ads, and their CRM. Instead of a $500/month reporting tool, I'd build a Google Sheet with Apps Script that auto-refreshes nightly and emails a PDF summary every Monday.

Tools: Google Apps Script, Supermetrics (when the client already had it), or direct API calls via UrlFetchApp. I templated the common ones — Meta Ads → Sheet, GA4 → Sheet, Shopify → Sheet — so most builds dropped to 2–3 hours.

The limitation: clients outgrow these. Once they hit real scale, they move to Looker or a proper BI tool. So this stream churned more than the others. I treated it as lead generation for the bigger n8n/Zapier work.

## 4. The one that didn't work: "automation agency" outreach

I spent about $1,800 on cold outreach — scraped leads, a cold email tool, domain warmup, a landing page. Response rate was under 2%. I closed one $900 project from it. Net loss: roughly $900 plus forty hours.

The honest trade-off: cold outreach works for automation services, but it rewards people who already have case studies and testimonials. I was starting from zero proof. What actually worked was posting detailed build writeups on LinkedIn and in niche Slack communities, which brought inbound leads at zero ad spend. Inbound converted at around 30%. Outbound at under 2%. The lesson I took: build in public first, sell second.

## The honest limitations

**Automation breaks.** APIs change, OAuth tokens expire, rate limits shift. If you sell "set it and forget it," you'll get angry clients. I now always include a maintenance line in every quote and tell clients upfront that automations need babysitting.

**You're selling trust, not code.** The code is cheap. The client is paying for someone who answers the phone when the integration silently fails on a Friday. That's the real product.

**Scope creep is brutal.** "Can you just also add…" will eat your margin. I now write a one-page scope doc with explicit out-of-scope items before starting any build. It feels rigid but it's saved me dozens of unpaid hours.

## If you're starting today

1. Automate one painful task in your own life using Zapier or n8n.
2. Write up exactly what you did, including the time saved, in a public post.
3. Offer to build the same thing for one business in your network for free, in exchange for a testimonial and permission to share the case.
4. Charge the next one.

The first paid build is the hardest. After that it's a funnel problem, not a skills problem.

---

*If you've built automation side income, I'd genuinely like to know what tool or niche worked for you — drop it in the comments.*
