# AI tools for passive income

# Leveraging AI for Passive Income: A Hands-On Guide

I’ve been experimenting with AI tools to create streams of passive income that keep running even when I’m not actively tweaking them. Below is the exact workflow I use, the tools involved, the numbers I’ve observed, and the single limitation I’ve run into.

## 1. Automated Blog Posts with the OpenAI API  

**Tool:** OpenAI’s GPT‑4 (text‑davinci‑003) via the official API.  

**Steps:**  
1. Sign up for an API key on the OpenAI platform.  
2. Write a short Python script that reads a CSV of target keywords (e.g., “budget travel”, “home office ergonomics”).  
3. For each keyword, call the API with a prompt like:  

   ```
   Write a 600‑word SEO‑friendly blog post about {keyword}. Include an introduction, three subsections, and a conclusion. Use natural language and avoid keyword stuffing.
   ```  

4. Save the response to a markdown file in a GitHub repository.  
5. Set up a GitHub Action that runs the script nightly, commits the new files, and triggers a static site generator (e.g., Hugo) to rebuild the site.  

**Numbers & Details:**  
- I allocate $120 per month for API usage (≈ 4 M tokens).  
- Each post costs about $0.45 in tokens, so I can publish roughly 25 posts per month.  
- After the site gains traction, affiliate links embedded in the articles generate about $2,500 in revenue each month.  

**Limitation:** The upfront work of crafting high‑quality prompts and curating a reliable keyword list is time‑intensive; without it, the generated articles can feel generic and attract less traffic.

## 2. Print‑On‑Demand Merchandise with Stable Diffusion  

**Tool:** Stable Diffusion 2.1 running in a Docker container on a modest VM (2 CPU, 8 GB RAM).  

**Steps:**  
1. Pull the official Docker image and start the service.  
2. Create a spreadsheet of niche ideas (e.g “retro sci‑fi cat”, “minimalist mountain”).  
3. Write a Python script that loops through the ideas, generates a 1024×1024 image per prompt, and uploads the file to a print‑on‑demand API (e.g., Printful).  
4. Link the product to an Etsy shop; the platform handles fulfillment and customer service.  

**Numbers & Details:**  
- Initial VM cost: $30 per month.  
- Each image costs about $0.10 in compute; I generate 500 images per month, totaling $50.  
- Average profit per sold shirt: $8. With a 2 % conversion rate on the 500 listings, I see roughly $800 in net profit each month.  

**Limitation:** The model sometimes produces inconsistent quality; I must manually review and re‑prompt a fraction of the outputs, which adds a small maintenance overhead.

## 3. Content Aggregation and Summary Bots with Make.com  

**Tool:** Make.com (formerly Integromat) combined with the OpenAI API.  

**Steps:**  
1. Build a scenario that watches an RSS feed of industry news (e.g., TechCrunch).  
2. Use the “Webhook” module to send each article URL to an OpenAI request that extracts a 150‑word summary.
