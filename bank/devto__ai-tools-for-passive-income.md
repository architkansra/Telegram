# AI tools for passive income

# AI Tools for Passive Income: A Hands‑On Guide

I have built several passive income streams by pairing AI services with simple automation. Below is a step‑by‑step account of the tools I use, the concrete numbers involved, and the trade‑off I accept.

## 1. Automated Blog Posts with OpenAI API  

**Tool:** OpenAI ChatGPT API (gpt‑3.5‑turbo)  
**Cost:** $0.02 per 1,000 tokens; I budget $30 per month.  
**Process:**  
1. Write a prompt template that asks for a 600‑word article on a chosen keyword.  
2. Use a Python script (requests library) to send the prompt nightly.  
3. The script parses the response, adds a title, and publishes via the WordPress REST API.  
**Output:** About 20 articles per month.  
**Revenue:** Each article earns roughly $5 from display ads after the first 30 days, totaling $100 monthly.  
**Limitation:** The model sometimes produces repetitive phrasing, requiring a quick manual edit before publishing.

## 2. AI‑Generated Video Shorts for YouTube Shorts  

**Tool:** RunwayML Gen‑2 (video generation)  
**Cost:** $25 per month for 200 minutes of generation.  
**Process:**  
1. Feed a short script (30 seconds) into RunwayML.  
2. Export the 9:16 video file.  
3. Upload to YouTube Shorts and enable monetization.  
**Output:** 15 shorts per week.  
**Revenue:** Average $2 per 1,000 views; with 10,000 views per week, I earn about $20 weekly, or $80 monthly.  
**Trade‑off:** Rendering time can be 10–15 minutes per short, so I schedule generation during off‑peak hours.

## 3. Digital Art for Print‑On‑Demand  

**Tool:** Stable Diffusion (Automatic1111 web UI) on a $10 DigitalOcean droplet.  
**Cost:** $10 per month for the droplet + $5 for cloud storage.  
**Process:**  
1. Create a prompt for a themed illustration (e.g., “cozy coffee shop”).  
2. Run the model for 30 seconds per image.  
3. Export PNGs and upload to Redbubble.  
**Output:** 30 designs per month.  
**Revenue:** Average $3 per sale; with a 10% conversion rate, I make $90 monthly.  
**Limitation:** The model may generate copyright‑similar images, so I run a quick manual check before listing.

## 4. AI‑Driven Affiliate Review Site  

**Tool:** Jasper AI for outline generation + WordPress for publishing.  
**Cost:** $20 per month for Jasper Boss Mode.  
**Process:**  
1. Input a product name into Jasper to get a 1,200‑word review outline.  
2. Use the outline to write the full article (I edit for style).  
3. Insert affiliate links (Amazon, ShareASale).  
**Output:** 4 reviews per week.  
**Revenue:** Approximately $2 per click, yielding $40 weekly, or $160 monthly.  
**Trade‑off:** Affiliate programs sometimes change commission rates, requiring periodic updates.

## 5. Automated Investment Signal Bot
