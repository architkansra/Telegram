# AI tools for passive income

# Building Passive Income Streams with AI Tools: What Actually Works After 18 Months of Testing

I started experimenting with AI-assisted income streams in late 2022. Most failed. Three still pay my mortgage. Here's the breakdown of what survived, the specific tools I use, and the numbers behind each.

## The Three That Survived

### 1. Micro-SaaS Chrome Extensions (Monthly: $2,400–$3,800)

**Stack:** Cursor + GitHub Copilot for code, GPT-4o for copy/UX, Chrome Web Store for distribution.

**What I built:** A niche productivity extension that auto-formats Notion exports for legal professionals. 47 lines of actual logic. The rest is manifest configuration and store assets.

**Development timeline:** 11 days from idea to first $100/month. 6 weeks to $2,000/month.

**Current maintenance:** 2–3 hours/month for support tickets and Chrome manifest v3 updates.

**Key metric:** 3.2% conversion from free trial to paid ($12/month). Churn sits at 4.1% monthly.

**The toolchain that mattered:**
- Cursor's Composer mode for multi-file edits (saved ~40 hours vs. vanilla VS Code)
- GPT-4o for writing the privacy policy, store description, and support macros
- Playwright for automated regression testing before each push

### 2. Digital Asset Packs for Creators (Monthly: $1,100–$1,900)

**Stack:** Midjourney v6.1 + Magnific AI for upscaling, Notion for delivery, Gumroad for payments.

**What I sell:** 200+ consistent-style illustration packs for indie game developers. Fantasy UI elements, isometric buildings, character portraits—all unified by a single prompt architecture.

**Production system:**
1. Master prompt template with 12 locked variables (style, palette, lighting, ratio)
2. Batch generation: 50 images per session, 3 sessions/week
3. Magnific 2x upscale → manual culling to 60% keep rate
4. Pack into themed bundles of 15–25 assets
5. List on Gumroad with Notion-delivered ZIP + license

**Numbers:** 23 packs live. Average pack sells 4–7 units/month at $15–$27. Lifetime value per customer: $68 (they buy multiple packs).

**The hidden cost:** Midjourney inconsistency. Even with locked seeds and `--cw 100`, character consistency breaks at scale. I spend 30% of production time re-rolling and compositing in Photoshop. Magnific helps but introduces hallucinated details on complex geometry.

### 3. Automated Niche Newsletter (Monthly: $800–$1,300)

**Stack:** Beehiiv + Make (formerly Integromat) + GPT-4o-mini + custom Python for curation.

**Niche:** "AI implementation case studies for mid-market CTOs." 3,200 subscribers. 42% open rate.

**Automation flow:**
1. RSS feeds (40 sources) → Make scenario filters by keyword + recency
2. GPT-4o-mini scores relevance (0–10) and writes 2-sentence summary
3. Threshold ≥7 → added to Notion database
4. Weekly: I review 20–30 items, pick 5, add 2-paragraph analysis
5. Beehiiv API schedules Thursday 10 AM ET send

**Revenue:** $2,500/month from 2 sponsors (6-month contracts). $300/month from paid tier ($8/month for "deep dive" Friday edition). Net after tools: ~$1,000.

**Time investment:** 2.5 hours/week (curation + analysis writing). Everything else runs untouched for months.

## Tools I Tried and Abandoned

| Tool | Why It Failed |
|------|---------------|
| AutoGPT / AgentGPT | Loops infinitely, burns API credits, produces hallucinated action plans |
| Durable / 10Web AI builders | Generic output, zero SEO control, can't export clean code |
| Jasper / Copy.ai | Overpriced for what GPT-4o-mini does at 1/20th cost |
| HeyGen / Synthesia avatars | Uncanny valley destroys trust in B2B contexts |
| Print-on-demand AI art | Race to bottom on margins; Etsy SEO too volatile |

## The Honest Trade-Off

**Every "passive" stream above requires active defense.**

- Chrome extensions break when Chrome updates manifest requirements (happened twice in 18 months)
- Midjourney changes model versions silently—v6.0 to v6.1 shifted my color palette enough to require re-generating 40% of assets
- Newsletter sponsorships don't renew automatically; I pitch 2–3 new sponsors per quarter
- Gumroad takes 10% + Stripe fees; chargebacks on digital goods are 1.2% and you always lose

The "passive" part is **execution**, not **maintenance**. The code writes itself. The assets generate in batches. The newsletter assembles via API. But the *business logic*—pricing, positioning, customer support, platform risk—still needs a human checking in weekly.

## If You're Starting Today

1. **Pick one distribution channel you already understand.** I knew Chrome Web Store and Gumroad. Didn't learn TikTok Shop or Amazon KDP.
2. **Build for a specific person you can name.** My extension user: "Sarah, paralegal at a 12-person firm in Ohio." My asset buyer: "Marcus, solo Unity dev building a cozy management sim."
3. **Automate the repetitive, not the judgment.** Curation, pricing, support escalation—keep those human.
4. **Track CAC and LTV from day one.** My newsletter CAC: $4.20 (Beehiiv boost + cross-promo). LTV: $68. That math dictates everything.
5. **Expect 6–9 months before meaningful revenue.** My first extension made $12 in month 1. Month 6: $340. Month 11: $2,100.

## Current Stack Costs (Monthly)

- Cursor Pro: $20
- GitHub Copilot: $10
- GPT-4o API: ~$45 (heavy on newsletter summarization)
- Midjourney Pro: $60
- Magnific Pro: $39
- Make Core: $29
- Beehiiv Scale: $99
- Gumroad: 10% of revenue
- Domain/hosting/misc: ~$15

**Total fixed: ~$317/month.** Variable scales with revenue.

---

The tools change
