# AI tools for passive income

# How I Use AI to Build and Maintain Three Passive Income Streams (And Where It Still Falls Short)

I've been building small software products for eight years. For the first six, every line of code, every blog post, every support email came from me. Two years ago I started letting AI handle specific pieces of the workflow. Three of my projects now earn $400–$2,200 monthly with under five hours of maintenance each.

Here's the actual stack, the numbers, and where I still have to do the work myself.

## The Three Projects

**1. Niche SEO content site** — $2,200/month  
A 340-article site targeting long-tail keywords in the home inspection space. Built with Astro, deployed on Cloudflare Pages. Content pipeline: Ahrefs for keyword research → custom Python script pulls top 10 SERP results → GPT-4o writes outlines → Claude 3.5 Sonnet drafts articles → I edit and publish.

**2. Micro-SaaS for Shopify merchants** — $1,100/month  
A Chrome extension that auto-generates product description variants from a single input. React + TypeScript, Firebase backend, Chrome Web Store distribution. Cursor wrote 80% of the extension code. GPT-4o handles support ticket triage via a Zendesk webhook.

**3. Digital template marketplace** — $400/month  
Notion templates for freelance developers: contract generators, project trackers, client onboarding flows. Built in Notion, sold via Gumroad. Midjourney v6 creates cover images. ChatGPT writes sales copy and email sequences.

---

## The AI Tools That Actually Stay in My Workflow

### Coding: Cursor + Claude 3.5 Sonnet
Cursor's Composer mode handles multi-file refactors. I feed it a PRD, it scaffolds the project structure, writes tests, configures CI. For the Shopify extension, it produced a working manifest v3 build with background scripts, content scripts, and popup UI in about 90 minutes. I spent another three hours fixing TypeScript errors it introduced and hardening the OAuth flow.

**Cost:** $20/month Cursor Pro + $20/month Claude Pro (API usage runs ~$15/month across projects)

### Content: GPT-4o for outlines, Claude 3.5 Sonnet for drafting
GPT-4o follows my outline template consistently. Claude writes cleaner prose with fewer hallucinations on technical topics. I run both through a custom prompt chain: keyword → SERP analysis → outline → draft → fact-check pass → human edit.

**Cost:** ~$80/month API across all content

### Images: Midjourney v6 + Photoshop Generative Fill
Midjourney for template covers and blog hero images. Photoshop for cleanup — removing text artifacts, extending backgrounds, matching brand colors. I keep a prompt library of 40 proven styles.

**Cost:** $30/month Midjourney + $23/month Creative Cloud

### Support: GPT-4o mini via Zendesk webhook
Classifies incoming tickets (bug, feature request, billing, how-to), drafts replies for how-to tickets, escalates bugs with context summary. Handles ~60% of volume without me. The other 40% are edge cases: "your extension broke my theme's CSS" or "I need a refund because I didn't read the description."

**Cost:** ~$12/month API

---

## The Pipeline That Works for Content Sites

```
1. Keyword research (Ahrefs, manual) → 2 hours/week
2. SERP scrape + outline generation (Python + GPT-4o) → 15 min/article
3. Draft (Claude 3.5 Sonnet) → 3 min/article
4. Human edit + fact-check → 25 min/article
5. Publish + internal link update (script) → 5 min/article
6. Index check (Search Console API) → automated daily
```

**Total:** ~45 minutes per published article. I batch 8–12 articles per session.

The Python script for step 2 is 180 lines. It pulls the top 10 results, extracts H2s, word counts, and common entities, then feeds a structured prompt to GPT-4o. The prompt enforces my outline template: target keyword in H1, 3–5 H2s with semantic variations, FAQ section, internal link targets.

---

## The Pipeline That Works for Code

```
1. PRD written by me (1–2 pages) → 30 min
2. Cursor Composer: scaffold + core features → 60–180 min
3. Me: review, fix types, add error boundaries, write integration tests → 2–4 hours
4. Cursor: generate CI config, Dockerfile, deploy scripts → 15 min
5. Me: manual QA on staging → 30–60 min
6. Deploy → 5 min
```

The Shopify extension took 11 hours end-to-end. A comparable build without AI would've been 35–40 hours. The time savings come from boilerplate: manifest config, build tooling, Firebase init, Chrome storage API wrappers, OAuth boilerplate.

---

## Where AI Still Fails Me (The Honest Trade-off)

**Context window amnesia on large codebases.** Once a project exceeds ~3,000 lines across 15+ files, Cursor starts losing the plot. It forgets type definitions from three files ago, re-implements utilities that already exist, and suggests imports that create circular dependencies. I've learned to:

- Keep modules under 200 lines
- Use barrel exports aggressively
- Maintain a `CONTEXT.md` file with architecture decisions, type signatures, and "do not touch" modules
- Feed that file as context for every Composer session

**Hallucinated APIs in niche libraries.** GPT-4o and Claude both confidently invent methods for smaller npm packages — Shopify's App Bridge, Chrome's `declarativeNetRequest`, Notion's unofficial API. I verify every external call against official docs or source code. Cost: ~15 minutes per feature.

**Support edge cases require human judgment.** The auto-replier handles "how do I install this" perfectly. It fails on "your extension conflicts with my theme's lazy loading" or "I was charged twice." I still read every ticket. The triage saves me sorting; the replies save me typing. But I own the resolution.

**Content freshness decay.** AI-written content ranks well initially. After 8–12 months, competitors publish better pieces, SERP features shift, and my articles drop. I run a quarterly audit: Search Console → filter pages with >20% click drop → rewrite top 10. AI drafts the rewrite; I inject new data, screenshots, and personal experience. Without that human layer, traffic halves in 18 months.
