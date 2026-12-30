# AI tools for passive income

# How I Built Three Passive Income Streams Using AI Tools (And What Actually Worked)

I've spent the last two years testing AI tools to build income streams that don't require my daily attention. Most failed. Three stuck. Here's the honest breakdown of what I use, what it costs, and where the friction lives.

## The Three Streams

### 1. Niche Content Sites (Ad Revenue + Affiliate)

**Tools:** KoalaWriter for drafting, Surfer SEO for optimization, WordPress + Mediavine for monetization.

**Workflow:** I identify low-competition keywords using Ahrefs (filtering for KD < 10, volume > 500). KoalaWriter generates 2,500-word drafts in ~3 minutes per article at $0.15/article using GPT-4o. I spend 20 minutes fact-checking, adding personal screenshots, and inserting internal links. Surfer scores them 75+ before publishing.

**Numbers:** 47 articles published over 8 months. Current RPM: $42. Monthly revenue: ~$380. Total time invested: ~35 hours (including keyword research and setup).

**The catch:** Google's helpful content updates killed two of my test sites. The surviving one focuses on a hyper-specific B2B software niche where I have genuine expertise. Generic "best X for Y" sites didn't survive.

---

### 2. Digital Templates (Notion + Gumroad)

**Tools:** Notion for building, Make (formerly Integromat) for delivery automation, Gumroad for payments.

**Workflow:** I build Notion templates solving specific workflow problems—content calendars for agencies, client onboarding for freelancers, sprint planning for dev teams. Each template takes 4-6 hours to build and polish. Make handles license key generation and email delivery automatically.

**Numbers:** 12 templates live. Price range: $12-$47. Lifetime sales: 1,840 units. Total revenue: ~$31,200. Monthly maintenance: ~2 hours (support tickets, occasional updates).

**The catch:** Marketplace saturation is real. My first five templates (generic "productivity" stuff) sold 40 copies combined. The ones that sell solve a specific, painful workflow for a specific role. "Content calendar for B2B SaaS agencies" outsells "content calendar" 15:1.

---

### 3. Micro-SaaS (API Wrapper)

**Tools:** Cursor for coding, Railway for hosting, Stripe for billing, PostHog for analytics.

**Workflow:** I built a tool that transforms messy CSV exports from a popular CRM into clean, import-ready formats for three other platforms. Cursor wrote ~80% of the Node/Express backend. I handle auth, edge cases, and UI polish. Railway runs it for $5/month.

**Numbers:** 230 paying users at $9/month. MRR: $2,070. Churn: 3.2% monthly. Development time: ~60 hours over 6 weeks. Ongoing: ~3 hours/month (support, minor features).

**The catch:** Platform risk. If the source CRM changes their export format or adds native integrations, revenue drops to zero. I mitigate this by supporting three destination platforms and monitoring their changelogs weekly.

---

## Tool Costs (Monthly)

| Tool | Cost | Purpose |
|------|------|---------|
| Ahrefs | $129 | Keyword research |
| KoalaWriter | $49 | Article drafting |
| Surfer SEO | $89 | On-page optimization |
| Make | $29 | Automation |
| Gumroad | 10% + $0.30 | Payments |
| Cursor | $20 | Coding assistant |
| Railway | $5 | Hosting |
| PostHog | Free tier | Analytics |
| **Total** | **~$321** | |

Revenue across all three: ~$2,830/month. Net: ~$2,500 after tool costs.

---

## What I'd Do Differently

**Start with distribution, not product.** My first template took 40 hours to build and sold 3 copies because I had no audience. The micro-SaaS grew because I posted technical writeups on Dev.to and answered questions in the CRM's Facebook group for months before launching. The content site grew because I knew the niche's language from years of client work.

**Pick one stack and go deep.** I wasted three months jumping between Jasper, Copy.ai, Writesonic, and Koala. Koala's GPT-4o output + WordPress direct publishing saved me the most time. The others added formatting friction.

**Automate the boring stuff last.** I built custom Make scenarios for template delivery before I had 10 sales. Manual email delivery would've taken 2 minutes per order. Premature optimization ate a weekend.

---

## The Honest Limitation

**None of this is truly passive.** The content site needs 4-6 new articles monthly to maintain traffic. Templates need updates when Notion changes features. The micro-SaaS breaks when APIs change. I spend 8-10 hours/week maintaining—less than a job, but not zero.

The leverage comes from *decoupling time from revenue per unit*. Each article earns for years. Each template sells infinitely. Each SaaS user pays monthly without my direct involvement. But the maintenance floor is real.

---

## If You're Starting Today

1. **Audit your actual expertise.** What workflow do you know better than 90% of people? Build for that.
2. **Validate with manual sales first.** Sell 5 copies via DM/email before automating delivery.
3. **Pick one AI writing tool, one automation tool, one hosting platform.** Stop comparing.
4. **Set a 90-day sprint.** Publish 30 articles, launch 3 templates, or ship one micro-SaaS. Review revenue at day 90.
5. **Reinforce what works.** Double down on the stream showing traction. Kill the others.

The tools change. The pattern doesn't: specific problem → specific solution → automated delivery → patient iteration.
