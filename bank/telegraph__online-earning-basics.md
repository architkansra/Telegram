# Online earning basics

# Building a Reliable Online Income Stream from Scratch

I started my first side hustle in 2015 with a $0 budget and a laptop that had seen better days. After a lot of trial, error, and a few burned‑out evenings, I settled on a repeatable process that now brings in roughly $1,200–$1,500 a month with about 12–15 hours of focused work each week. Below is the exact framework I use, the tools that keep the friction low, and the one trade‑off I still wrestle with.

---

## 1. Pick a Niche You Can Prove Demand For

1. **List 5–7 topics you already know** (e.g., spreadsheet automation, pet nutrition, beginner guitar).  
2. **Validate each with a quick keyword check** – I use the free “Keyword Surfer” Chrome extension. Look for 1,000–5,000 monthly searches and a competition score under 30.  
3. **Choose the one with the highest “search‑to‑competition” ratio** and a clear monetization path (service, digital product, or affiliate).

*Result:* My first winning niche was “Google Sheets templates for small‑business bookkeeping.” It had 2,300 searches/month and a competition score of 18.

---

## 2. Build a Minimum Viable Portfolio

| Asset | Time to Create | Cost | Where It Lives |
|-------|----------------|------|----------------|
| 3 polished sample sheets | 4 hrs | $0 (Google Sheets) | GitHub Gist + personal site |
| 1‑page case study (PDF) | 2 hrs | $0 (Canva free) | LinkedIn “Featured” section |
| 30‑second Loom demo | 1 hr | $0 (Loom free) | Upwork profile & Fiverr gig video |

Total: **≈7 hours**, **$0**. The portfolio proves you can deliver before a client pays a dime.

---

## 3. Set Up a Low‑Friction Payment & Delivery Stack

| Function | Tool | Why I Chose It | Monthly Cost |
|----------|------|----------------|--------------|
| Invoicing & recurring billing | **Stripe** (via Stripe Checkout) | Handles cards, ACH, and international payouts; no monthly fee | 2.9 % + $0.30 per transaction |
| Digital product delivery | **Gumroad** | Instant download, license keys, affiliate built‑in | 10 % + $0.25 per sale (free tier) |
| Course hosting (if you go that route) | **Teachable** (Basic) | Drip content, quizzes, certificates | $39/mo (billed annually) |
| Client communication | **Slack Connect** (free) or **Email** | Threaded history, file sharing, no extra cost | $0 |

I keep everything on a single domain (e.g., `yourname.com`) using **Cloudflare Pages** for free static hosting and **Netlify Functions** for any tiny serverless logic (like a webhook that tags a Gumroad buyer in my CRM). Total recurring spend: **≈$45/mo**.

---

## 4. Acquire First Paying Customers

1. **Cold outreach** – 20 personalized LinkedIn messages per week to decision‑makers in the niche. Template:  
   > “Hi [Name], I saw you’re hiring for [specific task]. I built a ready‑to‑use Google Sheet that cuts that workflow from 45 min to 7 min. Mind if I send a 2‑min Loom?”
2. **Marketplace listings** – One Fiverr “Pro” gig ($150 base) and one Upwork “Fixed‑Price” project ($300). Both point to the same Stripe checkout link.
3. **Content funnel** – Publish a 1,500‑word “Ultimate Guide” on Medium (canonical to your site) and embed a lead magnet (free template) that captures email via **ConvertKit** (free up to 1,000 subs).

**Conversion benchmark:** 1 in 8 cold messages → discovery call → 1 in 3 calls → paid project. With 20 messages/week that yields ~2–3 new clients/month.

---

## 5. Systemize Delivery & Upsell

- **Standard Operating Procedure (SOP) doc** (Google Doc, shared view‑only) covering: file naming, revision rounds (max 2), delivery format (PDF + editable Sheet), and support window (7 days).  
- **Automation:** Zapier (free tier) watches Stripe “checkout.session.completed” → creates a Notion task → sends client a Calendly link for kickoff.  
- **Upsell path:** After the first project, pitch a “Monthly Maintenance Pack” ($120/mo) that includes template updates, quarterly audits, and priority email support. Roughly 30 % of first‑time buyers convert.

---

## 6. Track the Numbers That Matter

| Metric | Target | How I Measure |
|--------|--------|---------------|
| Monthly recurring revenue (MRR) | $1,200+ | Stripe dashboard → “Recurring” filter |
| Client acquisition cost (CAC) | <$150 | (Outreach hours × $30/hr + ad spend) ÷ new clients |
| Average project value | $350 | Stripe “Invoice” export → pivot table |
| Churn (maintenance pack) | <10 %/yr | ConvertKit “active subscribers” vs. “cancellations” |

I review this sheet every Sunday (15 min). If CAC spikes, I tighten the outreach script; if churn climbs, I add a quarterly check‑in call.

---

## 7. The Honest Trade‑Off

**Income is lumpy.** Even with a maintenance pack, 40 % of my revenue still comes from one‑off projects that arrive in bursts (often after a conference or a viral tweet). That means cash flow can swing ±30 % month‑to‑month. I mitigate it by keeping a 3
