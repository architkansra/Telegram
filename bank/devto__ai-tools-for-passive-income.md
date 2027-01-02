# AI tools for passive income

# AI Tools for Passive Income

I have built several streams of passive income using AI tools, and I’ll share the exact workflows, numbers, and tools that have worked for me.

## 1. Automated Blog with AI‑Generated Content  
I use **OpenAI’s ChatGPT API** to produce 500‑word articles on a niche topic. The process is:

1. I create a prompt template in **Notion** that specifies tone, keyword density, and structure.  
2. A **GitHub Action** runs nightly, calls the API, and writes the article to a **Markdown** file in a **Jekyll** repo.  
3. The repo is hosted on **Netlify**, which serves the site for free and integrates with **Google AdSense** for display ads.  

**Numbers:**  
- API cost: $0.02 per 1,000 tokens → about $12 per month for 600,000 tokens.  
- Hosting: $0 (Netlify free tier).  
- Monthly ad revenue: $250 after the first two months.  

**Limitation:** Maintaining prompt quality takes a few hours each week; the “passive” nature is reduced while I fine‑tune the output.

## 2. Print‑On‑Demand Merchandise  
I generate designs with **Stable Diffusion** and upload them to **Redbubble**. The workflow:

1. I craft a prompt that includes style keywords (e.g., “minimalist line art”).  
2. The model outputs a 2048×2048 PNG, which I resize in **Canva**.  
3. I upload the file to Redbubble, select products (t‑shirts, mugs), and set a markup.  

**Numbers:**  
- Compute cost: $0.10 per hour on a personal GPU → $5 per month.  
- Average profit per sale: $5.  
- Monthly profit: $200 after 40 sales.  

**Trade‑off:** The initial design phase requires creative effort; once the assets are live, earnings are truly passive.

## 3. AI‑Powered Course on **Udemy**  
I convert my expertise into a short video course using **RunwayML** for video editing and **Descript** for transcription. Steps:

1. I record a 2‑hour lecture using a webcam.  
2. RunwayML auto‑creates subtitles and edits out pauses.  
3. I upload the video to **Udemy**, set a price of $19.99, and enable the platform’s marketing push.  

**Numbers:**  
- Video editing cost: $0 (RunwayML free tier).  
- Udemy revenue share: 50% → $10 per sale.  
- Monthly sales average: 30 → $300.  

**Limitation:** The course must be updated periodically to stay relevant, which consumes time.

## 4. Automated Affiliate Funnel with **Zapier**  
I run a simple landing page built with **Webflow** that promotes a SaaS tool. The automation:

1. **Zapier** watches a Google Sheet for new sign‑ups.  
2. It triggers an email sequence in **ConvertKit** that includes my affiliate link.  
3. When a referred purchase occurs, **Stripe** records the commission.  

**Numbers:**  
- Zapier free tier handles up to 100 tasks/month → sufficient for my list.  
- Affiliate commission:
