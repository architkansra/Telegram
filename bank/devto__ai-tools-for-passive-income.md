# AI tools for passive income

# AI‑Powered Passive Income for Developers

I have built a few systems that generate revenue without daily hands‑on work. Here is what I used, the numbers I tracked, and the one trade‑off I keep in mind.

## 1. Automated Content Generation with OpenAI GPT‑4

- Tool: OpenAI API (gpt‑4‑preview)  
- Cost: $0.02 per 1,000 tokens, roughly $8 per month for 400k tokens.  
- Workflow:  
  1. Write a prompt template that asks for a 500‑word article on a technical topic.  
  2. Use a Python script (requests library) to send the prompt twice daily.  
  3. Save the output in a GitHub repository; a GitHub Action builds a static site with Hugo.  
- Result: The site receives about 2,000 page‑views per month, earning $15‑$20 via AdSense.

## 2. Niche Affiliate Site Using Pinecone and LangChain

- Tool: Pinecone vector database (free tier) + LangChain for retrieval‑augmented generation.  
- Steps:  
  1. Scrape product titles from a public API (e.g., Amazon Product Advertising API) – about 500 items.  
  2. Embed titles with OpenAI embeddings, store in Pinecone.  
  3. Build a small Flask app that, when a user searches “best laptop for coding”, retrieves the top 5 embeddings, generates a comparison paragraph with GPT‑4, and includes affiliate links.  
- Earnings: 3% conversion, roughly 5 sales per month → $75.

## 3. Micro‑SaaS Tool with Make (formerly Integromat)

- Tool: Make.com (free tier up to 1,000 operations) + Stripe webhooks.  
- Steps:  
  1. Create a simple “invoice generator” that accepts a JSON payload via a webhook.  
  2. Use Make to transform the payload into a PDF with PDFMonkey, then store the PDF in an S3 bucket.  
  3. Set Stripe to charge $5 per download; the webhook triggers the PDF creation automatically.  
- Earnings: With 30 downloads per month, revenue is about $150.  
- Limitation: The free tier caps operations, so I had to upgrade to the $29/month plan once usage grew.

## 4. Crypto Staking Bot with Python and Coinbase Pro

- Tool: Coinbase Pro API (now called Coinbase Advanced Trade) + a Python script using the `cbpro` library.  
- Steps:  
  1. Authenticate with API keys that have read‑only market data and trade permissions.  
  2. Write a loop that checks the market depth every hour; when the spread exceeds 0.5%, the script places a limit order to stake the asset in the platform’s staking pool.  
  3. The script runs on a low‑cost DigitalOcean droplet ($5/month).  
- Earnings: Staking yields roughly 4% annualized; after fees, net gain is about $12 per month on a $300 principal.  
- Trade‑off: Market volatility can cause the spread to narrow, reducing profitable opportunities; I mitigate this by adding a secondary condition that only triggers when the 24‑hour price change is within ±2%.

## 5. License‑Free Image Library with DALL·E
