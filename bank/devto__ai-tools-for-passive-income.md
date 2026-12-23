# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I've been testing AI tools for side income since GPT-3's API opened up. Most "passive income with AI" content is fantasy. Here's what actually worked, what didn't, and the numbers behind each.

## The Filter I Use

Before touching any tool, I ask three questions:

1. **Does this solve a problem people already pay for?**
2. **Can I automate 80%+ of the workflow?**
3. **Is the marginal cost near zero after setup?**

If any answer is no, I skip it. This filter killed about 40 ideas before I found three that stuck.

---

## Stream 1: Niche Technical Documentation Templates

**Tool stack:** Claude API + Notion + Gumroad  
**Monthly revenue:** $340–$520 (18 months running)  
**Setup time:** 3 weekends  
**Maintenance:** 2 hours/month

### The Problem
Developers at mid-size companies waste hours writing the same internal docs: API integration guides, onboarding checklists, incident response runbooks. They don't want courses. They want fill-in-the-blank templates that pass security review.

### The Workflow
1. **Research:** Scraped 200+ public GitHub repos for `docs/` folders, categorized by type (REST API, GraphQL, webhook, auth flows)
2. **Pattern extraction:** Fed 50 examples per category to Claude with a system prompt: "Extract the reusable structure. Remove company-specifics. Output a template with placeholder variables in `{{BRACKETS}}`."
3. **Validation:** Sent 10 templates to 3 dev friends at different companies. "Would you pay $15 for this?" Two said yes, one said "make it $29 and add a Notion version."
4. **Packaging:** Built a Notion workspace with 47 templates, duplicate-to-own model. Gumroad handles delivery.

### The Numbers
| Metric | Value |
|--------|-------|
| Templates created | 47 |
| Conversion rate (visitor → buyer) | 3.2% |
| Refund rate | 1.1% |
| Support tickets/month | 2–3 |
| Churn (not applicable — one-time) | N/A |

### The Honest Limitation
**Template fatigue is real.** Sales spike when I announce updates, then decay to 2–3/month. I've tried subscriptions — churn hits 40% at month 3. One-time purchases with optional update access works better, but it caps lifetime value. I'm testing a "template + 30 min consulting call" upsell at $79.

---

## Stream 2: Automated SEO Content for Local Service Businesses

**Tool stack:** GPT-4 API + Airtable + Make (formerly Integromat) + WordPress REST API  
**Monthly revenue:** $1,100–$1,800 (14 months, 4 clients)  
**Setup time:** 2 weeks  
**Maintenance:** 5 hours/month

### The Problem
Plumbers, HVAC techs, electricians — they need location pages ("ac repair springfield il", "emergency plumber fairfax va") but can't write them. Agencies charge $200–$500/page. They'll pay $75/page if quality holds.

### The Workflow
1. **Keyword intake:** Client fills Airtable form: service, target cities, 3–5 USP bullets, brand voice notes
2. **Content generation:** Make scenario triggers on new record → calls GPT-4 with structured prompt:
   ```
   Write a 1,200-word service page for [SERVICE] in [CITY], [STATE].
   Include: H1, 4 H2s, FAQ schema, 3 local landmarks, NAP in footer.
   Tone: [BRAND VOICE]. USPs: [BULLETS].
   Output: HTML with WP block markup.
   ```
3. **Quality gate:** Second GPT-4 call scores output 1–10 on: local relevance, keyword density, readability, schema validity. Score < 7 → regenerate (max 3 tries).
4. **Publish:** Push to WordPress as draft. Client or I review, hit publish.

### The Numbers
| Metric | Value |
|--------|-------|
| Pages delivered/month | 40–60 |
| Avg. price/page | $75 |
| Client retention | 100% (14 months) |
| Regeneration rate | 12% |
| Time per page (my review) | 4 min |

### The Honest Limitation
**Google's helpful content updates are a sword of Damocles.** Two clients saw 30% traffic drops after the March 2024 update — recovered in 6 weeks, but it scared them. I now add a "human review required" clause and build in 20% buffer for rewrites. The model works *because* I keep humans in the loop for final publish. Fully automated = deindexed.

---

## Stream 3: Micro-SaaS Boilerplate Sales

**Tool stack:** Next.js + Supabase + Stripe + Lemon Squeezy  
**Monthly revenue:** $890–$2,100 (high variance, 10 months)  
**Setup time:** 6 weeks  
**Maintenance:** 8 hours/month

### The Problem
Indie founders rebuild the same foundations: auth, billing, admin dashboard, email sequences, feature flags. They'll pay $149–$299 for a clean, typed, documented starter that saves 40+ hours.

### The Workflow
1. **Build once:** Created `saas-starter-kit` — Next.js 14, App Router, Tailwind, Supabase Auth, Stripe Billing Portal, Resend emails, PostHog analytics, feature flag system, admin panel with user impersonation
2. **Documentation as product:** Every file has inline comments. `DECISIONS.md` explains *why* each choice (e.g., "Supabase over Clerk: row-level security + Postgres = no vendor lock-in")
3. **License tiers:**
   - Personal: $149 (one project, no resale)
   - Team: $299 (unlimited projects, 3 seats)
   - Agency: $599 (unlimited, white-label, priority support)
4. **Updates:** Push to private GitHub repo. Buyers get access via Lemon Squeezy license key verification.

### The Numbers
| Metric | Value |
|--------|-------|
| Total licenses sold | 187 |
| Tier split | 52% Personal / 38% Team / 10% Agency |
| Refund rate | 2.7% |
| Support tickets/week | 4–6 |
| Update frequency | Bi-weekly |

### The Honest Limitation
**Support doesn't
