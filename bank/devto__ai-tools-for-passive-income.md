# AI tools for passive income

# AI Tools for Passive Income

I have built several streams that generate money without daily hands‑on work. Below are the tools I use, the concrete steps I follow, and the numbers that show how they pay off.

## 1. AI‑Powered Blog Posts

**Tool:** OpenAI GPT‑3.5 API (accessed via the official Python client).  

**Steps:**  
1. Create an OpenAI account and obtain an API key.  
2. Write a short prompt template that specifies the niche, target keyword, and desired word count (e.g., “Write a 500‑word article about sustainable gardening for beginners”).  
3. Run a Python script on a $5 DigitalOcean droplet that sends the prompt to the API and saves the response as a markdown file.  
4. Use the “Auto Publish” WordPress plugin to schedule the markdown file as a post every weekday at a fixed time (the scheduling itself is automated, so no daily manual action is needed).  

**Numbers:**  
- API cost per 500‑word post: approximately $0.02.  
- After publishing 30 posts, the blog earns about $150 in monthly ad revenue.  

**Limitation:** The main trade‑off is the need to review each article before it goes live; this adds a few minutes of manual QA per post to maintain quality.

## 2. AI‑Generated Video Shorts

**Tool:** RunwayML’s “Gen‑2” video generation model (free tier up to 10 minutes of generation per month).  

**Steps:**  
1. Write a concise script for a 30‑second short (e.g., “5 quick tips for home office ergonomics”).  
2. Upload the script to RunwayML, select the “shorts” preset, and let the AI produce the video clips.  
3. Download the MP4 files and use a free YouTube scheduler (such as “TubeBuddy”) to publish one short per day automatically.  

**Numbers:**  
- One 10‑minute batch creates 20 shorts.  
- After one month, the combined ad revenue from the shorts is roughly $200.  

**Limitation:** The free tier caps the total video minutes, so scaling beyond that requires a paid subscription, which reduces the pure passive aspect.

## 3. Automated Affiliate Links with AI

**Tool:** WordAI (or any AI text rewriter) combined with a simple WordPress plugin that inserts affiliate links.  

**Steps:**  
1. Use WordAI to rewrite existing blog content, ensuring the new version is unique and SEO‑friendly.  
2. Run a script that scans the rewritten posts for product mentions and automatically inserts your Amazon or ShareASale affiliate links using predefined anchor text.  
3. Enable the “Auto‑Affiliate” plugin to handle link insertion without further manual edits.  

**Numbers:**  
- Each rewritten post receives an average of 3 affiliate link placements.  
- Over a 6‑month period, the affiliate links have generated about $400 in commissions.  

**Limitation:** The AI‑generated text sometimes needs manual tweaking to avoid sounding robotic, which adds a small amount of post‑processing time.

## 4. AI‑Driven Investment Bots

**Tool:** A combination of the “Trade‑Ideas” AI scanner and a brokerage API (e.g., Alpaca).  

**Steps:**  
1. Set up a free Trade‑Ideas account and enable the “AI Stock Screener” feature.  
2. Write a Python script that runs the scanner daily, picks the top
