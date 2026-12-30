# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I've been experimenting with AI tools for passive income since GPT-3's API opened up. Most tutorials promise you'll make $10k/month selling Notion templates by next Tuesday. Reality looks different. Here's what actually worked for me, the numbers behind each stream, and where I'm still losing money.

## Stream 1: Micro-SaaS Chrome Extensions

**Monthly revenue: $340–$520**  
**Time to first dollar: 6 weeks**  
**Maintenance: 2–3 hours/month**

I built three extensions that solve specific workflow annoyances for developers:

1. **JSON Formatter Pro** — One-click pretty-print with copy-to-clipboard, dark mode, and regex find/replace. 2,800 weekly active users. Monetized via $3/month pro tier (unlimited file size, batch processing). 140 paying users.

2. **Commit Message Generator** — Analyzes staged diffs, suggests conventional commit messages. Free with "buy me a coffee" prompt. Averages $45/month in tips.

3. **API Response Mock** — Records real API responses, serves them locally for offline development. $5 one-time purchase. 312 lifetime sales.

**Stack:** Vanilla JS, Manifest V3, Chrome Web Store, Stripe for payments, Supabase for auth/usage tracking.

**What I'd do differently:** I built all three before validating demand. The mock tool took 40 hours and sells 2–3 copies/month. The formatter took 12 hours and pays for my car insurance. Validate with a landing page + waitlist first.

## Stream 2: AI-Generated Technical Content Sites

**Monthly revenue: $180–$400** (highly variable)  
**Time to first dollar: 4 months**  
**Maintenance: 5–8 hours/month**

Two niche sites running on programmatic SEO:

- **RegexLand.dev** — 1,200+ pages covering every regex pattern, flag, and engine quirk. Content generated via GPT-4 with a 200-line prompt template, human-edited for accuracy. Monetized via Carbon Ads + affiliate links to RegexBuddy and debuggers.

- **HTTP-Status-Codes.com** — 600+ pages. Every status code, spec reference, common causes, fix examples. Same generation pipeline.

**Traffic sources:** 85% organic search, 10% direct, 5% referrals. No social media promotion.

**Costs:** ~$120/month for API calls (generation + periodic refresh), $18/month hosting (Vercel Pro), $9/month domain renewals.

**The hard truth:** Google's helpful content updates killed 40% of my traffic in one algorithm shift. I now spend 60% of maintenance time adding genuine value — interactive testers, real-world examples, "why this matters" sections — that AI can't convincingly fake. The sites survive because developers link to them as reference material.

## Stream 3: Digital Asset Packs for Developers

**Monthly revenue: $200–$380**  
**Time to first dollar: 2 weeks**  
**Maintenance: 1 hour/month (mostly support emails)**

Three Gumroad products:

1. **VS Code Snippet Library** — 200+ snippets for React, Node, Python, Go. Organized by framework, includes tab stops and descriptions. $12. 1,400 sales lifetime.

2. **Postman Collection Templates** — 50 ready-to-import collections for Stripe, GitHub, AWS, SendGrid, Twilio. Includes test scripts and environment variables. $15. 890 sales.

3. **CLI Cheat Sheet PDFs** — Formatted reference cards for docker, kubectl, terraform, ffmpeg, jq. $8. 2,100 sales.

**Creation process:** I use a custom script that feeds my actual dotfiles, alias files, and team wiki pages into GPT-4 with strict formatting instructions. Output goes to a Notion database, then a manual review pass, then exported to Markdown/PDF via Pandoc.

**Why this works:** Developers pay for curation and trust. The info is free elsewhere, but scattered across docs, Stack Overflow, and blog posts. One verified, searchable, offline-accessible file saves hours.

## The Toolchain That Actually Matters

After wasting money on "AI business in a box" courses, here's what I actually use daily:

| Tool | Purpose | Monthly Cost |
|------|---------|--------------|
| GPT-4 API (via OpenRouter) | Content generation, code review, prompt engineering | $80–$150 |
| Cursor | Writing extension code, refactoring, debugging | $20 |
| Supabase | Auth, database, edge functions for extensions | $25 (Pro) |
| Vercel | Hosting static sites, edge middleware | $18 (Pro) |
| Gumroad | Digital product delivery, affiliate management | 10% + $0.30/sale |
| Stripe | Subscription billing for extensions | 2.9% + $0.30 |
| Ahrefs (lite) | Keyword research, rank tracking | $99 |
| GitHub Actions | CI/CD, automated content refresh | Free tier |

**Total overhead: ~$260–$330/month** before taxes. Net profit across all streams: $460–$970/month.

## One Honest Limitation

**None of this is truly passive.**

The Chrome extensions break when Chrome updates Manifest V3 policies (happened twice). The content sites need fresh examples when frameworks release major versions. Gumroad customers email asking for refunds because "I thought this was a video course." I spend 10–15 hours/month on maintenance, support, and incremental improvements.

The "passive" part is that revenue doesn't require *my active coding time* to generate each marginal dollar. But the assets degrade without attention. If I stopped completely, revenue would drop 50% in 3 months, 90% in a year.

## What I'd Tell My Past Self

1. **Pick one distribution channel and go deep.** I spread across Chrome Web Store, SEO, and Gumroad. Each has different mechanics, algorithms, and customer expectations. Mastering one would've compounded faster.

2. **Charge more, sooner.** My first extension was free for 8 months. When I added the $3 tier, conversion was 4.2% — same as when I tested $5. Left money on the table.

3. **Build for developers you know.** My snippet library sold because my teammates used it daily and told me what was missing. The regex site succeeded because I *am* the target audience. The mock tool failed because I built it for a hypothetical persona.

4. **Automate the boring parts, not the value parts.**
