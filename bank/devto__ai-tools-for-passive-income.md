# AI tools for passive income

# How I Built a Small Passive‑Income Stream With AI‑Powered Content Automation

I’ve been experimenting with AI‑driven content pipelines for a couple of years. The goal was simple: create a repeatable system that produces publish‑ready articles, videos, and newsletters without me writing every word. Below is the exact stack, the numbers I track, and the one trade‑off I still wrestle with.

---

## 1. The Core Idea

**Turn a single topic brief into three finished assets** – a blog post, a short‑form video script, and a newsletter blurb – using a chain of specialized AI tools. Each asset can be monetized differently (affiliate links, ad revenue, sponsorships), so the same research effort yields multiple income streams.

---

## 2. Toolchain (what I actually run)

| Step | Tool | Why I chose it | Monthly cost |
|------|------|----------------|--------------|
| Topic research & keyword clustering | **Ahrefs** (Lite) + **AnswerThePublic** (free tier) | Reliable search volume + question data | $99 |
| Outline generation | **GPT‑4‑Turbo** (via OpenAI API) | Consistent structure, controllable tone | $0.03/1k tokens (≈ $12) |
| Full‑article draft | **Claude 3 Opus** (Anthropic API) | Better long‑form coherence, fewer hallucinations | $0.015/1k tokens (≈ $8) |
| SEO polish & internal linking | **SurferSEO** (Content Editor) | Real‑time NLP scoring, keyword density | $59 |
| Image generation | **Midjourney v6** (Discord bot) | High‑quality thumbnails, style control | $30 |
| Video script → voiceover | **Descript Overdub** + **ElevenLabs** (Pro) | Natural‑sounding narration, easy editing | $22 |
| Video editing | **Runway Gen‑2** (text‑to‑video) + **CapCut** (free) | Quick B‑roll generation, manual polish | $15 |
| Newsletter formatting | **Beehiiv** (Growth plan) | Built‑in referral program, analytics | $49 |
| Automation glue | **n8n** (self‑hosted on a $5 DigitalOcean droplet) | Visual workflow, no code, runs 24/7 | $5 |

**Total recurring spend:** **≈ $299 / month** (including API usage at my current volume).

---

## 3. The Workflow (step‑by‑step)

1. **Keyword batch** – Pull 30‑40 low‑competition, high‑intent keywords from Ahrefs (KD ≤ 15, volume 500‑2 000). Export to CSV.
2. **n8n trigger** – A cron job runs every Monday at 02:00 UTC, reads the CSV, and creates a “topic” record in a Postgres table.
3. **Outline** – GPT‑4‑Turbo receives the keyword + a 2‑sentence brief, returns a 7‑section outline with H2/H3 tags.
4. **Draft** – Claude 3 Opus writes a 1 500‑word article following the outline, inserts placeholder `[AFFILIATE]` tags.
5. **SEO pass** – SurferSEO scores the draft; n8n loops back to Claude for up to two revisions until the Content Score ≥ 80.
6. **Images** – Midjourney receives a prompt derived from the H2 headings; the best 3 renders are saved to an S3 bucket.
7. **Publish to blog** – n8n pushes the final markdown + images to my Ghost instance via the Admin API.
8. **Video script** – A second GPT‑4 call condenses the article into a 90‑second script with timestamps.
9. **Voiceover** – ElevenLabs reads the script; Descript Overdub adds my own voice clone for intro/outro.
10. **Video assembly** – Runway Gen‑2 creates background clips from the script keywords; CapCut stitches voiceover, clips, and subtitles.
11. **Newsletter** – Beehiiv API receives a 200‑word teaser + CTA; the referral link is auto‑appended.
12. **Analytics hook** – After 7 days, n8n pulls pageviews, video watch‑time, and open‑rate into a dashboard (Grafana + Prometheus).

---

## 4. Real Numbers (first 6 months)

| Metric | Month 1 | Month 3 | Month 6 |
|--------|--------|--------|--------|
| Articles published | 12 | 36 | 72 |
| Avg. organic sessions / article (30 d) | 48 | 112 | 215 |
| Affiliate clicks / article | 3.2 | 7.8 | 14.5 |
| Newsletter subscribers (net) | 210 | 620 | 1 340 |
| Video views (YouTube Shorts) | 1 200 | 4 800 | 11 600 |
| **Gross revenue** (affiliates + ad share + sponsorships) | **$312** | **$1 040** | **$2 470** |
| **Net profit** (revenue – $299 × months) | **$13** | **$143** | **$574** |

The curve is exponential because each new article feeds the newsletter, which drives more traffic back to the blog, which improves the video algorithm. The system is now **cash‑positive after month 2**.

---

## 5. The Honest Limitation

**Quality control still needs a human eye.**  
Even with SurferSEO scoring ≥ 80, about **12 % of drafts** contain a factual slip (out‑of‑date pricing, a deprecated API endpoint, or a subtle hallucination). I spend ~15 minutes per article doing a quick fact‑check and swapping the placeholder affiliate links for the current best offer. If you skip that step, the error rate climbs to ~30 % and the affiliate conversion drops sharply.

---

## 6. What You Can Copy Today

1. **Pick a niche** where you can verify facts quickly (e.g., SaaS tooling, dev‑ops, indie‑game assets).  
2. **Set up n8n** on a cheap VPS; the visual editor makes the pipeline visible and debuggable.  
3. **Start with 10 keywords** and run the full loop manually once. Measure the time you spend on the human review – that’s your baseline cost.  
4. **Iterate**: add a second AI model
