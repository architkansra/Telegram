# AI earning systems

# How I Build an AI‑Powered Earning System

I start by selecting a niche where AI can add clear value, such as rewriting product descriptions for an e‑commerce store. My first concrete step is to create a Google Sheet that lists the ASINs of 200 products I want to target. I then use a Python script that calls the Amazon Product Advertising API, pulling the current title and bullet points for each ASIN. The script stores the raw data in a CSV file that I keep in the same folder as the script.

Next, I set up an OpenAI request using the “gpt‑3.5‑turbo” model. I define a prompt template that asks the model to rewrite the product description in a concise, SEO‑friendly style, keeping the original word count within ±10 %. I set the temperature to 0.2 to ensure consistency and the max tokens to 150 to control length. The script sends each row of the CSV to the API, receives the rewritten text, and writes the result back to a new CSV file.

After the rewriting step, I use a Zapier workflow to automate publishing. The workflow watches the new CSV for completed rows, then triggers a WordPress REST API call to update the corresponding product page with the fresh description. I configure the Zap to run only when the “status” column equals “ready”, which I set manually after verifying the AI output. This reduces manual copy‑pasting and ensures each change goes live within minutes of the script finish.

The entire pipeline runs on a low‑cost DigitalOcean droplet that costs $5 and has 1 CPU with 1 GB RAM. I schedule the script with a cron job that executes at 02:00 UTC, but the exact timing is irrelevant because the job completes in under 30 seconds regardless of the hour.

**Numbers and tools I rely on**

- Google Sheet: 200 ASINs, 5 columns (ASIN, title, bullets, status, notes)  
- Python 3.11 with libraries: requests, pandas, openai  
- OpenAI API: gpt‑3.5‑turbo, $0.0008 per 1 000 tokens (average cost $1.20 per 1 500‑token batch)  
- Zapier free tier: 100 tasks per month, enough for 200 product updates  
- DigitalOcean droplet: $5 monthly, 1 CPU, 1 GB RAM  

**Steps in short**

1. Compile ASIN list in Google Sheet.  
2. Write Python script to fetch product data from Amazon API.  
3. Create prompt template for rewriting and configure OpenAI call.  
4. Run script, store rewritten text in CSV.  
5. Set “status” to “ready” after manual review of a sample batch.  
6. Zapier detects ready rows, calls WordPress REST API to replace description.  

**Honest limitation**

The biggest trade‑off is the need for ongoing human oversight. The AI can produce grammatically correct text, but it sometimes inserts inaccurate claims or outdated pricing information. When that happens, the “status” column stays “needs review”, and I must manually correct the entry before the Zapier step can publish it. This extra review step adds about 5 minutes per 20 products, which limits the speed of scaling the system.
