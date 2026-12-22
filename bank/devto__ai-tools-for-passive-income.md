# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I've been building small software products for eight years. Most failed. Two years ago I started integrating LLMs into the workflow, and three projects now cover my mortgage. Here's exactly what works, what doesn't, and the numbers behind each.

## The Three Streams

### 1. Niche SEO Content Site — $2,400/month

**What it is:** A 400-article site reviewing industrial water filtration systems for small manufacturers. Boring niche, high commercial intent, almost zero competition.

**AI's role:** I use Claude to draft articles from technical specs sheets. My prompt includes the manufacturer's PDF, target keywords, and a style guide I wrote. Output needs 30% rewriting — mostly fixing hallucinated specs and adding comparison tables.

**The stack:**
- Content: Claude 3.5 Sonnet via API ($0.003/1K tokens)
- Publishing: WordPress + custom Python scheduler
- Keyword research: Ahrefs ($99/month) + manual SERP analysis
- Hosting: Hetzner CX41 ($40/month)

**Numbers:**
- 400 articles published over 14 months
- 18,000 monthly sessions (85% organic)
- 3.2% click-to-affiliate rate
- $2,400 average monthly affiliate revenue (Amazon Associates + direct vendor programs)
- 12 hours/month maintenance (updating prices, fixing broken links, adding 5-10 new articles)

**The catch:** Google's helpful content update killed my first attempt at this — a generic "best water filters" site. This one survives because every article references specific NSF certifications, flow-rate charts from manufacturer PDFs, and installation photos I took myself at a client's facility. AI writes the prose. I provide the evidence.

---

### 2. Micro-SaaS: PDF Invoice Parser for Freelancers — $1,100/month

**What it is:** Upload a messy client PDF, get structured JSON + a clean invoice you can send back. Built for freelancers who bill hourly but clients send scanned receipts.

**AI's role:** GPT-4o vision extracts line items from uploaded PDFs. I built a validation layer that flags low-confidence extractions for human review. The AI does 87% of the work; the validation layer catches the expensive errors.

**The stack:**
- Frontend: Next.js + Vercel ($0-20/month)
- Backend: FastAPI on Railway ($15/month)
- AI: GPT-4o vision API ($0.01/image average)
- Auth: Clerk free tier
- Database: PostgreSQL on Railway
- Payments: Stripe

**Numbers:**
- 340 paying users ($9/month or $90/year)
- $1,100 MRR, 4% monthly churn
- $180/month API costs (heavy users process 200+ PDFs)
- 6 hours/week support + feature work
- Built in 6 weeks (nights/weekends)

**The catch:** Vision API costs scale linearly with usage. My heaviest user costs $12/month in API calls alone. I'll need to fine-tune a smaller model or switch to a local vision model (LLaVA) when MRR hits $3K to protect margins. Also: tax compliance for EU users is a nightmare I underestimated.

---

### 3. Prompt Template Marketplace — $600/month

**What it is:** Curated, tested prompt templates for specific professional use cases. Not "write me a blog post." Think: "convert this SOC2 audit finding into a Jira ticket with acceptance criteria" or "turn this patient intake form into a SOAP note."

**AI's role:** I use AI to *test* prompts at scale — running 50 variations against 20 test cases, scoring outputs against a rubric. The winning prompts become products. AI also writes the documentation and marketing copy.

**The stack:**
- Platform: Gumroad (10% fee)
- Testing: Custom Python harness + GPT-4o as judge
- Delivery: Notion templates + copy-paste prompt blocks
- Email: ConvertKit ($29/month)

**Numbers:**
- 47 templates sold (lifetime access, $15-45 each)
- $600/month average (spiky — launches do $2K, dry months $100)
- 4 hours/week creating + testing new templates
- Zero marginal cost per sale

**The catch:** This is the most fragile. If OpenAI changes model behavior, my tested prompts degrade. I version-lock to specific model snapshots and re-test quarterly. Also: Gumroad takes 10% + Stripe fees, so a $15 template nets $12.50. Volume matters.

---

## What I Wish I'd Known

**1. AI writes code, not products.** The invoice parser's AI extraction took two weekends. The authentication, billing, error handling, email notifications, onboarding flow, cancellation logic, and GDPR compliance took six weeks. AI accelerated the *differentiating* feature. The rest is still software engineering.

**2. Distribution > generation.** I can generate 100 articles or 50 prompt templates in a week. Getting them in front of buyers takes months of unglamorous work: outreach, SEO, cold email, listing on directories, asking users for referrals. The AI doesn't do this.

**3. Margins compress fast.** My first month of the invoice parser: 92% margin. Month six: 68% (API costs + support time). Month twelve: 55% (infrastructure scaling + churn replacement). Plan for this or it eats you.

**4. The "passive" part is a lie.** These require 20-25 hours/week combined. Less than consulting, but not zero. The income continues if I stop for two weeks. It dies if I stop for three months.

---

## The Stack I'd Recommend Today

If starting from zero with $500 budget and 10 hours/week:

| Component | Tool | Cost |
|-----------|------|------|
| Ideation/validation | Manual Reddit/forum research + keyword tools | $0-99/mo |
| Content drafting | Claude 3.5 Sonnet API | $20-50/mo |
| Code generation | Cursor + Claude | $20/mo |
| Hosting | Railway/Render/Hetzner | $15-40/mo |
| Payments | Stripe | 2.9% + 30¢ |
| Email | ConvertKit free tier (1K subs) | $0 |
| Analytics | Plausible self-hosted | $0 + server |

Total: ~$100-150/month fixed. The rest is your time.

---

## One Honest Limitation

**I have unfair advantages.** I'm a senior engineer with
