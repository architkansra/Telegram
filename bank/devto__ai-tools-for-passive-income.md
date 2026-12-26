# AI tools for passive income

# AI Tools for Passive Income

## A first‑person look at three systems I run that generate cash while I sleep  

I’ve built a handful of small, automated streams that keep paying without daily hands‑on work. Below is a concrete walk‑through of the tools, the numbers involved, and the trade‑off I accept for each.

---

### 1. AI‑generated blog posts + affiliate links (OpenAI API + WordPress)

**What I do**  
- I use the OpenAI API (gpt‑3.5‑turbo) to produce a 600‑word article each night.  
- The prompt includes a target keyword, a list of sub‑headings, and a call to embed two affiliate links.  
- The output is saved as a markdown file and posted automatically to a WordPress site via the WP‑CLI `wp post create` command.

**Numbers & cost**  
- API usage: 1,000 tokens per article → about $0.02 per article.  
- WordPress hosting: $5 per month.  
- Time to set up the pipeline: 3 hours (installing the CLI script, writing the prompt template, testing).  
- Earnings: Each article contains two links that together generate roughly $30 in commissions per month, after a 30‑day lag.

**Why it works**  
- The content is SEO‑friendly because I feed the model with a structure that includes H1, H2, and a short intro.  
- The automation runs on a cheap VPS (1 CPU, 1 GB RAM) that costs $10 per month, leaving a net profit of about $20 per month after expenses.

**Limitation**  
- The articles need a quick human review for factual accuracy; the model can hallucinate statistics, which reduces conversion rates if left unchecked.

---

### 2. Print‑on‑Demand designs (Stable Diffusion + Etsy)

**What I do**  
- I run Stable Diffusion (v1.5) locally to create 2,000 × 2,000 px PNGs for t‑shirts and phone cases.  
- Each design is uploaded to Etsy via the “Printful” integration, which handles production and shipping.  
- I schedule a daily batch job that generates five new designs, tags them with niche keywords, and publishes them.

**Numbers & cost**  
- GPU time: 30 seconds per design on my RTX 3060, costing roughly $0.01 in electricity per month.  
- Etsy listing fee: $0.20 per item; I keep 10 active listings, so $2 per month.  
- Initial design time: 2 hours to learn the prompt syntax and set up the batch script.  
- Revenue: Average order value $25, with a 15 % royalty to me → $3.75 per sale. At 8 sales per month, that’s $30 gross, $28 net after Etsy fees.

**Why it works**  
- The designs are niche‑specific (e.g., “retro sci‑fi cat”) which lowers competition and improves conversion.  
- Printful’s fulfillment model means I never handle inventory or shipping.

**Limitation**  
- The upfront design time is significant; if the niche is oversaturated, the ROI drops quickly, making the trade‑off between creative effort and steady income less predictable.

---

### 3. Automated ebook sales (Gumroad + ChatGPT)

**What I do**  
- I ask ChatGPT to outline a 15‑chapter guide on “minimalist budgeting” and then draft each chapter in 500‑word blocks.  
- The drafts are merged, edited for style, and exported as a PDF.  
- I upload the PDF to Gumroad, set a price of $9.99, and enable “pay‑what‑you‑want” promotions that run automatically every 30 days.

**Numbers & cost**  
- ChatGPT usage: 5,000 tokens per ebook → $0.10.  
- Gumroad fee: 8.5 % + 0.30 % per transaction.  
- Time to write and format: 4 hours.  
- Sales: 12 purchases per month → $120 gross, $95 net after fees.

**Why it works**  
- The topic is evergreen; the guide can be updated with minor revisions without re‑launching a new product.  
- Gumroad’s automatic email delivery means the buyer receives the file instantly, eliminating any manual hand‑off.

**Limitation**  
- The biggest trade‑off is the initial writing effort; the ebook must be polished enough to avoid negative reviews, which can quickly erode future sales.

---

## The common thread

All three systems share a pattern: a modest upfront investment of time (2‑5 hours each) creates a pipeline that runs on low‑cost compute and platforms. The recurring expense is tiny — usually under $20 per month
