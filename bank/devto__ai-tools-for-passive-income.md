# AI tools for passive income

# AI Tools for Passive Income

I have built several streams that generate money while I sleep, and each of them relies on a handful of AI tools that can run on a modest budget. Below is the exact setup I use, with concrete numbers, tools, and steps that you can replicate.

## 1. Automated Content Generation  

I create short articles for a niche blog that earns through display ads and affiliate links. The workflow is:

1. **Prompt library** – I keep a Google Sheet with 200 prompt templates, each targeting a specific keyword.  
2. **Python script** – Using the `openai` library (version 1.31) I send the prompt to the OpenAI API, receive the response, and write the article to a Markdown file.  
3. **Hosting** – The Markdown files are pushed to a GitHub repository; a GitHub Action runs nightly to build the site with Hugo and deploy to Netlify.  
4. **Revenue** – The site receives roughly 5,000 page‑views per day, and the ad network pays about $0.001 per view. After the API cost of $0.02 per 1,000 tokens (average 300 tokens per article), the net profit is about $250 per month with a $50 initial investment in the domain and a $10 monthly hosting fee.

## 2. AI‑Generated Stock Images  

I sell AI‑generated photos on a micro‑stock platform. The process is:

1. **Stable Diffusion API** – I run the model on a cheap DigitalOcean droplet (1 vCPU, 2 GB RAM) for $5 per month.  
2. **Prompt batch** – A Python script reads a CSV of 1,000 keyword prompts, generates 4 images per prompt, and uploads them via the platform’s API.  
3. **Pricing** – Each image is listed at $2; the platform takes a 30 % commission.  
4. **Earnings** – With a steady upload rate of 500 images per week, I earn roughly $150 per month after the droplet cost.

## 3. Chatbot Affiliate Funnel  

A chatbot on a simple web page answers visitor questions and funnels them to an affiliate offer. The stack is:

1. **ChatGPT API** – I use the “assistant” endpoint with a context window of 8 k tokens; the cost is $0.03 per 1,000 tokens.  
2. **Node.js server** – Hosted on Render’s free tier, the server receives a webhook from the chat platform, calls the API, and returns the response.  
3. **Conversion tracking** – I embed a Google Analytics event that fires when a visitor clicks the affiliate link; the average conversion rate is 2 %.  
4. **Revenue** – With 10,000 monthly visitors, the affiliate product yields $0.50 per conversion, giving about $100 per month after the API cost.

## 4. Data‑Driven SaaS Dashboard  

I built a lightweight SaaS tool that scrapes public data, processes it with a fine‑tuned LLM, and displays the results in a dashboard. The steps are:

1. **Scrapy spider** – Written in Python, it pulls 10 k records per day from a public API.  
2. **Fine‑tuned LLaMA 7B** – Hosted on a modest AWS EC2 spot instance (cost $0.10 per hour).  
3. **Post
