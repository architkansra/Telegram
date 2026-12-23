# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I've been experimenting with AI tools for passive income since GPT-3's API opened up. Most "passive income with AI" content is fantasy. Here's what actually worked for me, the real numbers, and where it still requires active work.

## The Three Streams

### 1. Niche Micro-SaaS: PDF Form Filler for Insurance Adjusters

**What it does:** Upload a claim PDF, get structured JSON back. Adjusters at three firms use it daily.

**Stack:** GPT-4 Vision API + FastAPI + Railway hosting + Stripe

**Revenue:** $2,840/month from 47 subscribers at $60/month

**Build time:** 3 weeks (evenings/weekends)

**Ongoing maintenance:** 2-3 hours/week handling edge cases in PDF parsing

**The honest part:** PDF parsing is a nightmare. GPT-4 Vision handles 85% of forms cleanly. The other 15% — handwritten notes, scanned tables, weird fonts — require custom preprocessing rules I'm still writing. I budget $200/month for API costs. Margins are 78% but support eats weekends.

### 2. Automated Content Site: Vintage Camera Repair Guides

**What it does:** 340 articles on repairing specific camera models. AI writes drafts, I verify against service manuals, publish to WordPress.

**Stack:** GPT-4 + custom prompts + WordPress REST API + Ahrefs for keyword research

**Revenue:** $1,200/month from Mediavine ads + $380/month Amazon Associates

**Traffic:** 42,000 sessions/month, 68% organic

**Content cost:** ~$0.80/article in API calls. I've spent $272 total on generation.

**The honest part:** Google's helpful content update killed three competitor sites doing pure AI spam. My moat is the verification step — I physically own or have accessed service manuals for every model covered. That manual check takes 15-20 minutes per article. Not passive. But the compounding traffic makes it worth it.

### 3. Digital Product: Notion Template Pack for Freelance Developers

**What it does:** Project tracker, client portal, invoice generator, rate calculator — all in one Notion workspace.

**Stack:** Notion + Gumroad + ConvertKit for email sequence

**Revenue:** $4,100 total over 8 months (one-time $47 purchase)

**Build time:** 10 days to build templates, 2 weeks to write copy and set up funnel

**Marketing:** 90% organic Twitter/LinkedIn, 10% $500 in sponsored newsletter placements

**The honest part:** Sales spiked at launch ($2,300 first month) then decayed to $150-300/month. No recurring revenue. I'd need to constantly create new products or build a subscription tier to make this sustainable. The "build once, sell forever" myth is exactly that.

## Tools I Actually Pay For

| Tool | Monthly Cost | Use Case |
|------|-------------|----------|
| GPT-4 API | ~$180 | Micro-SaaS vision, content generation |
| Claude API | ~$45 | Code review, longer context for manuals |
| Railway | $20 | Hosting (usage-based, scales to $5) |
| Ahrefs Lite | $99 | Keyword research for content site |
| ConvertKit | $29 | Email automation for digital product |
| Gumroad | 10% + fee | Payment processing |

**Total overhead:** ~$373/month

## The Work That Isn't Passive

- **Customer support:** 4-6 emails/week for the SaaS. Mostly "why did this field extract wrong?"
- **Content verification:** 3-4 hours/week for camera guides
- **Template updates:** Notion changes APIs quarterly. Things break.
- **Tax accounting:** Three revenue streams = quarterly estimated payments, 1099-K tracking, state nexus questions

## What I'd Do Differently

1. **Start with distribution, not product.** The camera site succeeded because I knew the keywords first. The SaaS succeeded because I had three beta customers before writing code. The Notion templates? Built in isolation, marketed after. Hard mode.

2. **Charge more, earlier.** $60/month for the SaaS was a guess. Could be $120. $47 for templates was too low for the support burden.

3. **Build one thing to $5k/month before starting the second.** Context switching between SaaS, content, and digital products costs me ~40% efficiency.

## The Realistic Timeline

- Month 1-2: Build + launch first product ($0-500)
- Month 3-6: Iterate, get 10-20 real users, hit $1-2k
- Month 6-12: Systematize, document processes, consider second stream
- Year 2+: Compound or diversify

## One Hard Truth

AI removed the *coding* bottleneck. It didn't remove the *business* bottlenecks: finding painful problems, reaching the right buyers, handling support, staying compliant. The tools are leverage. You still need the fulcrum.

---

**Want the prompt templates I use for the camera guides?** Reply "prompts" and I'll share the exact system prompt + few-shot examples that produce publishable drafts 80% of the time.
