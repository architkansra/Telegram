# AI tools for passive income

# AI‑Powered Passive Income Streams I Rely On  

I have built multiple streams of income that generate money while I sleep, all powered by artificial‑intelligence tools. Below is a step‑by‑step account of the systems I use, the concrete numbers involved, and the trade‑off I accept to keep them running.

---  

## 1. Niche Content Sites with AI‑Written Articles  

**Tool stack**  
- OpenAI GPT‑4 API (cost ≈ $0.02 per 1,000 tokens)  
- Surfer SEO for keyword research (monthly subscription ≈ $29)  
- WordPress.com (free plan) for hosting  

**Workflow**  
1. I feed a primary keyword into Surfer SEO, which returns a list of secondary keywords and content brief.  
2. Using the GPT‑4 API, I generate a 1,200‑word article in a single request, specifying the keyword density and tone.  
3. The article is posted directly to a WordPress site via the WP‑CLI `wp post create` command.  
4. Affiliate links are inserted manually after the article is live.  

**Numbers**  
- Average article length: 1,200 words → 1,500 tokens → $0.03 cost per article.  
- Monthly traffic: 8,000 unique visitors (mostly organic).  
- Current ad revenue: $150 per month; affiliate commissions: $200 per month.  

**Limitation**  
The biggest trade‑off is the initial content‑generation setup; I must spend several hours each month reviewing AI output for factual accuracy and SEO compliance.  

---  

## 2. Print‑On‑Demand Merchandise with Generative Art  

**Tool stack**  
- Midjourney (Discord subscription ≈ $30 per month) for image creation  
- Printful for product fulfillment (no upfront inventory cost)  

**Workflow**  
1. I prompt Midjourney with a theme (“retro sci‑fi poster”) and select the highest‑quality variation.  
2. I download the 300 dpi PNG and upload it to Printful, choosing a t‑shirt product.  
3. I set a retail price of $35 and a base cost of $15, yielding $20 profit per sale.  
4. I automate product syncing to my Shopify store using the Printful API (no manual upload required).  

**Numbers**  
- Average monthly sales: 45 units.  
- Gross profit: $900 per month after Printful fees.  

**Limitation**  
Midjourney’s image generation can be inconsistent; I must occasionally re‑run prompts to achieve the desired style, which consumes time and Discord credits.  

---  

## 3. AI Chatbot for Lead Capture and Course Sales  

**Tool stack**  
- ManyChat (free tier) for chatbot flow building  
- ChatGPT (GPT‑3.5) for response generation (cost ≈ $0.002 per message)  

**Workflow**  
1. I design a ManyChat flow that asks visitors for their email address in exchange for a free PDF guide.  
2. The flow triggers a ChatGPT prompt that crafts a personalized follow‑up email sequence.  
3. After three days, the bot offers a low‑ticket course (price $49).  
4. Integration with Stripe handles payment processing automatically.  

**Numbers**  
- Lead conversion rate: 12 % (1,000 leads → 120 course purchases).  
- Monthly revenue: $5,880.  
- Bot operational cost: $0.60 per month (ChatGPT usage).  

**Limitation**  
The chatbot requires ongoing maintenance; I must update the FAQ content quarterly to keep responses accurate, which adds a small maintenance overhead.  

---  

## 4. Automated Trading Bot  

**Tool stack**  
- Python 3.11 with the `alpaca‑trade‑api` library (free)  
- Historical data from Yahoo Finance for strategy back‑testing  

**Workflow**  
1. I write a simple moving‑average crossover strategy (short‑term SMA 20, long‑term SMA 50).  
2. The script runs on a low‑cost VPS (DigitalOcean droplet $5 per month).  
3. Trades are executed automatically during market hours; the bot logs each order to a Google Sheet via Zapier.  

**Numbers**
