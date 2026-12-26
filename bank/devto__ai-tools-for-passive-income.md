# AI tools for passive income

# AI-Powered Passive Income: Tools I Use and How I Set Them Up

I’ve built a modest passive income stream by combining a few AI services with simple automation workflows. Below is the exact stack I run, the steps I followed, and the numbers that show how the system scales.

## The Core Tools

| Purpose | Tool | Why I chose it | Cost (as of last check) |
|---------|------|----------------|------------------------|
| Content generation | **OpenAI GPT‑4 API** | High‑quality text with low latency; I can specify tone and length | $0.03 per 1,000 tokens (pay‑as‑you‑go) |
| Image creation | **Stable Diffusion XL** (via **Replicate**) | Generates royalty‑free visuals on demand; no copyright worries | $0.0015 per inference |
| Workflow automation | **Make.com** (formerly Integromat) | Visual builder, unlimited scenario runs, easy to connect APIs | Free tier up to 1,000 operations/month; paid plans start at $9 |
| Scheduling & publishing | **WordPress** (self‑hosted) + **WP‑Cron** | Proven blog platform, supports scheduled posts, large plugin ecosystem | $5–$15/month for hosting |
| Affiliate link management | **Pretty Links** (WordPress plugin) | Cloaks and tracks affiliate URLs, prevents link rot | $79/year (optional) |
| Data tracking | **Google Sheets** + **Supermetrics** add‑on | Centralizes revenue numbers, easy to share with partners | Free (Google) + $19/month (Supermetrics) |

## Step‑by‑Step Setup

1. **Define the niche** – I focused on “automation tutorials” because the topic has steady search volume and high affiliate payouts (average $45 per signup).  
2. **Create a content pipeline** – In Make.com I built a scenario that:
   - Pulls a list of target keywords from a Google Sheet (≈30 entries per week).  
   - Sends each keyword to the GPT‑4 API with a prompt that requests a 1,200‑word article, includes a list of affiliate products, and asks for a catchy headline.  
   - Receives the text, then forwards it to the Stable Diffusion XL endpoint to generate a featured image.  
   - Writes the article and image file to a temporary folder on my VPS.  
3. **Publish automatically** – WP‑Cron is set to run every 6 hours. A second Make.com scenario watches the folder, uploads the markdown file to WordPress via the REST API, sets the post status to “scheduled,” and attaches the generated image.  
4. **Monetize** – Each article contains three affiliate links placed in the first 300 words, plus a banner ad slot in the sidebar. I use Pretty Links to cloak the URLs and track clicks.  
5. **Monitor revenue** – Supermetrics pulls daily earnings from the affiliate network and writes them to the Google Sheet. I review the sheet every Sunday to spot trends.

## Numbers That Matter

- **Articles produced per month:** 120 (≈4 per day)  
- **Average word count per article:** 1,200 words → 0.36 M tokens/month → $10.80 in API fees.  
- **Monthly hosting + automation cost:** ≈$30 (VPS $10, Make.com $15, Supermetrics $19, occasional plugin renewals).  
- **Affiliate earnings:** $2,400–$3,200 per month, depending on conversion rates (average 2 % click‑through, 5 % conversion).  
- **Passive ratio:** Roughly 70 % of earnings require no additional work after the initial setup; the remaining 30 % is maintenance (error checks, content refresh).

## The Trade‑Off

The biggest limitation I’ve encountered is **maintenance overhead**. The automation chain is reliable, but occasional API rate limits or changes in WordPress core can break a scenario. When that happens, I must intervene for a few hours to update credentials or tweak the Make.com modules. This means the income isn’t fully “set‑and‑forget”; a weekly review is essential to keep the pipeline flowing.

## Why It Works

- **Scalability:** Adding 10 more keywords only adds a few dollars in API cost; the same workflow handles the increase.  
- **Low upfront capital:** All tools have free tiers or pay‑as‑you‑go pricing, so the initial investment is under $100.  
- **Diversified income streams:** Text articles, images, and banner ads each generate revenue independently, smoothing out fluctuations in any single source.

By combining a powerful language model, an image generator, and a visual automation platform, I’ve created a repeatable system that produces a steady stream of content and revenue without requiring daily manual effort. The key is to keep the workflow simple enough to maintain, while continuously monitoring the few points where human attention is still needed.
