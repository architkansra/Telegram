# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I've been experimenting with AI tools for side income since GPT-3's API opened up. Most "passive income with AI" content is fantasy. Here's what actually worked for me, the numbers behind each stream, and where the maintenance burden actually lives.

## The Three Streams

### 1. Niche Template Marketplace (Notion + Gumroad)

**What it is:** Curated Notion templates for specific professional workflows — project managers handling client onboarding, freelancers tracking proposals, researchers managing literature reviews.

**AI's role:** I use Claude to draft template structures, generate sample content, and write the marketing copy. I use Midjourney for cover images. The actual Notion building is manual — AI still hallucinates database relations.

**Numbers:**
- 47 templates published over 18 months
- $2,340/month average (last 6 months)
- ~4 hours/week maintenance (support emails, updates, new templates)
- Gumroad takes 10% + $0.30/transaction

**The honest trade-off:** Template saturation is real. My conversion rate dropped from 3.2% to 1.8% as more creators entered. I now spend 60% of my time on distribution (SEO, cross-posting, email sequences) not creation.

### 2. Automated Code Review Service (GitHub Action + Stripe)

**What it is:** A GitHub Action that reviews PRs for security issues, performance anti-patterns, and style violations. Teams install it, pay per seat/month.

**AI's role:** The core analysis engine uses a fine-tuned CodeLlama-13B model I host on RunPod ($0.34/hr for A100). The prompt engineering took 40 hours to dial in — false positives were killing retention initially.

**Numbers:**
- 23 paying teams (mostly 5-15 person startups)
- $1,890/month MRR
- Infrastructure: ~$180/month (RunPod + Supabase + Vercel)
- ~2 hours/week maintenance (model updates, support, billing issues)

**The honest trade-off:** Enterprise sales cycles are 3-6 months. I underestimated this. The self-serve Stripe flow works for small teams, but anything over 20 seats needs a demo call, security questionnaire, and contract negotiation. I'm not a sales person.

### 3. Technical Content Agency (Human-in-the-Loop)

**What it is:** I write deep-dive technical articles for devtool companies. AI handles research synthesis, outline generation, and first-draft code examples. I do architecture verification, testing, and voice.

**AI's role:** Perplexity for research aggregation. GPT-4o for outlines and code drafts. I run every code snippet locally before delivery.

**Numbers:**
- 4 retainer clients at $2,500/month each
- 8-10 articles/month total across clients
- ~15 hours/week active work (not passive, but high leverage)
- Zero platform risk — direct contracts

**The honest trade-off:** This isn't passive. It's high-leverage active income. But it funds the other two while they compound. The moment I stop writing, this stream stops.

## The Stack That Actually Works

**Hosting/Compute:**
- RunPod for GPU inference (spot instances, 70% savings)
- Vercel for frontend + edge functions
- Supabase for auth, database, realtime
- Cloudflare R2 for asset storage (cheaper than S3)

**Payments:**
- Stripe Billing for subscriptions
- Gumroad for digital products (handles EU VAT automatically)
- Lemon Squeezy as backup (better affiliate tools)

**Automation:**
- GitHub Actions for CI/CD + the code review product itself
- n8n (self-hosted on $5 DigitalOcean droplet) for workflow automation
- Resend for transactional email

**Monitoring:**
- Logtail for logs ($0 for my volume)
- UptimeRobot for uptime
- Custom Stripe webhook → Slack for revenue alerts

## What I'd Do Differently

1. **Start with distribution, not product.** My first 12 templates sat at 0 sales for 3 months. SEO compounds. Product doesn't.

2. **Charge more, earlier.** The code review tool launched at $8/seat. Moved to $18/seat after 50 users — zero churn. Developers undervalue their tools.

3. **Build for one specific person.** The Notion templates that sell are "for senior frontend leads managing design system migrations." The generic "project management template" sells 10x less.

4. **Automate the boring stuff last.** I spent weeks building a custom admin dashboard. Stripe Dashboard + SQL queries in Supabase would've taken 2 hours.

## The Maintenance Reality

"Passive" means "decoupled from your hours" not "zero work."

| Stream | Weekly Hours | Type of Work |
|--------|-------------|--------------|
| Templates | 4 | Support, SEO, new template research |
| Code Review | 2 | Model eval, dependency updates, enterprise emails |
| Content | 15 | Writing, client calls, revisions |

Total: ~21 hours/week for $6,730/month. That's $77/hour effective — good, not magic.

## One Concrete Starting Point

If you're starting from zero today:

1. Pick a problem you've solved manually 3+ times for work
2. Build a Notion template or PDF checklist that solves it
3. List on Gumroad for $15-29
4. Write 3 dev.to articles showing the problem → solution (not the product, the *problem*)
5. Link the product in your bio and article footer
6. Repeat weekly

The first $100 is the hardest. The next $1,000 is process. The $5,000+ is distribution.

---

**Want the n8n workflows I use for template distribution automation?** Drop a comment — I'll sanitize and share the JSON if there's interest.
