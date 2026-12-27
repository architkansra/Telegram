# AI tools for passive income

# AI-Powered Passive Income Streams  

I have built several low‑maintenance income streams by combining artificial intelligence with simple automation. Below is the exact workflow I use, the tools that keep everything running, and the single trade‑off I accept to keep the system alive.

## 1. Automated Blog Content  

**Tools:** OpenAI API (GPT‑3.5), Python 3, Google Sheets, Zapier, WordPress.  

**Steps:**  

1. Create a prompt template in the OpenAI dashboard that asks for a 600‑word article on a chosen keyword.  
2. Write a short Python script that reads a list of 10 keywords from a Google Sheet, sends each prompt to the API, and writes the response back to the sheet.  
3. Set the script to run on a free‑tier AWS Lambda function every 24 hours (the function costs $0.00 per request after the free quota).  
4. Connect the Google Sheet to WordPress with Zapier: when a new row appears, Zapier creates a draft post, inserts the article, and schedules publication for the next day.  

**Numbers:** Each API call costs $0.02 per 1 000 tokens; I spend about $4 per month for 200 000 tokens, which yields roughly 30 articles. Each published article generates an average of $5 in ad revenue, so the net monthly profit from this stream is around $110.

## 2. Micro‑SaaS Tool  

**Tools:** Stable Diffusion API, Docker, DigitalOcean Droplet, Stripe, GitHub Actions.  

**Steps:**  

1. Deploy a Docker container on a $5‑per‑month Droplet that exposes a simple REST endpoint.  
2. Use the Stable Diffusion API to generate a 512 × 512 image from a user‑provided text prompt.  
3. Integrate Stripe to handle a $7 one‑time payment per image download.  
4. Set up a GitHub Action that rebuilds and restarts the container weekly, ensuring the latest model weights are used without manual intervention.  

**Numbers:** The container runs 24/7, processing an average of 150 image requests per day. At $7 per request, the gross monthly revenue is about $3 150, with hosting and API costs totaling $12, leaving a net profit of roughly $3 138.

## 3. Digital Product Library  

**Tools:** Notion, Canva Pro, Etsy, ChatGPT, Google Drive.  

**Steps:**  

1. Use ChatGPT to outline a 10‑page PDF guide on a high‑demand niche (e.g., résumé optimization).  
2. Design the guide in Canva Pro, exporting a 5 MB PDF.  
3. Upload the PDF to a Google Drive folder and generate a shareable link.  
4. List the product on Etsy, setting the price at $12.  
5. Enable Etsy’s “digital download” feature so the file is delivered automatically after purchase.  

**Numbers:** I create two new guides each cycle, and each sells an average of 8 copies per month. This yields $192 in revenue, with Etsy fees of $0.20 per sale and a $5 monthly Etsy subscription, resulting in a net profit of about $150.

## 4. Low‑Code Automation for Affiliate Links  

**Tools:** Make.com, Amazon Associates, Bitly, Google Analytics.  

**Steps:**
