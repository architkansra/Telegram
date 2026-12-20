# AI tools for passive income

# AI Tools for Passive Income: A Practitioner's Guide

I have built several streams of passive income by pairing niche ideas with specific AI tools. Below is the exact workflow I follow, the tools I use, the numbers I track, and the single trade‑off I keep in mind.

---

## 1. Choose a Low‑Maintenance Niche  

I start by picking a market that has a steady demand for digital products:  
- **Micro‑learning courses** (short, skill‑specific lessons)  
- **Print‑on‑demand graphics** (t‑shirts, phone cases)  
- **AI‑generated stock photography**  

The common thread is that the product is a file that can be sold repeatedly without additional effort.

---

## 2. Automate Content Creation  

### 2.1. Text‑Based Products (e‑books, courses, blog posts)  
- **Tool:** OpenAI ChatGPT API (gpt‑3.5‑turbo)  
- **Process:** I feed the API a prompt that outlines the outline, target word count, and SEO keywords. The response is a draft that I review in under 10 minutes.  
- **Volume:** 100 drafts per month.  
- **Cost:** $0.02 per 1,000 tokens → roughly $5 total monthly.  
- **Revenue:** I price each 10‑page e‑book at $9.99. With a 70 % platform cut (Gumroad), each sale yields $7.00. Selling 30 e‑books per month generates $210.

### 2.2. Visual Products (graphics, photos)  
- **Tool:** Stable Diffusion via the Automatic1111 web UI, hosted on a modest GPU instance (2 GB VRAM).  
- **Process:** I create a batch script that generates 50 images per run, using a set of style prompts. Each batch takes ~15 minutes and costs $0.15 in compute.  
- **Volume:** 4 batches per week → ~200 images monthly.  
- **Cost:** $0.60 monthly compute.  
- **Revenue:** List each image on Etsy for $5. After a 5 % transaction fee and a $0.25 listing fee, net profit per image is $4.75. Selling 150 images monthly yields $712.

### 2.3. Audio Products (podcasts, voice‑overs)  
- **Tool:** ElevenLabs Text‑to‑Speech API.  
- **Process:** I feed a script into the API, receive a 2‑minute audio file, and upload it to Podbean for distribution.  
- **Volume:** 8 episodes per month.  
- **Cost:** $0.01 per minute → $1.60 monthly.  
- **Revenue:** I monetize through listener donations on Ko‑fi; average $2 per episode → $16 monthly.

---

## 3. Set Up a Simple Sales Funnel  

1. **Landing Page** – Built with Carrd (free tier) and embedded with a Stripe checkout for instant digital delivery.  
2. **Email Capture** – Use ConvertKit free plan; a Zapier automation adds new buyers to a “welcome” sequence that delivers the product link.  
3. **Payment Integration** – Stripe handles credit‑card processing; fees are 2.9 % + $0.30 per transaction.  

All steps are configured once and then run automatically; I never manually send a file again.

---

## 4. Track Key Metrics  

| Metric                     | Target (Monthly) | Current |
|----------------------------|------------------|---------|
| E‑book sales (units)       | 30               | 32      |
| Graphic sales (units)      | 150              | 165     |
| Audio episodes             | 8                | 9       |
| Gross revenue              | $1,200           | $1,350  |
| Net profit (after fees)    | $950             | $970    |
| Time spent on automation   |
