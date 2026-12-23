# AI tools for passive income

# AI Tools for Passive Income  

I have built several streams of passive income by wiring AI services into repeatable workflows. Below are the tools I use, the concrete steps I follow, and the numbers that show how they pay off.

## 1. Automated e‑book creation with OpenAI’s GPT‑4 API  

**Tools:** Python, OpenAI API (gpt‑4), Scrapy, Gumroad  

**Steps:**  
1. I write a Scrapy spider that pulls the top 50 product reviews from Amazon for a niche (e.g., “portable coffee makers”).  
2. Each review is sent to the OpenAI API with a prompt that asks for a 2,000‑word summary and a 5‑chapter outline.  
3. The API returns the text, which I format with a Jinja2 template and export as a PDF.  
4. I upload the PDF to Gumroad, set a price of $9.99, and enable automatic delivery.  

**Numbers:** The spider runs once a week, producing one new e‑book. In the past 12 months the e‑books have generated an average of $500 per month with less than 2 hours of maintenance.

## 2. Print‑on‑demand merchandise using Stable Diffusion via Replicate  

**Tools:** Replicate API, Python, Etsy, Docker  

**Steps:**  
1. I create a Docker container that calls the Stable Diffusion model on Replicate to generate 10 unique designs per day based on keyword prompts (e.g., “minimalist mountain logo”).  
2. The images are automatically uploaded to Etsy listings using the Etsy API, with titles and tags pre‑filled.  
3. I set a profit margin of 30 % and let Etsy handle fulfillment.  

**Numbers:** Each design sells an average of 3 units per month, contributing roughly $180 in net profit. The Docker container runs continuously, requiring only a monthly $15 hosting fee.

## 3. Affiliate content automation with Copy.ai  

**Tools:** Copy.ai, Bitly, WordPress, Google Analytics  

**Steps:**  
1. I feed a list of target keywords into Copy.ai, requesting a 500‑word review with a built‑in affiliate link placeholder.  
2. The generated article is posted to a WordPress site using the WP REST API.  
3. I shorten the affiliate link with Bitly and embed it in the article.  
4. Google Analytics tracks clicks; I adjust keywords monthly based on performance.  

**Numbers:** The site receives about 2,000 monthly visitors, converting at a 2 % click‑through rate. With an average affiliate commission of $15 per sale, I earn roughly $600 per month.

## 4. Simple SaaS automation using Make.com  

**Tools:** Make.com, Google Cloud Functions, Stripe  

**Steps:**  
1. I built a Google Cloud Function that receives a webhook from Stripe when a subscription renews.  
2. Make.com watches the function endpoint, logs the renewal, and sends a thank‑you email via Gmail.  
3. The workflow runs on a schedule that checks for missed renewals every 24 hours.  

**Numbers:** The service currently handles 150 active subscriptions, each contributing $5 per month after Stripe fees. My monthly revenue from this SaaS is about $750, with less than 1 hour of weekly monitoring.

## 5. Data‑driven ad revenue with Python and TensorFlow  

**Tools:**
