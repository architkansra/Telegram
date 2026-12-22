# Automation side hustles

# Building Automation Side Hustles That Actually Pay: What Worked After 18 Months of Trial and Error

I started building automation tools for small businesses in late 2021. My first client paid $300 for a script that moved leads from Facebook Lead Ads into their CRM. Three years later, that same client pays $2,400/month for a suite of automations that handles their entire intake pipeline.

The path wasn't linear. Here's what I learned about turning automation skills into recurring revenue.

## The Market Reality

Most "automation side hustle" content sells courses on building Zapier templates for $47. That market is saturated. The real money is in **vertical-specific automation** — solving one painful workflow for one type of business, then reselling that solution to 20 similar businesses.

My first vertical: local HVAC companies. They all struggle with the same thing — missed calls after hours, manual follow-up on estimates, technicians forgetting to collect reviews. I built a Twilio + Airtable + Make (formerly Integromat) system that:
- Routes after-hours calls to an SMS intake form
- Auto-sends estimate follow-ups at 24h, 72h, 7 days
- Triggers review requests after job completion
- Logs everything in a dashboard the owner actually checks

Setup time: ~40 hours. Monthly maintenance: ~2 hours. Price point: $497/month per location. I have 14 HVAC clients on this system.

## Finding Your First Vertical

Don't guess. Use this research process:

**1. Pick 3-5 local service industries** (roofing, med spas, pest control, etc.)

**2. Search "[industry] software reviews" + "frustrated" or "hate" on Reddit and Facebook Groups.** Look for complaints about:
- "I'm losing leads because..."
- "My team keeps forgetting to..."
- "I pay for [software] but still have to manually..."

**3. Call 10 business owners.** Not email — call. Ask: "What's the one administrative task that eats your Saturday mornings?" Take notes in their language.

**4. Build a prototype for ONE problem.** Not a platform. One workflow. Charge $297-497/month.

## The Tech Stack That Scales

After trying everything, I standardized on:

| Layer | Tool | Why |
|-------|------|-----|
| Orchestration | Make (Integromat) | Visual debugging, error handling, 1000+ modules |
| Database | Airtable | Clients can view/edit without coding, great API |
| Communication | Twilio + SendGrid | Reliable delivery, webhook support |
| Scheduling | Calendly API | Handles timezone hell |
| Monitoring | Better Uptime | Alerts when scenarios fail |

**Critical rule:** Never build on a platform you can't export from. Every scenario exports to JSON. Every Airtable base has a sync script to PostgreSQL. If Make disappears tomorrow, I can rebuild in n8n or Temporal in a weekend.

## Pricing Model That Prevents Churn

**Monthly retainer + setup fee.** Always.

- Setup: $1,500-3,000 (covers discovery, build, testing, documentation)
- Monthly: $297-997 depending on complexity
- Includes: monitoring, 2 hours/month changes, quarterly review call

No hourly. No "unlimited changes." Scope creep kills margins. The quarterly review is where upsells happen — "Hey, we could also automate your technician dispatch..."

## One Honest Limitation

**You become the bottleneck.** 

At 15 clients, I spent 60% of my time on maintenance, 30% on sales, 10% building new stuff. Hiring a junior automation engineer helped, but onboarding took 3 months because every client's Airtable schema is slightly different. Standardization helps (I now use a base template), but each vertical has quirks.

The trade-off: high recurring revenue, low scalability past ~$15k/month without productizing. I'm currently turning the HVAC system into a white-label SaaS to solve this. Time will tell if that works.

## Getting Your First Client This Month

1. **Pick a vertical** using the research method above
2. **Build a working demo** in Make + Airtable (free tiers cover this)
3. **Record a 3-minute Loom** showing the workflow end-to-end
4. **Send 20 personalized videos** to decision-makers: "Built this for [competitor type] businesses. Thought of you because [specific pain point you found in research]. Worth a 10-min call?"
5. **Close on the call** with setup + first month paid upfront

My response rate on step 4: ~35%. Close rate on calls: ~40%. 

## The Metrics That Matter

Track these weekly:
- **Active scenarios per client** (should grow over time)
- **Error rate** (target <2% of runs)
- **Time-to-first-value** (days from signup to first automated result)
- **Expansion revenue** (upsells / total MRR)

If expansion revenue <20%, you're not asking enough during quarterly reviews.

---

Automation side hustles aren't passive. They're high-leverage service businesses. The leverage comes from reselling the same core logic across similar clients. The work comes from earning trust, maintaining reliability, and constantly finding the next painful workflow to solve.

Start with one vertical. One workflow. One client. Scale from there.
