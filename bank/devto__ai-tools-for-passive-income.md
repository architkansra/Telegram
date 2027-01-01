# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I've been experimenting with AI tools for side income since GPT-3's API opened up. Most "passive income with AI" content is fantasy. Here's what actually worked for me, the numbers behind each stream, and where the maintenance burden actually lives.

## The Three Streams

### 1. Niche Micro-SaaS: SEO Title Generator for Real Estate Agents
**Monthly revenue:** $340–$520 (last 8 months)
**Time to build:** 3 weekends
**Ongoing maintenance:** 2–3 hours/month

**Stack:** Next.js, Vercel, Supabase, OpenAI API (gpt-4o-mini), Stripe

Real estate agents waste hours writing listing titles. I built a tool that takes property details (beds, baths, neighborhood, unique features) and generates 15 SEO-optimized titles. They pick one, copy-paste to MLS.

**The economics:**
- OpenAI costs: ~$12/month (gpt-4o-mini at $0.15/1M input, $0.60/1M output)
- Vercel Pro: $20/month
- Supabase: free tier covers it
- Stripe: 2.9% + $0.30 per transaction
- **Net margin: ~88%**

**What nobody tells you:** The hard part isn't the AI. It's the auth flow, payment edge cases, and SEO. I spent 60% of build time on non-AI plumbing.

**Acquisition:** One Reddit post in r/realtors (genuine helpful comment, not promo), plus cold-emailing 50 top-producing agents in my metro area. 12 converted. Churn is near zero—agents renew because it saves them 45 minutes per listing.

### 2. Automated Content Site: Vintage Watch Maintenance Guides
**Monthly revenue:** $180–$290 (ads + affiliate)
**Time to build:** 6 weeks (nights/weekends)
**Ongoing maintenance:** 4–5 hours/month

**Stack:** Astro, Cloudflare Pages, Google AdSense, Amazon Associates, eBay Partner Network

I identified 200+ long-tail keywords like "omega seamaster 300m crown replacement cost" and "rolex datejust quickset date not working." Each article follows a template: problem → diagnosis steps → parts needed → video tutorial embed → where to buy parts (affiliate links).

**AI workflow:**
1. Keyword → outline via Claude (system prompt enforces structure)
2. Draft via GPT-4o with few-shot examples of my tone
3. I edit every article—fact-check part numbers, add personal photos from my watchmaker bench, verify torque specs
4. Publish via Git push

**Numbers:**
- 187 articles published
- ~42k monthly sessions (85% organic)
- RPM: $4.20 (AdSense) + $1.80 (affiliate)
- Content cost: ~$0.80/article in API calls
- **Break-even: month 3**

**The limitation:** Google's helpful content updates hit thin AI sites hard. My moat is the 15 years I've spent turning wrenches on vintage movements. The AI writes structure; I inject the "I stripped this screw three times last Tuesday" details that rank.

### 3. Digital Product: Notion Template Pack for Freelance Developers
**Monthly revenue:** $220–$380 (gumroad)
**Time to build:** 10 days
**Ongoing maintenance:** 30 minutes/month (support emails)

**Stack:** Notion, Gumroad, ConvertKit (email capture)

Templates: project scope document, retainer agreement, invoice tracker, client onboarding checklist, rate calculator, proposal template. Each has a 2-minute Loom walkthrough.

**AI's role:** Drafted the legalese clauses in contracts (then had a lawyer friend review—cost $200), generated the formula logic for the rate calculator, wrote the email sequence.

**Launch:** Posted in 3 Discord communities I genuinely participate in. 47 sales first week. Now 8–12 sales/month organic via search.

**The trade-off:** Digital products look passive until a Stripe dispute or a customer who wants a refund because "it didn't make me rich." I've had 3 chargebacks in 14 months. Each takes 20 minutes to fight.

## The Real Cost Breakdown

| Stream | Monthly Costs | Monthly Revenue | Net | Hours/Month |
|--------|--------------|-----------------|-----|-------------|
| Micro-SaaS | $32 | $430 avg | $398 | 2.5 |
| Content Site | $0 | $235 avg | $235 | 4.5 |
| Digital Product | $15 (Gumroad + ConvertKit) | $300 avg | $285 | 0.5 |
| **Total** | **$47** | **$965** | **$918** | **7.5** |

## What I'd Do Differently

**Start with distribution, not code.** The micro-SaaS only works because I had agent contacts. The content site only ranks because I know the niche. The template pack only sells because I'm in those Discords.

**Charge more, sooner.** The SaaS launched at $12/month. Moved to $29/month at 50 users—zero churn impact. Should've started there.

**Automate the boring parts first.** I built a GitHub Action that runs nightly: checks API costs, alerts if >$15, backs up Supabase to S3, regenerates sitemap. Took 2 hours. Saves me checking dashboards.

## The Honest Limitation

**None of this is truly passive.** The content site needs fresh articles or traffic decays. The SaaS needs feature requests handled or competitors eat your lunch. The digital product needs platform policy monitoring (Gumroad changed fee structure twice).

**Real passive income** is index funds. This is **leveraged active income**—you build once, sell many times, but the maintenance floor is real. Budget 5–10 hours/month per stream if you want it to last.

## Tools I Actually Use Daily

- **Cursor** (IDE) — inline AI editing, not chat
- **Claude Projects** — persistent context for each product's codebase
- **Warmer.ai** — cold email personalization (saved 40 hrs on agent outreach)
- **Ahrefs** — keyword research, $99/mo, worth it
- **PostHog** — product analytics, free tier generous
- **Raycast** + **API keys snippet** — instant model switching

## Starter Project If You're Building Your First

Pick **one** niche you know cold. Build
