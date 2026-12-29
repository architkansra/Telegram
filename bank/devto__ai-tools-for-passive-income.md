# AI tools for passive income

# AI Tools for Passive Income

I have explored several AI‑driven avenues that can generate revenue without constant hands‑on work. Below are the tools I use, the concrete steps I follow, the numbers that matter, and the single limitation I keep in mind.

## 1. Automated e‑book creation  

**Tool:** OpenAI GPT‑3.5 API  
**Process:**  
1. I prompt the model with a detailed outline for a niche topic (e.g., “minimalist budgeting for freelancers”).  
2. The API returns a 10,000‑word draft in under five minutes.  
3. I run a lightweight editing script that checks for repetitive sentences and formats the manuscript in Markdown.  
4. I export the file to PDF using Pandoc and upload it to Gumroad.  

**Numbers:**  
- API cost: $0.02 per 1,000 tokens → about $15 for a 10,000‑word draft.  
- Platform fee: 10 % of each sale.  
- Revenue: $200 in the initial period, with a steady $5‑$10 per day thereafter.  

## 2. Print‑on‑demand artwork  

**Tool:** Stable Diffusion (local installation)  
**Process:**  
1. I design a prompt that specifies style, color palette, and subject (e.g., “vintage travel poster, muted earth tones”).  
2. The model generates a 1024 × 1024 PNG in 30 seconds on my RTX 3060.  
3. I upscale the image with Gigapixel AI to 300 dpi, then list it on Redbubble.  

**Numbers:**  
- Electricity and GPU depreciation: roughly $30 per month.  
- Redbubble royalty: 20 % of each sale.  
- Average sale price: $25 → $5 profit per transaction.  
- Break‑even point: 6 sales per month cover the GPU cost.  

## 3. AI‑generated code SaaS  

**Tool:** GitHub Copilot + Vercel Serverless Functions  
**Process:**  
1. I ask Copilot to scaffold a simple API that converts Markdown to HTML.  
2. I commit the code to a private repository; GitHub Actions builds and deploys the function automatically.  
3. I embed a subscription button on a static site using Stripe Checkout.  

**Numbers:**  
- Copilot subscription: $10 per user per month (I have one active user).  
- Stripe fees: 2.9 % + $0.30 per transaction.  
- Monthly recurring revenue: $150 after three months of steady usage.  

## 4. Voice‑over audiobooks  

**Tool:** ElevenLabs Text‑to‑Speech API  
**Process:**  
1. I feed a chapter of a public‑domain novel into the API.  
2. The service returns an MP3 file with natural‑sounding narration.  
3. I upload the file to Audible’s ACX platform and set a royalty rate.  

**Numbers:**  
- API cost: $0.01 per 1,000 characters → about $5 for a 100‑page book.  
- ACX royalty: 40 % of each sale.  
- Sale price: $15 → $6 profit per download.  

## 5. Chatbot‑driven lead generation  

**Tool:** ManyChat + Zapier  
**Process:**  
1. I build a flow that asks visitors for their email and interests.  
2. The bot qualifies leads and pushes the data to a Mailchimp list via Zapier.  
3. I run targeted ad
