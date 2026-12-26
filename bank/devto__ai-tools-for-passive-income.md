# AI tools for passive income

# AI Tools for Passive Income

I have built several streams of passive income by pairing AI services with simple automation workflows. Below is a step‑by‑step outline of the tools I use, the concrete numbers involved, and the trade‑off I accept to keep the system running with minimal day‑to‑day effort.

## AI‑Generated Articles for Content Sites  

**Tool:** OpenAI API (GPT‑4) accessed through the official Python library.  
**Setup:**  
1. Create a niche that can be monetized through display ads or affiliate links (e.g., “budget travel gear”).  
2. Write a prompt template that includes the target keyword, desired word count, and tone. Example:  

   ```
   Write a 1200‑word article about the best portable camping stove for 2023. Include a headline, three sub‑headings, and a conclusion. Use a conversational tone.
   ```  

3. Use a scheduling script (cron job) to call the API once a day, store the response in a Markdown file, and push it to a static site generator (Hugo).  

**Numbers:**  
- API cost: $0.02 per 1,000 tokens; a 1200‑word article consumes roughly 1,500 tokens → $0.03 per article.  
- Monthly API spend: $30 for 1,000 articles.  
- Revenue: The site averages 5,000 page views per article, with a $0.04 RPM → $200 per article. After 30 articles per month, gross earnings are about $6,000.  

**Limitation:** The biggest trade‑off is the need for prompt refinement. Poorly crafted prompts produce thin or off‑topic content, which reduces click‑through rates and forces manual editing.

## Affiliate Site Powered by AI Images  

**Tool:** Stable Diffusion via the Replicate API for custom product images.  
**Setup:**  
1. Choose high‑ticket affiliate products (e.g., high‑end cameras).  
2. Generate a series of unique lifestyle images with prompts such as “a sleek black mirrorless camera on a wooden table, natural light, 4k”.  
3. Upload the images to a WordPress site using the Media Library, embed them in product review posts, and insert affiliate links.  
4. Automate social sharing with Zapier: when a new post is published, Zapier creates a tweet and a Pinterest pin using the same image.  

**Numbers:**  
- Image generation cost: $0.10 per image; 20 images per product → $2.  
- Monthly image budget: $20 for 200 images.  
- Click‑through rate: 2 % on average; 10,000 monthly visitors → 200 clicks.  
- Average affiliate commission: $15 per sale; converting 5 % of clicks → 10 sales → $150 monthly.  

**Trade‑off:** The site relies on platform policies (e.g., WordPress theme updates) that can break image display or affiliate link tracking, requiring occasional fixes.

## No‑Code Micro SaaS with AI Automation  

**Tool:** Bubble.io for the UI, OpenAI API for text generation, and Integromat for workflow orchestration.  
**Setup:**  
1. Define a simple SaaS product: a “daily affirmation generator” that users subscribe to for a monthly fee.  
2. Build a Bubble page where users enter an email address and click “Subscribe”.
